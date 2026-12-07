"""Seed-level statistics with paired common-random-number comparisons."""
from functools import lru_cache
import json
from statistics import NormalDist

import numpy as np

from .agents import ALPHA, EPSILON, CHECKPOINT, Q_INITIAL
from .experiments import BETAS, BUDGET, MAZES, read_maze
from .envs import make_env
from .shaping import DECAY_RATE, GAMMA, RECOVERY


@lru_cache(maxsize=None)
def resamples(n):
    return np.random.default_rng(462).integers(n, size=(2000, n))


def describe(x, binary=False):
    x = np.asarray(x, float)
    n = len(x)
    if n == 0:
        return dict(n=0, mean=None, sd=None, ci95=[None, None])
    mean = float(x.mean())
    if binary:
        z = NormalDist().inv_cdf(.975)
        center = (mean + z*z/(2*n)) / (1 + z*z/n)
        radius = z * np.sqrt(mean*(1-mean)/n + z*z/(4*n*n)) / (1 + z*z/n)
        ci = [max(0., center-radius), min(1., center+radius)]
    else:
        ci = np.quantile(x[resamples(n)].mean(axis=1), [.025, .975]).tolist()
    return dict(n=n, mean=mean, sd=float(x.std(ddof=1)) if n > 1 else None, ci95=ci)


def select(configs, method, beta=1., algo="q_learning", tau=250, eta=.5, recover=False):
    wanted = dict(method=method, beta=beta, algo=algo, tau=tau, eta=eta, recover=recover)
    return next(i for i, c in enumerate(configs) if all(c[k] == v for k, v in wanted.items()))


def matched(x, y):
    delta = np.asarray(x) - np.asarray(y)
    return dict(**describe(delta), wins=int(sum(delta > 0)), ties=int(sum(delta == 0)),
                losses=int(sum(delta < 0)), win_rate=float(np.mean(delta > 0)))


def label(c):
    return (f"{c['method']} / {c['algo']} / {c['beta']:g} / {c['tau']} / "
            f"{c['eta']:g} / {int(c['recover'])}")


