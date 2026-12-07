# When Helpful Priors Turn Misleading: Finite-Budget Failure Boundaries and Adaptive Dynamic Safeguards for Potential-Based Reward Shaping

**CS4620J: Reinforcement Learning, Fall 2026 · Project proposal**  
[Student 1], [Student 2], [Student 3]

## Research question

Within a fixed interaction budget, when does a Manhattan-distance potential reduce the number of original goals a tabular agent reaches, and can recent goal-free experience tell the agent when to reduce that potential's weight? A wall collision is a useful diagnostic because the agent can receive a positive shaping update while staying in place.

## Hypotheses

H1. At a fixed shaping weight, increasing the required detour will turn a positive fixed-minus-sparse goal difference negative. H2. Attenuating the weight after a goal-free window will improve goal counts over fixed shaping at high weights and increase new-route discovery after blocking. H3. When a shortcut opens, restoring part of the weight after each success will improve post-change goals and stable shortcut use over irreversible decay.

## Planned contribution

We will measure the joint boundary in detour depth and weight, relate it to the first wall-collision update, and test a stagnation trigger that needs only the original goal signal. Fixed potential-based reward shaping (Ng et al., 1999), its initialization equivalence (Wiewiora, 2003) and dynamic shaping (Devlin and Kudenko, 2012) supply the theoretical tools. Our experiment will distinguish the effect of reducing the weight from the effect of using successive weights in the shaping difference.

## Environments and comparisons

Five static mazes will share a 20-step shortest route and a two-cell pocket. Required initial detour depths will be 0, 2, 4, 6 and 8, with start–goal distance varying by construction. In BlockingMaze a gate will move. In ShortcutMaze a shorter route will open while the original route remains viable. We will compare sparse, naive dense, fixed potential, blind decay, naive adaptive decay and strict adaptive shaping. Q-learning will be the primary learner, with SARSA and Expected SARSA as TD-target checks.

## Evaluation and compute

On one CPU process, we will allocate 10,000 interactions per static run, 5,000 per blocking run and 7,000 per shortcut run, using 30 paired seeds. We will count original goals, pocket visits, successful new-gate episodes and stable shortest greedy routes. Paired intervals and attainment rates will show uncertainty and censoring. The stress tests will vary the stagnation window and reduction factor and compare irreversible with gentle recovery.

## Division of labor

[Student 1] will build the mazes, verify shortest paths and audit terminal handling. [Student 2] will implement shaping schedules and TD agents and run the paired comparisons. [Student 3] will analyze seed-level outcomes, check the trajectory and residual diagnostics, and lead figure preparation. All three will review the numerical claims and prepare the presentation.
