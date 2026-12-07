"""Batched tabular Q-learning, SARSA and Expected SARSA following NB2 td_control.

Each row is one learner with its own Q table. Seed-aligned experimental arms
share random numbers. Frozen, seed-specific ties define the greedy evaluation
policy. Training uses uniform ties and independent epsilon exploration.
"""
import numpy as np

from .shaping import GAMMA, METHODS, advance_beta, potential, shaping_reward

ALGOS = ("q_learning", "sarsa", "expected_sarsa")
ALPHA, EPSILON, CHECKPOINT = 0.2, 0.1, 100
Q_INITIAL = 0.5


def choose(q, u, tie):
    """One uniform determines exploration and random action; another breaks ties."""
    mask = q == q.max(axis=-1, keepdims=True)
    rank = (tie * mask.sum(axis=-1)).astype(int)
    greedy = (mask.cumsum(axis=-1) > rank[..., None]).argmax(axis=-1)
    return np.where(u < EPSILON, (4 * u / EPSILON).astype(int), greedy)


def td_target(reward, terminated, boot, gamma=GAMMA):
    return reward + gamma * np.where(terminated, 0., boot)


def evaluate(q, tie, env, phase):
    """Exact deterministic rollout. A repeated state proves failure."""
    mask = q == q.max(axis=2, keepdims=True)
    rank = (tie * mask.sum(axis=2)).astype(int)
    policy = (mask.cumsum(axis=2) > rank[:, :, None]).argmax(axis=2)
    n = len(q)
    rows = np.arange(n)
    state = np.full(n, env.start)
    visited = np.zeros((n, env.n_states), dtype=bool)
    length = np.zeros(n, dtype=int)
    gate = np.zeros(n, dtype=bool)
    while True:
        active = (state != env.goal) & ~visited[rows, state] & (length < env.max_ep_steps)
        if not active.any():
            break
        i = rows[active]
        s = state[i]
        visited[i, s] = True
        state[i] = env.transitions[phase, s, policy[i, s]]
        if env.new_gate is not None:
            gate[i] |= state[i] == env.new_gate
        length[i] += 1
    return np.where(state == env.goal, length, -1), gate, policy