def measurements(arrays, i, maze):
    change = make_env(maze).change_step
    data = {}
    for metric, array in arrays.items():
        if array.ndim != 2 or metric.startswith("seed0_"):
            continue
        values = array[i]
        if metric in ("post_goals", "post_trap", "first_gate", "stable_gate") and not change:
            continue
        if metric in ("threshold", "first_gate", "stable_gate"):
            cap = BUDGET[maze] if metric == "threshold" else BUDGET[maze] - change
            data[metric + "_restricted"] = describe(np.where(values < 0, cap, values))
            data[metric + "_attainment"] = describe(values >= 0, True)
        elif metric == "greedy_path":
            data["greedy_path_success_only"] = describe(values[values >= 0])
        else:
            data[metric] = describe(values, metric == "greedy_success")
    if change:
        data["beta_at_change"] = describe(arrays["curve_beta"][i, :, change // CHECKPOINT - 1])
    return data


NOTES = [
    "Unit of replication is one training seed. Comparisons pair the same seeds. Pilot seeds 0–4 are included in the full 0–29 set, so this is an exploratory sweep.",
    "Means and sample SD use all seeds unless a metric explicitly conditions on success. Pointwise 95% intervals are percentile bootstrap intervals (2,000 seed resamples, RNG 462). Binary rates use Wilson intervals. No multiplicity adjustment. Win/tie/loss comparisons count signed differences.",
    "Greedy evaluation uses the frozen current layout and a deterministic seed-specific tie policy. A cycle proves failure. Stable means three consecutive evaluations 100 interactions apart on a shortest path. The event time is the third checkpoint. Greedy success is exact from the single fixed start.",
    "The restricted time assigns the administrative budget to each unobserved event. Its attainment rate distinguishes late events from censoring. A post-change gate event requires a wholly post-change training episode reaching the goal with its last northbound barrier crossing through the new gate. Stable gate also requires three shortest greedy paths through that gate.",
    "Post goals count all goals after the switch, including old-route goals on ShortcutMaze. Static trap visits are arrivals (including self-loops) in the two-cell pocket. Changing-maze trap visits use rows 4–5, columns 7–8, zero-indexed. Post-trap comparisons use only post-change arrivals.",
    "Shaped return is the undiscounted sum of task reward and shaping over the budget. residual_max is each seed's maximum absolute discounted telescoping error over episodes and the final partial episode, retaining the successor boundary term at truncation. local_defect_sum sums the signed one-step difference from strict shaping along that learner's own history.",
    "Schedules share the same update rule, with a reduction once per uninterrupted tau-step window. Strict and naive histories may diverge. Recovery restores 5% of the gap to the initial weight per goal. Blind half-life is 250 interactions. Reducing beta leaves learned Q values in place.",
    "All five static graphs have 23 walkable cells, a length-20 solution and a two-cell blind branch. Start–goal Manhattan distance equals 20 minus twice the detour depth, so geometry and local potential magnitude covary by construction. Findings depend on the stated budget and common Q initialization.",
]


def summarize(directory):
    report = dict(protocol=dict(alpha=ALPHA, epsilon=EPSILON, gamma=GAMMA,
                                q_initial=Q_INITIAL, blind_decay_rate=DECAY_RATE,
                                recovery_fraction=RECOVERY, checkpoint=CHECKPOINT,
                                budgets=BUDGET, notes=NOTES), mazes={}, boundary={})
    for maze in MAZES:
        configs, a = read_maze(directory / "raw", maze)
        env = make_env(maze)
        groups = []
        pairs = []
        for i, c in enumerate(configs):
            m = measurements(a, i, maze)
            j = select(configs, "sparse", algo=c["algo"])
            m["excess_trap_vs_sparse"] = describe(a["trap_visits"][i] - a["trap_visits"][j])
            if env.change_step:
                m["excess_post_trap_vs_sparse"] = describe(a["post_trap"][i] - a["post_trap"][j])
            groups.append(dict(**c, metrics=m))
            refs = {j}
            if "E3_mechanism" in c["suites"] or "E4_sensitivity" in c["suites"] or "E4_recovery" in c["suites"]:
                refs.add(select(configs, "adaptive_dyn_pbrs", beta=c["beta"]))
            if "E3_algorithm" in c["suites"]:
                refs.add(select(configs, c["method"]))
            for ref in sorted(refs - {i}):
                metrics = ["goals", "trap_visits"]
                if env.change_step:
                    metrics.extend(["post_goals", "post_trap"])
                pairs.append(dict(arm=i, reference=ref, metrics={
                    k: matched(a[k][i], a[k][ref]) for k in metrics}))
        report["mazes"][maze] = dict(groups=groups, paired=pairs,
                                     bfs_lengths=[len(env.shortest_path(p))-1 for p in (0, 1)])
    for b in BETAS:
        differences = []
        for maze in MAZES[:5]:
            configs, a = read_maze(directory / "raw", maze)
            differences.append(matched(a["goals"][select(configs, "fixed_pbrs", b)],
                                       a["goals"][select(configs, "sparse", b)]))
        report["boundary"][str(b)] = differences
    report["seed_ids"] = list(range(a["goals"].shape[1]))
    report["headlines"] = headlines(report)
    (directory / "summary.json").write_text(json.dumps(report, indent=2, allow_nan=False), encoding="utf8")
    write_tables(directory, report)


def headlines(report):
    def m(maze, method, metric="goals", **kw):
        groups = report["mazes"][maze]["groups"]
        return groups[select(groups, method, **kw)]["metrics"][metric]["mean"]
    lines = []
    for b, deltas in report["boundary"].items():
        values = ", ".join(f"{x['mean']:+.2f}" for x in deltas)
        lines.append(f"E1 at β={b}: fixed minus sparse original goals for d=0,2,4,6,8 were {values}.")
    if all(len({np.sign(v["mean"]) for v in group}) == 1 for group in report["boundary"].values()):
        lines.append("E1: no tested fixed weight switched the sign of its mean goal advantage across depths. "
                     "The observed transition was across shaping weights. A continuous critical depth is unidentified.")
    for maze in MAZES[-2:]:
        lines.append(f"E2 {maze}: post-change original goals for sparse, fixed, strict were " +
                     ", ".join(f"{m(maze,k,'post_goals'):.2f}" for k in ("sparse","fixed_pbrs","adaptive_dyn_pbrs")) + ".")
    for maze in ("d8","blocking"):
        methods = ("adaptive_dyn_pbrs","naive_decay_pbrs","blind_decay_pbrs")
        key = "post_trap" if maze == "blocking" else "trap_visits"
        lines.append(f"E3 {maze}: strict / naive-decay / blind trap visits " +
                     " / ".join(f"{m(maze,k,key):.2f}" for k in methods) +
                     "; mean per-seed peak telescoping residuals " +
                     " / ".join(f"{m(maze,k,'residual_max'):.4g}" for k in methods) + ".")
    lines.append(f"E3 deep detour at β=1: strict / naive-decay original goals were "
                 f"{m('d8','adaptive_dyn_pbrs'):.2f} / {m('d8','naive_decay_pbrs'):.2f}. "
                 "The common-path test isolates the mathematical difference. "
                 "With τ equal to the 250-step static episode cap, every reduction lands on the last "
                 "step of a timeout. Its contribution to that episode's residual carries the factor γ^249.")
    lines.append(f"E3 deep detour: dense shaping at β=2 produced {m('d8','naive_dense',beta=2.):.2f} "
                 f"original goals and {m('d8','naive_dense','shaped_return',beta=2.):.2f} shaped return. "
                 "From the cell beside G, the discounted return for indefinite wall bumps is 1.90 "
                 "and for immediate goal entry is 1.10 under this weight.")
    for maze in ("d0","d8","blocking"):
        lines.append(f"E3 {maze}: strict Q-learning / SARSA / Expected SARSA goals " +
                     " / ".join(f"{m(maze,'adaptive_dyn_pbrs',algo=a):.2f}" for a in
                                ("q_learning","sarsa","expected_sarsa")) + ".")
    for maze in ("d0","d8","blocking"):
        lines.append(f"E4 {maze} (η=0.5): goals at τ=25 / 250 / 1000 were " +
                     " / ".join(f"{m(maze,'adaptive_dyn_pbrs',tau=t):.2f}" for t in (25,250,1000)) + ".")
    lines.append("E4 shortcut, irreversible / recovery: post goals " +
                 " / ".join(f"{m('shortcut','adaptive_dyn_pbrs','post_goals',recover=r):.2f}" for r in (False,True)) +
                 "; stable new-route attainment " +
                 " / ".join(f"{m('shortcut','adaptive_dyn_pbrs','stable_gate_attainment',recover=r):.1%}" for r in (False,True)) + ".")
    lines.append("E4 aligned maze with a helpful initial weight (β=η=0.5): τ=25 / 250 produced " +
                 " / ".join(f"{m('d0','adaptive_dyn_pbrs',beta=.5,tau=t):.2f}" for t in (25,250)) +
                 " original goals and " +
                 " / ".join(f"{m('d0','adaptive_dyn_pbrs','early_decays',beta=.5,tau=t):.2f}" for t in (25,250)) +
                 " reductions before the first goal.")
    return lines


def write_tables(directory, report):
    lines = ["# E1–E4 numerical results", "", *["- " + n for n in NOTES],
             "", "## Findings", "", *["- " + n for n in report["headlines"]]]
    def number(x):
        return "—" if x is None else f"{x:.8g}"
    for maze, data in report["mazes"].items():
        lines.extend(["", f"## {maze}", "", "| Arm | Method / algorithm / β / τ / η / recover | Suites |",
                      "|---:|---|---|"])
        for i,c in enumerate(data["groups"]):
            lines.append(f"| {i} | {label(c)} | {', '.join(c['suites'])} |")
        lines.extend(["", "| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |",
                      "|---:|---|---:|---:|---:|---:|---:|"])
        for i,c in enumerate(data["groups"]):
            for k,v in c["metrics"].items():
                cells = (i,k,v["n"],number(v["mean"]),number(v["sd"]),*map(number,v["ci95"]))
                lines.append("| " + " | ".join(map(str,cells)) + " |")
        lines.extend(["", "| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |",
                      "|---|---|---:|---:|---|---|"])
        for pair in data["paired"]:
            for k,v in pair["metrics"].items():
                lines.append(f"| {pair['arm']} − {pair['reference']} | {k} | {number(v['mean'])} | "
                             f"{number(v['sd'])} | {', '.join(map(number,v['ci95']))} | "
                             f"{v['wins']} / {v['ties']} / {v['losses']} |")
    (directory / "summary_tables.md").write_text("\n".join(lines)+"\n", encoding="utf8")
