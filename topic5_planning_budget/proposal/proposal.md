# Where Should a Planning Budget Go?

CS4620J Reinforcement Learning · Fall 2026 · Final project proposal, Topic 5

[Student 1], [Student 2], [Student 3]

## Research question

At a fixed number of real interactions, when does another simulated update improve reward, and which state–action pairs should receive it? A blocked route can reveal a model error immediately. A new shortcut can remain invisible while the old policy continues to earn reward.

## Hypotheses

H1. In a static maze, residual prioritization will preserve most of uniform Dyna-Q’s reward using fewer backups. An age bonus will consume planning work. H2. Blocking will chiefly delay stabilization after first contact. Opening a shortcut will chiefly delay discovery. H3. Extra last-sample planning can reduce reward under slip or a stale model. Reliability gating should reduce replay of unreliable outcomes, while empirical counts should better represent stationary slip.

## Planned innovation and baselines

Adaptive will track agreement between each cached successor and its next real observation, then use this score to gate and scale prioritized backups. Adaptive+ will add a capped age bonus and reconsider one aging pair per interaction. Compare Q-learning, Dyna-Q, Dyna-Q+, last-sample prioritized sweeping, and empirical-count sweeping. Match components using priority with a bonus, uniform proposals with gating, and priority with a fixed backup budget.

## Experiments and measurements

Run a static 16-step maze, NB4 BlockingMaze (10 to 16 steps), NB4 ShortcutMaze (16 to 10), and a static-geometry slip sweep (0%, 10%, 20%, 30%). Freeze model writes for 0, 100, 300, or 600 steps after blocking. Plot real goals against both interactions and applied planning updates. Measure discovery, three-checkpoint route confirmation, exact finite-horizon policy return, and expected backup mismatch.

## Compute and inference

Budget 4,000 real steps per static, blocking, or slip run and 6,000 per shortcut run. Compare caps 5 and 50 with a zero-planning baseline. Run 100 configurations on five pilot seeds (1000–1004), then 30 disjoint paired seeds (0–29). Plan for one CPU workstation with eight workers and a C++17 kernel called from Python. Use 2,000-draw paired bootstrap intervals for contrasts and Wilson intervals for attainment.

## Proposed division of labor

[Student 1] will implement maze dynamics, change events, and evaluation. [Student 2] will implement planners, work counters, and ablations. [Student 3] will coordinate paired runs, uncertainty estimates, and figures. All members will review the results, write the paper, and contribute to the presentation.