def train(env, configs, seed_count, budget):
    """Train an entire maze batch and return seed-level observations."""
    n = len(configs) * seed_count
    ids = np.arange(n)
    seeds = ids % seed_count
    seed0 = ids[seeds == 0]
    def field(name):
        return np.repeat([c[name] for c in configs], seed_count)
    method = np.array([METHODS.index(x) for x in field("method")])
    algo = np.array([ALGOS.index(x) for x in field("algo")])
    initial = np.where(method == 0, 0., field("beta"))
    beta = initial.copy()
    tau, eta, recover = field("tau"), field("eta"), field("recover")
    random_draws, ties = [], []
    for seed in range(seed_count):
        rng = np.random.default_rng(seed)
        ties.append(rng.random(env.n_states))
        random_draws.append(rng.random((budget + 1, 4)))
    draws = np.stack(random_draws, axis=1)
    eval_ties = np.array(ties)[seeds]
    q = np.full((n, env.n_states, 4), Q_INITIAL)
    phi = potential(env)
    def counts():
        return np.zeros(n, dtype=int)
    state = np.full(n, env.start)
    action = choose(q[ids, state], draws[0, seeds, 0], draws[0, seeds, 1])
    goals, truncs, since, age, post_goals = (counts() for _ in range(5))
    early_decays, total_decays = counts(), counts()
    shaped, segment, residual_max, defect_sum = (np.zeros(n) for _ in range(4))
    start_pot = beta * phi[state]
    discount = np.ones(n)
    visits = np.zeros((2, n, env.n_states), dtype=np.int32)
    trap = np.isin(np.arange(env.n_states), list(env.trap_states))
    first_gate = np.full(n, -1)
    crossed = np.zeros(n, dtype=bool)
    full_post = np.zeros(n, dtype=bool)
    threshold, stable_gate = np.full(n, -1), np.full(n, -1)
    streak, post_streak = counts(), counts()
    curves = {k: [] for k in ("goals", "beta", "greedy_length", "greedy_gate", "shaped")}
    traces = np.full((len(configs), env.max_ep_steps + 1), -1, dtype=int)
    last_trace = traces.copy()
    traces[:, 0] = env.start
    opt = [len(env.shortest_path(i)) - 1 for i in (0, 1)]
    for t in range(1, budget + 1):
        phase = env.phase(t - 1)
        if env.change_step is not None and t == env.change_step + 1:
            full_post = age == 0
        ns = env.transitions[phase, state, action]
        visits[phase, ids, ns] += 1
        ended = ns == env.goal
        age += 1
        trunc = (age >= env.max_ep_steps) & ~ended
        reset = ended | trunc
        if phase:
            # Attribute the goal to the last northbound crossing of barrier row 3.
            # Merely touching the new gate and later using the old one is insufficient.
            entered_upper = (state // env.cols == 3) & (ns // env.cols == 2)
            crossed = np.where(entered_upper, state == env.new_gate, crossed)
            hit = full_post & ended & crossed & (first_gate < 0)
            first_gate[hit] = t - env.change_step
            post_goals += ended
        beta_next, since = advance_beta(method, beta, initial, since, ended, tau, eta, recover)
        decreased = beta_next < beta
        early_decays += decreased & (goals == 0)
        total_decays += decreased
        bonus = shaping_reward(method, beta, beta_next, phi[state], phi[ns], ended, env.d_max)
        reward = ended + bonus
        goals += ended
        truncs += trunc
        shaped += reward
        segment += discount * bonus
        discount *= GAMMA
        endpoint = np.where(ended, 0., beta_next * phi[ns])
        defect_sum += bonus - (GAMMA * endpoint - beta * phi[state])
        boundary = reset | (t == budget)
        residual = segment + start_pot - discount * endpoint
        residual_max = np.where(boundary, np.maximum(residual_max, np.abs(residual)), residual_max)
        nq = q[ids, ns]
        next_action = choose(nq, draws[t, seeds, 0], draws[t, seeds, 1])
        maximum = nq.max(axis=1)
        expected = (1 - EPSILON) * maximum + EPSILON * nq.mean(axis=1)
        boot = np.select([algo == 1, algo == 2], [nq[ids, next_action], expected], default=maximum)
        target = td_target(reward, ended, boot)
        q[ids, state, action] += ALPHA * (target - q[ids, state, action])
        traces[np.arange(len(configs)), age[seed0]] = ns[seed0]
        finished = reset[seed0]
        if finished.any():
            last_trace[finished] = traces[finished]
            traces[finished] = -1
            traces[finished, 0] = env.start
        state = np.where(reset, env.start, ns)
        action = next_action
        if reset.any():
            i = ids[reset]
            action[i] = choose(q[i, env.start], draws[t, seeds[i], 2], draws[t, seeds[i], 3])
        age[reset], crossed[reset], full_post[reset] = 0, False, bool(phase)
        segment[reset], discount[reset] = 0., 1.
        start_pot[reset] = beta_next[reset] * phi[env.start]
        beta = beta_next
        if t % CHECKPOINT == 0:
            ep = env.phase(t)
            length, gate, policy = evaluate(q, eval_ties, env, ep)
            good = length == opt[ep]
            streak = np.where(good, streak + 1, 0)
            threshold[(streak >= 3) & (threshold < 0)] = t
            if phase:
                post_streak = np.where(good & gate, post_streak + 1, 0)
                stable_gate[(post_streak >= 3) & (stable_gate < 0)] = t - env.change_step
            for key, arr in zip(curves, (goals, beta, length, gate, shaped)):
                curves[key].append(arr.copy())
    total_visit = visits.sum(axis=0)
    metrics = dict(goals=goals, post_goals=post_goals, truncations=truncs,
                   shaped_return=shaped, greedy_success=(length >= 0).astype(int),
                   greedy_path=length, threshold=threshold, first_gate=first_gate,
                   stable_gate=stable_gate, trap_visits=total_visit[:, trap].sum(axis=1),
                   post_trap=visits[1][:, trap].sum(axis=1), residual_max=residual_max,
                   local_defect_sum=defect_sum, beta_final=beta, early_decays=early_decays,
                   total_decays=total_decays)
    shape = (len(configs), seed_count)
    arrays = {k: a.reshape(shape) for k, a in metrics.items()}
    for key, values in curves.items():
        arrays["curve_" + key] = np.stack(values, axis=-1).reshape(*shape, -1)
    arrays["visits"] = visits.reshape(2, *shape, env.n_states)
    arrays["seed0_training"] = last_trace
    arrays["seed0_greedy_policy"] = policy[seed0]
    return arrays
