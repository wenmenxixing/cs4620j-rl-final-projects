"""Fixed design, training, and evaluation. The oracle grid is used only for scoring."""
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict, dataclass
from functools import cache
import json
import os
from pathlib import Path
import time

import numpy as np

from .envs import BlockingMaze, ShortcutMaze, StaticMaze, StochasticMaze
from .planners import FIELDS, Planner, library, simulate

STRIDE = 25
BUDGET = dict(static=4000, blocking=4000, shortcut=6000, slip=4000)
MAIN = ("dyna_q", "dyna_q_plus", "ps", "adaptive", "adaptive_plus")
THETAS = (.0001, .001, .05, 1.)
CONFS = (0., .50, .75, .95)
SLIPS = (0., .1, .2, .3)
LAGS = (0, 100, 300, 600)


@dataclass(frozen=True)
class Case:
    env: str
    planner: Planner
    slip: float = 0.
    lag: int = 0

    @property
    def key(self):
        p = self.planner
        return f"{self.env}_p{self.slip:g}_L{self.lag}_{p.method}{p.n}_t{p.theta:g}_c{p.conf_min:g}"


def case(env, method, n=50, slip=0., lag=0, **kwargs):
    return Case(env, Planner(method, 0 if method == "q_learning" else n, **kwargs), slip, lag)


def design():
    groups = {g: [] for g in ("E1", "E2", "E3_slip", "E3_lag", "E4_components", "E4_sensitivity")}
    for env in ("static", "blocking", "shortcut"):
        group = groups["E1" if env == "static" else "E2"]
        group.append(case(env, "q_learning"))
        group.extend(case(env, m, n) for m in MAIN for n in (5, 50))
    for p in SLIPS:
        group = groups["E3_slip"]
        group.extend(case("slip", m, slip=p) for m in
                     ("q_learning", "dyna_q", "ps", "adaptive", "empirical_ps"))
        group.append(case("slip", "dyna_q", 5, slip=p))
    for lag in LAGS:
        group = groups["E3_lag"]
        group.extend(case("blocking", m, lag=lag) for m in ("q_learning", "dyna_q", "ps", "adaptive"))
        group.append(case("blocking", "dyna_q", 5, lag=lag))
    for env in BUDGET:
        for method in ("dyna_q", "ps", "adaptive", "adaptive_plus", "ps_plus", "uniform_gated", "fixed_rank"):
            groups["E4_components"].append(case(env, method, slip=.2 if env == "slip" else 0.))
    groups["E4_sensitivity"] = [case("slip", "adaptive", slip=.2, theta=t, conf_min=c)
                                for t in THETAS for c in CONFS]
    return groups


@cache
def environment(name, p):
    return StochasticMaze(p) if name == "slip" else {
        "static": StaticMaze, "blocking": BlockingMaze, "shortcut": ShortcutMaze}[name]()


def optimal_checkpoints(env, policies, steps):
    """Frozen first-argmax policy reaches the goal in exactly its BFS distance."""
    states = np.full(len(policies), env.start_state)
    idx = np.arange(len(states))
    phase = (steps > (env.change_step or steps[-1])).astype(int)
    lengths = np.array([len(env.shortest_path(ph))-1 for ph in (0, 1)])[phase]
    optimal = np.zeros(len(states), dtype=bool)
    for i in range(1, int(max(lengths))+1):
        states = env.moves[phase, states, policies[idx, states]]
        optimal |= (i == lengths) & (states == env.goal_state)
        # Reaching the goal sooner than the BFS minimum is impossible.
    return optimal


def final_evaluation(env, policy, gamma):
    """Exact finite-horizon success and discounted first-goal reward from start."""
    rows = np.arange(env.n_states)
    phase = int(env.change_step is not None)
    mat = np.zeros((env.n_states, env.n_states))
    for offset, prob in ((0, 1-env.slip), (1, env.slip/2), (-1, env.slip/2)):
        dest = env.moves[phase, rows, (policy.astype(int)+offset) % 4]
        mat[rows, dest] += prob
    # Goal has no outgoing mass. H-entry cumulative matrix power below gives
    # expected discounted reward; setting gamma=1 gives attainment probability.
    mat[env.goal_state] = 0
    def solve(discount):
        B = discount * mat
        B[:, env.goal_state] = mat[:, env.goal_state]
        B[env.goal_state, env.goal_state] = 1.
        return float(np.clip(np.linalg.matrix_power(B, env.cap)[env.start_state, env.goal_state], 0., 1.))
    return solve(1.), solve(gamma)


def safe_ratio(n, d):
    return float(n / d) if d else None


def run_one(config, seed):
    env = environment(config.env, config.slip)
    budget = BUDGET[config.env]
    trace, policies, (discovery, opened) = simulate(env, config.planner, seed, budget, config.lag, STRIDE)
    steps = np.arange(STRIDE, budget+1, STRIDE)
    opt = optimal_checkpoints(env, policies, steps)
    last = dict(zip(FIELDS, trace[-1].tolist()))
    change = env.change_step
    pre = trace[change//STRIDE-1] if change else np.zeros(len(FIELDS))
    success, ret = final_evaluation(env, policies[-1], config.planner.gamma)
    stabilized, streak = None, 0
    if discovery >= 0:
        for t, hit in zip(steps, opt):
            if t < discovery:
                continue
            streak = streak+1 if hit else 0
            if streak == 3:
                stabilized = int(t-discovery)
                break
    last.update(seed=int(seed), pre_goals=pre[0], post_goals=last["goals"]-pre[0],
                pre_plans=pre[1], post_plans=last["plans"]-pre[1],
                discovery=int(discovery-change) if discovery >= 0 else None,
                open_gate=int(opened-change) if opened >= 0 else None, stability=stabilized,
                discovery_attained=int(discovery >= 0), stability_attained=int(stabilized is not None),
                discovery_restricted=int(discovery-change) if discovery >= 0 else budget-change if change else None,
                recovery_restricted=int(discovery-change+stabilized) if stabilized is not None else budget-change if change else None,
                final_optimal=int(opt[-1]) if not env.slip else None,
                final_intended_shortest=int(opt[-1]), final_success=success, final_return=ret,
                goals_per_1000_plans=safe_ratio(1000*last["goals"],last["plans"]),
                mismatch_fraction=safe_ratio(last["mismatch_mass"],last["plans"])
                    if config.planner.method != "empirical_ps" else None,
                freeze_fraction=safe_ratio(last["freeze_mismatch_mass"],last["freeze_plans"]),
                prediction_miss_rate=safe_ratio(last["prediction_misses"],last["prediction_trials"]))
    if config.planner.method == "empirical_ps":
        # An expected backup has no single cached outcome to score as a miss.
        last["mismatch_mass"] = last["freeze_mismatch_mass"] = None
    return last, np.column_stack((trace[:, :2], opt)).astype(np.int32)


def run_suite(directory, seeds, workers=None):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    raw = directory / "runs"
    raw.mkdir(exist_ok=True)
    groups = design()
    configs = list(dict.fromkeys(x for group in groups.values() for x in group))
    workers = workers or min(8, os.cpu_count() or 1)
    library()
    manifest = dict(seeds=list(seeds), stride=STRIDE, budgets=BUDGET,
                    groups={k:[c.key for c in v] for k,v in groups.items()},
                    cases={c.key:asdict(c) for c in configs}, workers=workers)
    start = time.perf_counter()
    with ThreadPoolExecutor(max_workers=workers) as pool:
        for i, c in enumerate(configs, 1):
            results = list(pool.map(lambda s: run_one(c, s), seeds))
            rows = [r for r,_ in results]
            (raw/(c.key+".json")).write_text(json.dumps(rows, allow_nan=False), encoding="utf8")
            np.savez_compressed(raw/(c.key+".npz"), curves=np.stack([v for _,v in results]))
            if i%10 == 0 or i==len(configs):
                print(f"{i}/{len(configs)} configurations ({time.perf_counter()-start:.1f} s)", flush=True)
    manifest["training_and_evaluation_seconds"] = time.perf_counter()-start
    (directory/"manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf8")
    return manifest

