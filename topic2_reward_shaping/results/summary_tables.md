# E1–E4 numerical results

- Unit of replication is one training seed. Comparisons pair the same seeds. Pilot seeds 0–4 are included in the full 0–29 set, so this is an exploratory sweep.
- Means and sample SD use all seeds unless a metric explicitly conditions on success. Pointwise 95% intervals are percentile bootstrap intervals (2,000 seed resamples, RNG 462). Binary rates use Wilson intervals. No multiplicity adjustment. Win/tie/loss comparisons count signed differences.
- Greedy evaluation uses the frozen current layout and a deterministic seed-specific tie policy. A cycle proves failure. Stable means three consecutive evaluations 100 interactions apart on a shortest path. The event time is the third checkpoint. Greedy success is exact from the single fixed start.
- The restricted time assigns the administrative budget to each unobserved event. Its attainment rate distinguishes late events from censoring. A post-change gate event requires a wholly post-change training episode reaching the goal with its last northbound barrier crossing through the new gate. Stable gate also requires three shortest greedy paths through that gate.
- Post goals count all goals after the switch, including old-route goals on ShortcutMaze. Static trap visits are arrivals (including self-loops) in the two-cell pocket. Changing-maze trap visits use rows 4–5, columns 7–8, zero-indexed. Post-trap comparisons use only post-change arrivals.
- Shaped return is the undiscounted sum of task reward and shaping over the budget. residual_max is each seed's maximum absolute discounted telescoping error over episodes and the final partial episode, retaining the successor boundary term at truncation. local_defect_sum sums the signed one-step difference from strict shaping along that learner's own history.
- Schedules share the same update rule, with a reduction once per uninterrupted tau-step window. Strict and naive histories may diverge. Recovery restores 5% of the gap to the initial weight per goal. Blind half-life is 250 interactions. Reducing beta leaves learned Q values in place.
- All five static graphs have 23 walkable cells, a length-20 solution and a two-cell blind branch. Start–goal Manhattan distance equals 20 minus twice the detour depth, so geometry and local potential magnitude covary by construction. Findings depend on the stated budget and common Q initialization.

## Findings

- E1 at β=0.25: fixed minus sparse original goals for d=0,2,4,6,8 were +106.97, +94.07, +80.43, +61.20, +39.13.
- E1 at β=0.5: fixed minus sparse original goals for d=0,2,4,6,8 were +119.17, +91.17, +71.83, +48.43, +18.40.
- E1 at β=0.75: fixed minus sparse original goals for d=0,2,4,6,8 were -182.73, -303.33, -303.00, -276.80, -129.03.
- E1 at β=1.0: fixed minus sparse original goals for d=0,2,4,6,8 were -272.60, -304.23, -303.50, -304.13, -304.00.
- E1 at β=2.0: fixed minus sparse original goals for d=0,2,4,6,8 were -291.50, -304.40, -303.67, -304.23, -304.33.
- E1: no tested fixed weight switched the sign of its mean goal advantage across depths. The observed transition was across shaping weights. A continuous critical depth is unidentified.
- E2 blocking: post-change original goals for sparse, fixed, strict were 67.87, 0.37, 13.53.
- E2 shortcut: post-change original goals for sparse, fixed, strict were 274.90, 336.50, 267.97.
- E3 d8: strict / naive-decay / blind trap visits 741.67 / 738.23 / 700.43; mean per-seed peak telescoping residuals 1.327e-16 / 2.405e-07 / 1.103e-16.
- E3 blocking: strict / naive-decay / blind trap visits 1008.73 / 1000.63 / 832.60; mean per-seed peak telescoping residuals 8.361e-16 / 0.001307 / 3.164e-16.
- E3 deep detour at β=1: strict / naive-decay original goals were 319.60 / 320.30. The common-path test isolates the mathematical difference. With τ equal to the 250-step static episode cap, every reduction lands on the last step of a timeout. Its contribution to that episode's residual carries the factor γ^249.
- E3 deep detour: dense shaping at β=2 produced 0.00 original goals and 851.32 shaped return. From the cell beside G, the discounted return for indefinite wall bumps is 1.90 and for immediate goal entry is 1.10 under this weight.
- E3 d0: strict Q-learning / SARSA / Expected SARSA goals 349.07 / 367.47 / 369.07.
- E3 d8: strict Q-learning / SARSA / Expected SARSA goals 319.60 / 314.50 / 317.83.
- E3 blocking: strict Q-learning / SARSA / Expected SARSA goals 77.80 / 91.13 / 89.10.
- E4 d0 (η=0.5): goals at τ=25 / 250 / 1000 were 298.60 / 349.07 / 297.67.
- E4 d8 (η=0.5): goals at τ=25 / 250 / 1000 were 303.20 / 319.60 / 315.80.
- E4 blocking (η=0.5): goals at τ=25 / 250 / 1000 were 86.53 / 77.80 / 63.63.
- E4 shortcut, irreversible / recovery: post goals 267.97 / 341.47; stable new-route attainment 76.7% / 100.0%.
- E4 aligned maze with a helpful initial weight (β=η=0.5): τ=25 / 250 produced 303.03 / 425.47 original goals and 8.60 / 0.33 reductions before the first goal.

## d0

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 1 | naive_dense / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 2 | fixed_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 3 | blind_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 4 | naive_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 5 | adaptive_dyn_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 6 | sparse / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 7 | naive_dense / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 8 | fixed_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 9 | blind_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 10 | naive_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 11 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1, E4_sensitivity |
| 12 | sparse / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 13 | naive_dense / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 14 | fixed_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 15 | blind_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 16 | naive_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 17 | adaptive_dyn_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 18 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_algorithm |
| 19 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_algorithm |
| 20 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_algorithm |
| 21 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 22 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_algorithm, E4_sensitivity |
| 24 | sparse / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 25 | naive_dense / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 26 | fixed_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 27 | blind_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 28 | naive_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 29 | adaptive_dyn_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 30 | sparse / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 31 | naive_dense / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 32 | fixed_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 33 | adaptive_dyn_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 34 | sparse / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 35 | naive_dense / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 36 | fixed_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 37 | adaptive_dyn_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 38 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.25 / 0 | E4_sensitivity |
| 39 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.5 / 0 | E4_sensitivity |
| 40 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.9 / 0 | E4_sensitivity |
| 41 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.25 / 0 | E4_sensitivity |
| 42 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.9 / 0 | E4_sensitivity |
| 43 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.25 / 0 | E4_sensitivity |
| 44 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.5 / 0 | E4_sensitivity |
| 45 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.9 / 0 | E4_sensitivity |
| 46 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.25 / 0 | E4_sensitivity |
| 47 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.5 / 0 | E4_sensitivity |
| 48 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.9 / 0 | E4_sensitivity |
| 49 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.25 / 0 | E4_sensitivity |
| 50 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.9 / 0 | E4_sensitivity |
| 51 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.25 / 0 | E4_sensitivity |
| 52 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.5 / 0 | E4_sensitivity |
| 53 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.9 / 0 | E4_sensitivity |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 0 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 0 | shaped_return | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 30 | 4770 | 131.69976 | 4723.3333 | 4813.4167 |
| 0 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | trap_visits | 30 | 675.63333 | 9.1669697 | 672.4325 | 678.8 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 337.43333 | 1.7943077 | 336.8 | 338.03333 |
| 1 | truncations | 30 | 0.9 | 0.48066047 | 0.73333333 | 1.0666667 |
| 1 | shaped_return | 30 | 393.57023 | 1.8247531 | 392.92963 | 394.18922 |
| 1 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 30 | 3936.6667 | 106.61996 | 3896.6667 | 3976.6667 |
| 1 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | trap_visits | 30 | 525.83333 | 6.3684748 | 523.63333 | 528 |
| 1 | residual_max | 30 | 0.23445232 | 0.001150028 | 0.23405897 | 0.23483134 |
| 1 | local_defect_sum | 30 | -97.346208 | 0.4427799 | -97.50225 | -97.188979 |
| 1 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 30 | -149.8 | 9.0378514 | -152.9675 | -146.63333 |
| 2 | goals | 30 | 410.5 | 1.4323841 | 410 | 411.03333 |
| 2 | truncations | 30 | 0 | 0 | 0 | 0 |
| 2 | shaped_return | 30 | 576.27896 | 1.7911058 | 575.65505 | 576.94329 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 30 | 2303.3333 | 96.430548 | 2270 | 2336.6667 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 225.2 | 6.7435793 | 222.93333 | 227.56667 |
| 2 | residual_max | 30 | 1.9706459e-16 | 4.3945908e-17 | 1.8133643e-16 | 2.1279275e-16 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 30 | -450.43333 | 9.8844473 | -453.7675 | -447.06667 |
| 3 | goals | 30 | 310.8 | 1.9369368 | 310.1 | 311.5 |
| 3 | truncations | 30 | 0.23333333 | 0.50400693 | 0.066666667 | 0.43333333 |
| 3 | shaped_return | 30 | 314.56271 | 1.9398939 | 313.87254 | 315.25686 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 30 | 4630 | 98.785731 | 4593.3333 | 4666.6667 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | trap_visits | 30 | 675.36667 | 9.0114231 | 672.1325 | 678.46667 |
| 3 | residual_max | 30 | 1.1611082e-16 | 4.677642e-17 | 9.9920072e-17 | 1.3345806e-16 |
| 3 | local_defect_sum | 30 | -5.5514008e-17 | 9.6041059e-17 | -9.1006479e-17 | -1.9726966e-17 |
| 3 | beta_final | 30 | 2.2737368e-13 | 5.1350188e-29 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 30 | 137.7 | 21.463923 | 130.19917 | 145.23333 |
| 3 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 30 | -0.26666667 | 13.080476 | -4.7 | 4.4 |
| 4 | goals | 30 | 410.5 | 1.4323841 | 410 | 411.03333 |
| 4 | truncations | 30 | 0 | 0 | 0 | 0 |
| 4 | shaped_return | 30 | 576.27896 | 1.7911058 | 575.65505 | 576.94329 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 30 | 2303.3333 | 96.430548 | 2270 | 2336.6667 |
| 4 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | trap_visits | 30 | 225.2 | 6.7435793 | 222.93333 | 227.56667 |
| 4 | residual_max | 30 | 1.9706459e-16 | 4.3945908e-17 | 1.8133643e-16 | 2.1279275e-16 |
| 4 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 4 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 4 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 4 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 4 | excess_trap_vs_sparse | 30 | -450.43333 | 9.8844473 | -453.7675 | -447.06667 |
| 5 | goals | 30 | 410.5 | 1.4323841 | 410 | 411.03333 |
| 5 | truncations | 30 | 0 | 0 | 0 | 0 |
| 5 | shaped_return | 30 | 576.27896 | 1.7911058 | 575.65505 | 576.94329 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 30 | 2303.3333 | 96.430548 | 2270 | 2336.6667 |
| 5 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | trap_visits | 30 | 225.2 | 6.7435793 | 222.93333 | 227.56667 |
| 5 | residual_max | 30 | 1.9706459e-16 | 4.3945908e-17 | 1.8133643e-16 | 2.1279275e-16 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 5 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 5 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 5 | excess_trap_vs_sparse | 30 | -450.43333 | 9.8844473 | -453.7675 | -447.06667 |
| 6 | goals | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 6 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 6 | shaped_return | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 30 | 4770 | 131.69976 | 4723.3333 | 4813.4167 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 675.63333 | 9.1669697 | 672.4325 | 678.8 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 373.16667 | 1.8398526 | 372.53333 | 373.83333 |
| 7 | truncations | 30 | 0.033333333 | 0.18257419 | 0 | 0.1 |
| 7 | shaped_return | 30 | 490.53208 | 1.8214121 | 489.89702 | 491.18563 |
| 7 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 30 | 3043.3333 | 152.41353 | 2990 | 3093.3333 |
| 7 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | trap_visits | 30 | 400.66667 | 7.3312432 | 398.16667 | 403.2 |
| 7 | residual_max | 30 | 0.46647936 | 0.0029935631 | 0.46535761 | 0.46745869 |
| 7 | local_defect_sum | 30 | -202.1125 | 1.0804846 | -202.50562 | -201.74414 |
| 7 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 30 | -274.96667 | 10.60736 | -278.7 | -271.33167 |
| 8 | goals | 30 | 422.7 | 26.333603 | 413 | 431.5 |
| 8 | truncations | 30 | 1.7666667 | 2.1283527 | 1.0666667 | 2.5333333 |
| 8 | shaped_return | 30 | 760.86071 | 32.919412 | 748.87355 | 771.86496 |
| 8 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 30 | 733.33333 | 646.12016 | 513.33333 | 970 |
| 8 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | trap_visits | 30 | 529.66667 | 535.07114 | 349.49333 | 725.65333 |
| 8 | residual_max | 30 | 3.1377076e-16 | 1.524973e-16 | 2.6400808e-16 | 3.7036022e-16 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 30 | -145.96667 | 538.42481 | -326.43667 | 52.415833 |
| 9 | goals | 30 | 332.73333 | 16.671126 | 326.8325 | 338.3675 |
| 9 | truncations | 30 | 0.43333333 | 0.62606232 | 0.23333333 | 0.66666667 |
| 9 | shaped_return | 30 | 341.72882 | 17.228883 | 335.60819 | 347.55124 |
| 9 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 30 | 4176.6667 | 345.09702 | 4056.6667 | 4296.6667 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | trap_visits | 30 | 633.53333 | 99.75478 | 599.42667 | 669.6675 |
| 9 | residual_max | 30 | 1.8842002e-16 | 7.6983723e-17 | 1.6275688e-16 | 2.1746718e-16 |
| 9 | local_defect_sum | 30 | -1.0379953e-17 | 2.7334658e-16 | -1.0529e-16 | 8.853706e-17 |
| 9 | beta_final | 30 | 4.5474735e-13 | 1.0270038e-28 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 30 | 147.7 | 108.37233 | 111.53083 | 186.7675 |
| 9 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 30 | -42.1 | 100.78326 | -76.3675 | -5.8658333 |
| 10 | goals | 30 | 425.96667 | 20.408726 | 418.83333 | 433.13333 |
| 10 | truncations | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 10 | shaped_return | 30 | 665.68529 | 98.959633 | 631.47858 | 701.5133 |
| 10 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 30 | 1036.6667 | 1061.0611 | 669.91667 | 1410 |
| 10 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | trap_visits | 30 | 257.1 | 172.37716 | 194.26667 | 314.64583 |
| 10 | residual_max | 30 | 3.8658814e-07 | 2.9929522e-07 | 2.8319829e-07 | 4.8888228e-07 |
| 10 | local_defect_sum | 30 | -0.13616667 | 0.10541977 | -0.1721974 | -0.09975 |
| 10 | beta_final | 30 | 0.34166667 | 0.12253313 | 0.3 | 0.38333333 |
| 10 | early_decays | 30 | 0.33333333 | 0.4794633 | 0.16666667 | 0.5 |
| 10 | total_decays | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 10 | excess_trap_vs_sparse | 30 | -418.53333 | 176.16308 | -482.87667 | -359.06583 |
| 11 | goals | 30 | 425.46667 | 20.535475 | 418.33167 | 432.66667 |
| 11 | truncations | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 11 | shaped_return | 30 | 665.2629 | 99.181125 | 630.8187 | 701.2065 |
| 11 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 30 | 1050 | 1081.7451 | 676.66667 | 1436.6667 |
| 11 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | trap_visits | 30 | 268.13333 | 180.27598 | 202.16417 | 328.77417 |
| 11 | residual_max | 30 | 2.3465199e-16 | 9.2123179e-17 | 2.0494991e-16 | 2.7019486e-16 |
| 11 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 30 | 0.34166667 | 0.12253313 | 0.3 | 0.38333333 |
| 11 | early_decays | 30 | 0.33333333 | 0.4794633 | 0.16666667 | 0.5 |
| 11 | total_decays | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 11 | excess_trap_vs_sparse | 30 | -407.5 | 184.13521 | -474.40917 | -345.64 |
| 12 | goals | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 12 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 12 | shaped_return | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 12 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 30 | 4770 | 131.69976 | 4723.3333 | 4813.4167 |
| 12 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | trap_visits | 30 | 675.63333 | 9.1669697 | 672.4325 | 678.8 |
| 12 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 13 | goals | 30 | 242 | 107.15989 | 203.06167 | 280.07167 |
| 13 | truncations | 30 | 15.133333 | 10.711687 | 11.3 | 19.068333 |
| 13 | shaped_return | 30 | 459.594 | 83.601256 | 428.97159 | 489.35605 |
| 13 | greedy_success | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 13 | greedy_path_success_only | 29 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 30 | 5306.6667 | 2145.5541 | 4543.3333 | 6097 |
| 13 | threshold_attainment | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 13 | trap_visits | 30 | 294.2 | 10.502545 | 290.5 | 297.73417 |
| 13 | residual_max | 30 | 0.69650086 | 0.0049805986 | 0.69475423 | 0.69826119 |
| 13 | local_defect_sum | 30 | -130.79825 | 121.38043 | -173.82296 | -85.946325 |
| 13 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 30 | -381.43333 | 12.615489 | -385.86667 | -377 |
| 14 | goals | 30 | 120.8 | 165.97017 | 62.930833 | 182.86833 |
| 14 | truncations | 30 | 26.666667 | 16.603559 | 20.5 | 32.334167 |
| 14 | shaped_return | 30 | 509.94763 | 229.30928 | 430.81315 | 595.22363 |
| 14 | greedy_success | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 14 | greedy_path_success_only | 11 | 20 | 0 | 20 | 20 |
| 14 | threshold_restricted | 30 | 7226.6667 | 3826.2193 | 5829.75 | 8540 |
| 14 | threshold_attainment | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 14 | trap_visits | 30 | 4081.3667 | 4194.4255 | 2585.3625 | 5547.28 |
| 14 | residual_max | 30 | 1.4611961e-15 | 3.3926138e-16 | 1.3413103e-15 | 1.5802482e-15 |
| 14 | local_defect_sum | 30 | 2.2389683e-13 | 2.8132003e-13 | 1.2896739e-13 | 3.2876501e-13 |
| 14 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 30 | 3405.7333 | 4194.3951 | 1912.4017 | 4873.4742 |
| 15 | goals | 30 | 325.03333 | 25.730008 | 316.2325 | 334 |
| 15 | truncations | 30 | 0.73333333 | 0.73967996 | 0.5 | 1 |
| 15 | shaped_return | 30 | 338.58796 | 26.690395 | 329.43441 | 347.88884 |
| 15 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 30 | 4056.6667 | 1315.8669 | 3533.3333 | 4466.75 |
| 15 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | trap_visits | 30 | 698.43333 | 198.7297 | 630.7525 | 769.10833 |
| 15 | residual_max | 30 | 3.7898009e-16 | 2.1474451e-16 | 3.0454954e-16 | 4.5844331e-16 |
| 15 | local_defect_sum | 30 | -7.4677047e-16 | 7.717383e-16 | -1.034422e-15 | -4.8236399e-16 |
| 15 | beta_final | 30 | 6.8212103e-13 | 2.0540075e-28 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 30 | 287.23333 | 164.38279 | 231.86333 | 345.50917 |
| 15 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 30 | 22.8 | 198.65451 | -44.335 | 94.344167 |
| 16 | goals | 30 | 386.2 | 35.120875 | 374.1325 | 398.93333 |
| 16 | truncations | 30 | 1.4333333 | 0.67891055 | 1.1666667 | 1.6666667 |
| 16 | shaped_return | 30 | 607.33037 | 140.07195 | 559.91554 | 660.38425 |
| 16 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 30 | 2253.3333 | 1397.7157 | 1743.3333 | 2733.3333 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | trap_visits | 30 | 446.23333 | 369.90835 | 314.8525 | 575.3375 |
| 16 | residual_max | 30 | 7.6025254e-07 | 3.3267464e-07 | 6.3551044e-07 | 8.664519e-07 |
| 16 | local_defect_sum | 30 | -0.35417188 | 0.17677912 | -0.41295313 | -0.2906332 |
| 16 | beta_final | 30 | 0.3125 | 0.17292489 | 0.25625 | 0.38125 |
| 16 | early_decays | 30 | 1.0333333 | 0.85028731 | 0.7325 | 1.3333333 |
| 16 | total_decays | 30 | 1.4333333 | 0.67891055 | 1.1666667 | 1.6666667 |
| 16 | excess_trap_vs_sparse | 30 | -229.4 | 369.92027 | -361.00083 | -100.55667 |
| 17 | goals | 30 | 384.53333 | 35.104507 | 372.86583 | 398.00083 |
| 17 | truncations | 30 | 1.4333333 | 0.67891055 | 1.2 | 1.6666667 |
| 17 | shaped_return | 30 | 605.7161 | 140.3563 | 558.0867 | 657.99286 |
| 17 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 30 | 2316.6667 | 1398.0487 | 1799.9167 | 2790.0833 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | trap_visits | 30 | 460.76667 | 370.43243 | 331.12917 | 589.1775 |
| 17 | residual_max | 30 | 8.7281284e-16 | 4.5090255e-16 | 7.1213889e-16 | 1.0329477e-15 |
| 17 | local_defect_sum | 30 | 9.6983185e-14 | 4.6772321e-14 | 8.1139388e-14 | 1.1445508e-13 |
| 17 | beta_final | 30 | 0.3125 | 0.17292489 | 0.25625 | 0.375 |
| 17 | early_decays | 30 | 1.0666667 | 0.86834497 | 0.73333333 | 1.3666667 |
| 17 | total_decays | 30 | 1.4333333 | 0.67891055 | 1.2 | 1.6666667 |
| 17 | excess_trap_vs_sparse | 30 | -214.86667 | 370.40935 | -344.6325 | -86.713333 |
| 18 | goals | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 18 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 18 | shaped_return | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 18 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 30 | 4770 | 131.69976 | 4723.3333 | 4813.4167 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | trap_visits | 30 | 675.63333 | 9.1669697 | 672.4325 | 678.8 |
| 18 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 19 | goals | 30 | 90.866667 | 97.494026 | 56.831667 | 126.96833 |
| 19 | truncations | 30 | 29.133333 | 10.153081 | 25.465 | 32.7675 |
| 19 | shaped_return | 30 | 407.67767 | 84.637312 | 378.02132 | 438.23139 |
| 19 | greedy_success | 30 | 0.6 | 0.49827288 | 0.4232036 | 0.75409372 |
| 19 | greedy_path_success_only | 18 | 20 | 0 | 20 | 20 |
| 19 | threshold_restricted | 30 | 8290 | 1996.9546 | 7556.4167 | 8983.4167 |
| 19 | threshold_attainment | 30 | 0.56666667 | 0.50400693 | 0.39197307 | 0.72622514 |
| 19 | trap_visits | 30 | 219 | 13.141144 | 214.3 | 223.60083 |
| 19 | residual_max | 30 | 0.92351317 | 0.0083809322 | 0.92069252 | 0.92658198 |
| 19 | local_defect_sum | 30 | 21.188667 | 123.63809 | -23.323663 | 64.195004 |
| 19 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 30 | -456.63333 | 13.285936 | -461.53417 | -452.16667 |
| 20 | goals | 30 | 30.933333 | 84.152543 | 3.4333333 | 65.005 |
| 20 | truncations | 30 | 35.066667 | 10.673633 | 30.799167 | 38.600833 |
| 20 | shaped_return | 30 | 486.64975 | 128.83886 | 445.79422 | 539.20973 |
| 20 | greedy_success | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 20 | greedy_path_success_only | 4 | 20 | 0 | 20 | 20 |
| 20 | threshold_restricted | 30 | 9410 | 1729.1317 | 8706.6667 | 9973.3333 |
| 20 | threshold_attainment | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 20 | trap_visits | 30 | 3374.4 | 4173.0327 | 1934.0975 | 4830.885 |
| 20 | residual_max | 30 | 1.1855613e-15 | 3.531579e-16 | 1.0634227e-15 | 1.3049748e-15 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 30 | 2698.7667 | 4172.2813 | 1259.6242 | 4156.5975 |
| 21 | goals | 30 | 303.2 | 22.049161 | 295.46667 | 311.13333 |
| 21 | truncations | 30 | 1.6666667 | 1.0933445 | 1.2666667 | 2.0666667 |
| 21 | shaped_return | 30 | 320.55181 | 22.274894 | 312.77833 | 328.62266 |
| 21 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 30 | 4806.6667 | 466.7816 | 4639.9167 | 4966.6667 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | trap_visits | 30 | 805.6 | 268.26333 | 711.66417 | 900.34833 |
| 21 | residual_max | 30 | 4.9705911e-16 | 2.9229192e-16 | 3.9290892e-16 | 6.0298446e-16 |
| 21 | local_defect_sum | 30 | -6.5396115e-17 | 4.076028e-16 | -2.1343144e-16 | 7.3373092e-17 |
| 21 | beta_final | 30 | 9.094947e-13 | 2.0540075e-28 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 30 | 479.6 | 231.18922 | 398.055 | 558.6075 |
| 21 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 30 | 129.96667 | 268.23465 | 37.396667 | 225.10917 |
| 22 | goals | 30 | 357.23333 | 44.477568 | 341.19833 | 372.90167 |
| 22 | truncations | 30 | 2.3666667 | 0.85028731 | 2.0666667 | 2.6666667 |
| 22 | shaped_return | 30 | 521.19736 | 133.48071 | 474.09063 | 569.75004 |
| 22 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 30 | 3196.6667 | 1470.2764 | 2663.25 | 3720.0833 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | trap_visits | 30 | 590.26667 | 494.85462 | 413.39333 | 771.6225 |
| 22 | residual_max | 30 | 1.0687364e-06 | 2.5401936e-07 | 9.6871795e-07 | 1.1530216e-06 |
| 22 | local_defect_sum | 30 | -0.60196354 | 0.20180225 | -0.67155846 | -0.52823464 |
| 22 | beta_final | 30 | 0.22916667 | 0.13862523 | 0.18125 | 0.28125 |
| 22 | early_decays | 30 | 1.9 | 1.1846722 | 1.4333333 | 2.3 |
| 22 | total_decays | 30 | 2.3666667 | 0.85028731 | 2.0666667 | 2.6666667 |
| 22 | excess_trap_vs_sparse | 30 | -85.366667 | 495.5352 | -261.32833 | 97.374167 |
| 23 | goals | 30 | 349.06667 | 48.769644 | 331.7325 | 366.43333 |
| 23 | truncations | 30 | 2.5666667 | 1.006302 | 2.2333333 | 2.9333333 |
| 23 | shaped_return | 30 | 500.95877 | 136.44686 | 453.31744 | 551.32051 |
| 23 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 30 | 3530 | 1450.3626 | 3016.6667 | 4020 |
| 23 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | trap_visits | 30 | 627.16667 | 524.21449 | 435.83583 | 819.49333 |
| 23 | residual_max | 30 | 5.9422269e-16 | 3.2161265e-16 | 4.8513886e-16 | 7.0997597e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 0.21041667 | 0.1387709 | 0.1625 | 0.2625 |
| 23 | early_decays | 30 | 2.0333333 | 1.3767361 | 1.5333333 | 2.5 |
| 23 | total_decays | 30 | 2.5666667 | 1.006302 | 2.2333333 | 2.9333333 |
| 23 | excess_trap_vs_sparse | 30 | -48.466667 | 524.51178 | -240.575 | 142.06417 |
| 24 | goals | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 24 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 24 | shaped_return | 30 | 303.53333 | 2.7131015 | 302.6 | 304.53333 |
| 24 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 30 | 4770 | 131.69976 | 4723.3333 | 4813.4167 |
| 24 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | trap_visits | 30 | 675.63333 | 9.1669697 | 672.4325 | 678.8 |
| 24 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 25 | goals | 30 | 7.7666667 | 19.123344 | 1.7991667 | 15.000833 |
| 25 | truncations | 30 | 37.266667 | 5.8305576 | 35.066667 | 39.133333 |
| 25 | shaped_return | 30 | 519.58867 | 91.498496 | 487.64614 | 552.78921 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 115.16667 | 9.9484302 | 111.63333 | 118.7 |
| 25 | residual_max | 30 | 1.834417 | 0.022067241 | 1.8267432 | 1.8418188 |
| 25 | local_defect_sum | 30 | -32.509333 | 136.29732 | -79.715808 | 18.072658 |
| 25 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 30 | -560.46667 | 14.947571 | -565.63417 | -555.26667 |
| 26 | goals | 30 | 12.033333 | 37.985009 | 0.26666667 | 27 |
| 26 | truncations | 30 | 36.933333 | 8.685832 | 33.533333 | 39.766667 |
| 26 | shaped_return | 30 | 916.90717 | 75.281724 | 889.76749 | 943.10308 |
| 26 | greedy_success | 30 | 0.1 | 0.30512858 | 0.034599889 | 0.25621083 |
| 26 | greedy_path_success_only | 3 | 20 | 0 | 20 | 20 |
| 26 | threshold_restricted | 30 | 9860 | 495.21852 | 9656.6667 | 10000 |
| 26 | threshold_attainment | 30 | 0.1 | 0.30512858 | 0.034599889 | 0.25621083 |
| 26 | trap_visits | 30 | 3162.9 | 3636.3505 | 1862.5167 | 4436.8242 |
| 26 | residual_max | 30 | 2.4564097e-15 | 7.0087306e-16 | 2.1946472e-15 | 2.6847436e-15 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 30 | 2487.2667 | 3634.9335 | 1187.755 | 3762.1017 |
| 27 | goals | 30 | 256.4 | 17.746491 | 250.9325 | 263.13333 |
| 27 | truncations | 30 | 5.6 | 1.4527026 | 5.0666667 | 6.0675 |
| 27 | shaped_return | 30 | 291.24787 | 18.010267 | 285.71919 | 298.16368 |
| 27 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 30 | 5813.3333 | 360.77821 | 5680 | 5933.3333 |
| 27 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | trap_visits | 30 | 1015.6333 | 402.77935 | 869.5625 | 1160.8708 |
| 27 | residual_max | 30 | 9.6460805e-16 | 4.583363e-16 | 8.0077916e-16 | 1.1388648e-15 |
| 27 | local_defect_sum | 30 | -3.6685415e-16 | 8.6283438e-16 | -6.9378274e-16 | -8.3341356e-17 |
| 27 | beta_final | 30 | 1.8189894e-12 | 4.108015e-28 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 30 | 1118.7 | 489.88487 | 941.88667 | 1288.0992 |
| 27 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 30 | 340 | 402.15154 | 195.74583 | 485.28083 |
| 28 | goals | 30 | 260.9 | 43.629593 | 246.93167 | 277.63583 |
| 28 | truncations | 30 | 6.2 | 1.9009979 | 5.4991667 | 6.8666667 |
| 28 | shaped_return | 30 | 349.83914 | 122.67392 | 310.25965 | 397.60783 |
| 28 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 30 | 5703.3333 | 1084.2074 | 5290 | 6043.4167 |
| 28 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | trap_visits | 30 | 1046.1333 | 578.3264 | 831.30917 | 1251.0783 |
| 28 | residual_max | 30 | 2.1666917e-06 | 5.2191595e-07 | 1.9710938e-06 | 2.3375097e-06 |
| 28 | local_defect_sum | 30 | -1.5160602 | 0.34006421 | -1.6268591 | -1.3871603 |
| 28 | beta_final | 30 | 0.071614583 | 0.12790985 | 0.030989583 | 0.12240885 |
| 28 | early_decays | 30 | 5.2666667 | 2.4202213 | 4.3666667 | 6.1333333 |
| 28 | total_decays | 30 | 6.2 | 1.9009979 | 5.4991667 | 6.8666667 |
| 28 | excess_trap_vs_sparse | 30 | 370.5 | 578.62082 | 156.95083 | 576.4525 |
| 29 | goals | 30 | 256.56667 | 41.044705 | 243.56583 | 272.63417 |
| 29 | truncations | 30 | 6.5666667 | 2.0457413 | 5.8 | 7.2341667 |
| 29 | shaped_return | 30 | 343.85064 | 122.09892 | 304.89763 | 390.98008 |
| 29 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 30 | 5773.3333 | 1043.5131 | 5350 | 6103.3333 |
| 29 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | trap_visits | 30 | 1071 | 570.52027 | 863.4975 | 1275.25 |
| 29 | residual_max | 30 | 1.0347148e-15 | 6.1885587e-16 | 8.1918967e-16 | 1.2534469e-15 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.066861979 | 0.12942531 | 0.026497396 | 0.11634928 |
| 29 | early_decays | 30 | 5.6333333 | 2.2358109 | 4.8325 | 6.3666667 |
| 29 | total_decays | 30 | 6.5666667 | 2.0457413 | 5.8 | 7.2341667 |
| 29 | excess_trap_vs_sparse | 30 | 395.36667 | 570.47412 | 188.43 | 598.925 |
| 30 | goals | 30 | 298.86667 | 3.8928168 | 297.43333 | 300.23333 |
| 30 | truncations | 30 | 1.9333333 | 0.73967996 | 1.6666667 | 2.2 |
| 30 | shaped_return | 30 | 298.86667 | 3.8928168 | 297.43333 | 300.23333 |
| 30 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 30 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 30 | threshold_restricted | 30 | 4993.3333 | 148.40144 | 4940 | 5046.6667 |
| 30 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 30 | trap_visits | 30 | 698.9 | 11.812763 | 694.79917 | 703.23333 |
| 30 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 30 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 30 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 30 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 30 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 31 | goals | 30 | 29.466667 | 86.819167 | 1.3333333 | 62.501667 |
| 31 | truncations | 30 | 36.066667 | 10.003218 | 32.366667 | 39.266667 |
| 31 | shaped_return | 30 | 337.21408 | 83.620771 | 310.21506 | 368.4931 |
| 31 | greedy_success | 30 | 0.1 | 0.30512858 | 0.034599889 | 0.25621083 |
| 31 | greedy_path_success_only | 3 | 20 | 0 | 20 | 20 |
| 31 | threshold_restricted | 30 | 9440 | 1724.5889 | 8793.3333 | 10000 |
| 31 | threshold_attainment | 30 | 0.1 | 0.30512858 | 0.034599889 | 0.25621083 |
| 31 | trap_visits | 30 | 220.03333 | 9.9947687 | 216.9325 | 223.6 |
| 31 | residual_max | 30 | 0.92304687 | 0.0097092046 | 0.91976425 | 0.92653741 |
| 31 | local_defect_sum | 30 | 61.248167 | 119.29316 | 17.274292 | 100.55071 |
| 31 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 31 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 31 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 31 | excess_trap_vs_sparse | 30 | -478.86667 | 14.478839 | -483.7675 | -473.79833 |
| 32 | goals | 30 | 79.7 | 134.52705 | 36.8225 | 128.40083 |
| 32 | truncations | 30 | 29.9 | 15.652145 | 23.999167 | 35.001667 |
| 32 | shaped_return | 30 | 566.85125 | 206.35137 | 499.50461 | 642.37408 |
| 32 | greedy_success | 30 | 0.26666667 | 0.44977645 | 0.14182663 | 0.44447962 |
| 32 | greedy_path_success_only | 8 | 20 | 0 | 20 | 20 |
| 32 | threshold_restricted | 30 | 8373.3333 | 2896.3632 | 7326.5 | 9306.6667 |
| 32 | threshold_attainment | 30 | 0.26666667 | 0.44977645 | 0.14182663 | 0.44447962 |
| 32 | trap_visits | 30 | 3810.4 | 4546.1013 | 2228.7608 | 5405.26 |
| 32 | residual_max | 30 | 9.8555116e-16 | 3.935212e-16 | 8.4746725e-16 | 1.1131177e-15 |
| 32 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 32 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 32 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 32 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 32 | excess_trap_vs_sparse | 30 | 3111.5 | 4544.3187 | 1534.4883 | 4705.9067 |
| 33 | goals | 30 | 367.46667 | 49.575949 | 349.56417 | 384.33917 |
| 33 | truncations | 30 | 1.9333333 | 0.86834497 | 1.6333333 | 2.2333333 |
| 33 | shaped_return | 30 | 589.96041 | 152.92267 | 537.40913 | 644.93366 |
| 33 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 33 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 33 | threshold_restricted | 30 | 2853.3333 | 1734.1864 | 2246.5 | 3446.75 |
| 33 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 33 | trap_visits | 30 | 558 | 443.12581 | 406.16417 | 710.32833 |
| 33 | residual_max | 30 | 5.6990012e-16 | 3.3504097e-16 | 4.5605834e-16 | 6.8839404e-16 |
| 33 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 33 | beta_final | 30 | 0.3125 | 0.19900074 | 0.24583333 | 0.39166667 |
| 33 | early_decays | 30 | 1.5333333 | 1.0742546 | 1.1333333 | 1.9 |
| 33 | total_decays | 30 | 1.9333333 | 0.86834497 | 1.6333333 | 2.2333333 |
| 33 | excess_trap_vs_sparse | 30 | -140.9 | 442.25405 | -292.28417 | 11.8075 |
| 34 | goals | 30 | 300.2 | 2.845444 | 299.2 | 301.23333 |
| 34 | truncations | 30 | 1.5666667 | 0.56832078 | 1.3666667 | 1.7666667 |
| 34 | shaped_return | 30 | 300.2 | 2.845444 | 299.2 | 301.23333 |
| 34 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 34 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 34 | threshold_restricted | 30 | 4970 | 141.78663 | 4916.6667 | 5016.6667 |
| 34 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 34 | trap_visits | 30 | 696.76667 | 7.2667563 | 694.13333 | 699.2675 |
| 34 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 34 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 34 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 34 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 34 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 34 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 35 | goals | 30 | 8 | 38.425028 | 0.33333333 | 22.3 |
| 35 | truncations | 30 | 38.533333 | 4.739659 | 36.633333 | 39.766667 |
| 35 | shaped_return | 30 | 314.1585 | 48.187597 | 298.71465 | 331.93388 |
| 35 | greedy_success | 30 | 0.033333333 | 0.18257419 | 0.0059085904 | 0.16670391 |
| 35 | greedy_path_success_only | 1 | 20 | — | 20 | 20 |
| 35 | threshold_restricted | 30 | 9866.6667 | 730.29674 | 9600 | 10000 |
| 35 | threshold_attainment | 30 | 0.033333333 | 0.18257419 | 0.0059085904 | 0.16670391 |
| 35 | trap_visits | 30 | 218.3 | 6.2761178 | 216.16583 | 220.43417 |
| 35 | residual_max | 30 | 0.924626 | 0.0071342014 | 0.92223029 | 0.92731694 |
| 35 | local_defect_sum | 30 | 78.412 | 78.890598 | 50.538108 | 106.14015 |
| 35 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 35 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 35 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 35 | excess_trap_vs_sparse | 30 | -478.46667 | 9.3835268 | -481.83333 | -475.23333 |
| 36 | goals | 30 | 44.266667 | 99.534064 | 11.9325 | 84.86 |
| 36 | truncations | 30 | 33.3 | 12.863072 | 28.166667 | 37.434167 |
| 36 | shaped_return | 30 | 509.43717 | 152.84907 | 461.2328 | 571.45378 |
| 36 | greedy_success | 30 | 0.16666667 | 0.37904902 | 0.073365424 | 0.33564351 |
| 36 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 36 | threshold_restricted | 30 | 9166.6667 | 2025.243 | 8299.8333 | 9790.4167 |
| 36 | threshold_attainment | 30 | 0.16666667 | 0.37904902 | 0.073365424 | 0.33564351 |
| 36 | trap_visits | 30 | 3741.3 | 4568.1974 | 2153.3392 | 5351.8875 |
| 36 | residual_max | 30 | 9.574961e-16 | 3.7463506e-16 | 8.3303217e-16 | 1.0823549e-15 |
| 36 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 36 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 36 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 36 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 36 | excess_trap_vs_sparse | 30 | 3044.5333 | 4567.063 | 1457.2483 | 4653.5392 |
| 37 | goals | 30 | 369.06667 | 49.718472 | 351.93167 | 387.00583 |
| 37 | truncations | 30 | 1.9333333 | 0.94443318 | 1.6 | 2.2666667 |
| 37 | shaped_return | 30 | 594.9473 | 167.36658 | 538.07688 | 656.30218 |
| 37 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 37 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 37 | threshold_restricted | 30 | 2793.3333 | 1781.5014 | 2153.25 | 3403.3333 |
| 37 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 37 | trap_visits | 30 | 509.4 | 490.28342 | 336.15833 | 681.78667 |
| 37 | residual_max | 30 | 5.9753277e-16 | 3.2204281e-16 | 4.8584425e-16 | 7.1529469e-16 |
| 37 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 37 | beta_final | 30 | 0.32083333 | 0.20937956 | 0.25416667 | 0.4 |
| 37 | early_decays | 30 | 1.6333333 | 1.1885469 | 1.2 | 2.0333333 |
| 37 | total_decays | 30 | 1.9333333 | 0.94443318 | 1.6 | 2.2666667 |
| 37 | excess_trap_vs_sparse | 30 | -187.36667 | 489.59332 | -360.13917 | -14.128333 |
| 38 | goals | 30 | 302.33333 | 2.6824247 | 301.4 | 303.23333 |
| 38 | truncations | 30 | 2.0333333 | 0.55605342 | 1.8333333 | 2.2333333 |
| 38 | shaped_return | 30 | 303.48694 | 2.6683746 | 302.56469 | 304.39885 |
| 38 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 38 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 38 | threshold_restricted | 30 | 4826.6667 | 90.718714 | 4796.6667 | 4860 |
| 38 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 38 | trap_visits | 30 | 689.9 | 23.888173 | 681.89667 | 698.5675 |
| 38 | residual_max | 30 | 2.0737166e-16 | 1.2597813e-16 | 1.6459583e-16 | 2.5268276e-16 |
| 38 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 38 | beta_final | 30 | 1.9952704e-99 | 1.0677345e-98 | 7.8857933e-102 | 5.9070987e-99 |
| 38 | early_decays | 30 | 7.2 | 6.5674222 | 5.2 | 9.6333333 |
| 38 | total_decays | 30 | 170.66667 | 4.8161605 | 169 | 172.43333 |
| 38 | excess_trap_vs_sparse | 30 | 14.266667 | 26.225722 | 5.3666667 | 23.635 |
| 39 | goals | 30 | 303.03333 | 3.2745975 | 301.83333 | 304.16667 |
| 39 | truncations | 30 | 1.9 | 0.60742532 | 1.7 | 2.1333333 |
| 39 | shaped_return | 30 | 304.47908 | 3.2095537 | 303.30006 | 305.59477 |
| 39 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 39 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 39 | threshold_restricted | 30 | 4790 | 132.22238 | 4743.3333 | 4840 |
| 39 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 39 | trap_visits | 30 | 690.7 | 31.877081 | 679.49917 | 701.76833 |
| 39 | residual_max | 30 | 1.6173724e-16 | 1.6424568e-16 | 1.0762067e-16 | 2.2595327e-16 |
| 39 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 39 | beta_final | 30 | 7.5233987e-50 | 2.7418925e-49 | 4.7291891e-51 | 1.889344e-49 |
| 39 | early_decays | 30 | 8.6 | 9.3129498 | 5.6666667 | 12.168333 |
| 39 | total_decays | 30 | 168.93333 | 5.284547 | 167.06667 | 170.76667 |
| 39 | excess_trap_vs_sparse | 30 | 15.066667 | 34.309879 | 3.5 | 27.069167 |
| 40 | goals | 30 | 344.86667 | 37.094226 | 332.53333 | 358.36917 |
| 40 | truncations | 30 | 0.53333333 | 0.68144539 | 0.3 | 0.76666667 |
| 40 | shaped_return | 30 | 360.23855 | 52.447955 | 343.57063 | 379.96397 |
| 40 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 40 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 40 | threshold_restricted | 30 | 3420 | 1658.0836 | 2823.25 | 3946.6667 |
| 40 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 40 | trap_visits | 30 | 587.3 | 160.79461 | 530.59667 | 641.16917 |
| 40 | residual_max | 30 | 2.7100737e-16 | 8.9583494e-17 | 2.3671062e-16 | 3.023965e-16 |
| 40 | local_defect_sum | 30 | 1.0813304e-15 | 9.5684286e-16 | 7.0198522e-16 | 1.3898908e-15 |
| 40 | beta_final | 30 | 6.3658014e-06 | 1.668645e-05 | 1.7728988e-06 | 1.2939822e-05 |
| 40 | early_decays | 30 | 5.3666667 | 4.2221365 | 3.9666667 | 6.8666667 |
| 40 | total_decays | 30 | 136.8 | 29.012958 | 126.36583 | 146.6375 |
| 40 | excess_trap_vs_sparse | 30 | -88.333333 | 162.76773 | -145.83667 | -33.964167 |
| 41 | goals | 30 | 400.23333 | 46.428799 | 384.1 | 416.2 |
| 41 | truncations | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 41 | shaped_return | 30 | 589.14373 | 162.0466 | 533.31359 | 647.51233 |
| 41 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 41 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 41 | threshold_restricted | 30 | 1500 | 1727.2661 | 903.33333 | 2106.75 |
| 41 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 41 | trap_visits | 30 | 391.3 | 297.12683 | 282.25917 | 490.77333 |
| 41 | residual_max | 30 | 2.1678347e-16 | 1.0334321e-16 | 1.825495e-16 | 2.547173e-16 |
| 41 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 41 | beta_final | 30 | 0.2625 | 0.18379969 | 0.2 | 0.325 |
| 41 | early_decays | 30 | 0.33333333 | 0.4794633 | 0.16666667 | 0.5 |
| 41 | total_decays | 30 | 0.63333333 | 0.49013252 | 0.46666667 | 0.8 |
| 41 | excess_trap_vs_sparse | 30 | -284.33333 | 300.90213 | -394.90583 | -183.66333 |
| 42 | goals | 30 | 434.36667 | 10.169201 | 430.9325 | 437.9 |
| 42 | truncations | 30 | 0.86666667 | 0.77607915 | 0.6 | 1.1333333 |
| 42 | shaped_return | 30 | 748.64616 | 36.389375 | 736.17801 | 761.49988 |
| 42 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 42 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 42 | threshold_restricted | 30 | 506.66667 | 299.34795 | 403.33333 | 610 |
| 42 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 42 | trap_visits | 30 | 287.33333 | 204.58492 | 214.69917 | 356.68917 |
| 42 | residual_max | 30 | 3.4639052e-16 | 1.6025661e-16 | 2.9430234e-16 | 4.0736302e-16 |
| 42 | local_defect_sum | 30 | 3.0997542e-14 | 3.5483325e-14 | 1.9358271e-14 | 4.3398546e-14 |
| 42 | beta_final | 30 | 0.45783333 | 0.037062001 | 0.445 | 0.47083333 |
| 42 | early_decays | 30 | 0.56666667 | 0.85835984 | 0.26666667 | 0.86666667 |
| 42 | total_decays | 30 | 0.86666667 | 0.77607915 | 0.6 | 1.1333333 |
| 42 | excess_trap_vs_sparse | 30 | -388.3 | 208.11621 | -461.27583 | -317.06333 |
| 43 | goals | 30 | 411.56667 | 48.606572 | 393.09917 | 427.00083 |
| 43 | truncations | 30 | 1.5 | 1.6135205 | 0.93333333 | 2.0666667 |
| 43 | shaped_return | 30 | 710.78688 | 141.03261 | 658.6981 | 753.65543 |
| 43 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 43 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 43 | threshold_restricted | 30 | 1186.6667 | 1578.0244 | 690 | 1766.9167 |
| 43 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 43 | trap_visits | 30 | 519.43333 | 510.55208 | 347.60083 | 700.88833 |
| 43 | residual_max | 30 | 3.1377076e-16 | 1.524973e-16 | 2.6400808e-16 | 3.7036022e-16 |
| 43 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 43 | beta_final | 30 | 0.4375 | 0.14214338 | 0.3875 | 0.475 |
| 43 | early_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 43 | total_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 43 | excess_trap_vs_sparse | 30 | -156.2 | 513.80463 | -328.20583 | 27.7525 |
| 44 | goals | 30 | 421.16667 | 28.881546 | 410.49833 | 430.635 |
| 44 | truncations | 30 | 1.5 | 1.6135205 | 0.93333333 | 2.0666667 |
| 44 | shaped_return | 30 | 733.55883 | 90.063971 | 699.83452 | 761.68173 |
| 44 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 44 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 44 | threshold_restricted | 30 | 966.66667 | 1102.4529 | 603.33333 | 1370 |
| 44 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 44 | trap_visits | 30 | 472 | 434.53304 | 322.21167 | 629.04917 |
| 44 | residual_max | 30 | 3.1377076e-16 | 1.524973e-16 | 2.6400808e-16 | 3.7036022e-16 |
| 44 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 44 | beta_final | 30 | 0.45833333 | 0.094762255 | 0.425 | 0.48333333 |
| 44 | early_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 44 | total_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 44 | excess_trap_vs_sparse | 30 | -203.63333 | 437.65854 | -354.03917 | -46.656667 |
| 45 | goals | 30 | 426.1 | 20.484393 | 418.8 | 433.03417 |
| 45 | truncations | 30 | 1.5 | 1.6135205 | 0.93333333 | 2.0666667 |
| 45 | shaped_return | 30 | 759.93726 | 34.254451 | 747.45344 | 771.29241 |
| 45 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 45 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 45 | threshold_restricted | 30 | 660 | 519.6816 | 480 | 846.66667 |
| 45 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 45 | trap_visits | 30 | 460.86667 | 418.94035 | 317.02 | 609.91167 |
| 45 | residual_max | 30 | 3.1727797e-16 | 1.5688276e-16 | 2.6478014e-16 | 3.7591264e-16 |
| 45 | local_defect_sum | 30 | 4.1522341e-15 | 9.4451726e-15 | 1.6367e-15 | 7.5347136e-15 |
| 45 | beta_final | 30 | 0.49166667 | 0.018952451 | 0.485 | 0.49666667 |
| 45 | early_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 45 | total_decays | 30 | 0.16666667 | 0.37904902 | 0.066666667 | 0.3 |
| 45 | excess_trap_vs_sparse | 30 | -214.76667 | 422.0052 | -359.315 | -64.8675 |
| 46 | goals | 30 | 298.96667 | 3.2215153 | 297.8 | 300.1 |
| 46 | truncations | 30 | 2.2666667 | 0.58329228 | 2.0666667 | 2.4666667 |
| 46 | shaped_return | 30 | 301.45426 | 3.1927079 | 300.31844 | 302.57377 |
| 46 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 46 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 46 | threshold_restricted | 30 | 4853.3333 | 116.65846 | 4813.3333 | 4893.3333 |
| 46 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 46 | trap_visits | 30 | 705.06667 | 45.614527 | 689.49917 | 721.50167 |
| 46 | residual_max | 30 | 7.8071086e-16 | 4.4515709e-16 | 6.2332723e-16 | 9.3458712e-16 |
| 46 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 46 | beta_final | 30 | 2.501174e-100 | 1.3345408e-99 | 1.518254e-102 | 7.4551026e-100 |
| 46 | early_decays | 30 | 18.866667 | 10.427858 | 15.199167 | 22.366667 |
| 46 | total_decays | 30 | 172.86667 | 5.1910622 | 171 | 174.7 |
| 46 | excess_trap_vs_sparse | 30 | 29.433333 | 47.460098 | 13.498333 | 46.634167 |
| 47 | goals | 30 | 298.6 | 3.7838131 | 297.23333 | 299.93333 |
| 47 | truncations | 30 | 2.1333333 | 0.50741626 | 1.9666667 | 2.3 |
| 47 | shaped_return | 30 | 301.7871 | 3.7088525 | 300.45108 | 303.0834 |
| 47 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 47 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 47 | threshold_restricted | 30 | 4910 | 115.51981 | 4870 | 4950 |
| 47 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 47 | trap_visits | 30 | 710.93333 | 55.963617 | 692.06583 | 731.13333 |
| 47 | residual_max | 30 | 5.9287332e-16 | 3.267448e-16 | 4.6951155e-16 | 7.0334958e-16 |
| 47 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 47 | beta_final | 30 | 2.5927093e-50 | 8.6378001e-50 | 1.9085883e-51 | 6.0074279e-50 |
| 47 | early_decays | 30 | 17.866667 | 9.434834 | 14.6325 | 21.033333 |
| 47 | total_decays | 30 | 172.3 | 6.0864462 | 170.2325 | 174.3 |
| 47 | excess_trap_vs_sparse | 30 | 35.3 | 57.417497 | 16.365833 | 56.166667 |
| 48 | goals | 30 | 307.93333 | 28.385199 | 298.79833 | 318.76667 |
| 48 | truncations | 30 | 1.8 | 0.99654576 | 1.4333333 | 2.1333333 |
| 48 | shaped_return | 30 | 321.78925 | 32.193788 | 311.62125 | 334.15377 |
| 48 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 48 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 48 | threshold_restricted | 30 | 4513.3333 | 1170.8333 | 4046.6667 | 4860 |
| 48 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 48 | trap_visits | 30 | 749.8 | 227.23759 | 670.33083 | 828.645 |
| 48 | residual_max | 30 | 7.4919329e-16 | 3.1267846e-16 | 6.3721527e-16 | 8.6215518e-16 |
| 48 | local_defect_sum | 30 | 2.1218867e-15 | 1.9416449e-15 | 1.4333605e-15 | 2.7771021e-15 |
| 48 | beta_final | 30 | 8.2947907e-06 | 4.4288766e-05 | 4.2492572e-08 | 2.4756976e-05 |
| 48 | early_decays | 30 | 15.166667 | 7.970131 | 12.4325 | 17.9 |
| 48 | total_decays | 30 | 165.43333 | 24.253949 | 156.19917 | 173.23333 |
| 48 | excess_trap_vs_sparse | 30 | 74.166667 | 226.81742 | -5.9033333 | 153.70583 |
| 49 | goals | 30 | 311.83333 | 47.485812 | 295.43167 | 329.80083 |
| 49 | truncations | 30 | 2.7666667 | 1.3308886 | 2.2666667 | 3.2333333 |
| 49 | shaped_return | 30 | 378.20622 | 114.24961 | 338.93469 | 421.53988 |
| 49 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 49 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 49 | threshold_restricted | 30 | 4553.3333 | 1072.134 | 4143.3333 | 4916.75 |
| 49 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 49 | trap_visits | 30 | 735.23333 | 421.50377 | 581.48833 | 886.93417 |
| 49 | residual_max | 30 | 5.4336918e-16 | 3.4348357e-16 | 4.2121347e-16 | 6.6404539e-16 |
| 49 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 49 | beta_final | 30 | 0.079882812 | 0.10603111 | 0.044228516 | 0.12021484 |
| 49 | early_decays | 30 | 1.9666667 | 1.2452207 | 1.5 | 2.3666667 |
| 49 | total_decays | 30 | 2.7666667 | 1.3308886 | 2.2666667 | 3.2333333 |
| 49 | excess_trap_vs_sparse | 30 | 59.6 | 421.90018 | -93.238333 | 211.48167 |
| 50 | goals | 30 | 341.76667 | 25.633603 | 332.99833 | 351.4675 |
| 50 | truncations | 30 | 7.5 | 2.8617574 | 6.4666667 | 8.5333333 |
| 50 | shaped_return | 30 | 669.53419 | 113.71445 | 629.82624 | 711.17413 |
| 50 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 50 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 50 | threshold_restricted | 30 | 2923.3333 | 677.05413 | 2663.3333 | 3150 |
| 50 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 50 | trap_visits | 30 | 926.63333 | 1035.9274 | 568.42167 | 1294.2892 |
| 50 | residual_max | 30 | 1.8492509e-15 | 8.7098156e-16 | 1.5585863e-15 | 2.1770164e-15 |
| 50 | local_defect_sum | 30 | 4.5086388e-14 | 1.0112819e-13 | 1.1534214e-14 | 8.0717502e-14 |
| 50 | beta_final | 30 | 0.47524791 | 0.15611116 | 0.42091704 | 0.53242568 |
| 50 | early_decays | 30 | 5.8666667 | 3.9543371 | 4.4 | 7.2333333 |
| 50 | total_decays | 30 | 7.5 | 2.8617574 | 6.4666667 | 8.5333333 |
| 50 | excess_trap_vs_sparse | 30 | 251 | 1035.9901 | -108.89 | 620.07667 |
| 51 | goals | 30 | 293.7 | 60.615322 | 270.5 | 313.8675 |
| 51 | truncations | 30 | 7.4666667 | 2.8615565 | 6.5333333 | 8.5341667 |
| 51 | shaped_return | 30 | 513.70532 | 135.39337 | 468.05081 | 566.13095 |
| 51 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 51 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 51 | threshold_restricted | 30 | 4830 | 1389.4057 | 4363.25 | 5376.75 |
| 51 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 51 | trap_visits | 30 | 947 | 810.00196 | 667.895 | 1218.52 |
| 51 | residual_max | 30 | 8.1443163e-16 | 4.0240646e-16 | 6.7183061e-16 | 9.5541946e-16 |
| 51 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 51 | beta_final | 30 | 0.29375 | 0.24954161 | 0.2125 | 0.39375 |
| 51 | early_decays | 30 | 0.93333333 | 0.63968383 | 0.7 | 1.1666667 |
| 51 | total_decays | 30 | 1.0666667 | 0.52083046 | 0.86666667 | 1.2666667 |
| 51 | excess_trap_vs_sparse | 30 | 271.36667 | 809.15479 | -7.6375 | 543.94583 |
| 52 | goals | 30 | 297.66667 | 54.331253 | 277.56083 | 315.2375 |
| 52 | truncations | 30 | 9 | 2.9827088 | 7.9 | 10.034167 |
| 52 | shaped_return | 30 | 583.30383 | 124.87439 | 543.29343 | 631.1464 |
| 52 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 52 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 52 | threshold_restricted | 30 | 4453.3333 | 1438.326 | 3966.5833 | 4973.4167 |
| 52 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 52 | trap_visits | 30 | 1053.4 | 1005.8314 | 698.2525 | 1402.235 |
| 52 | residual_max | 30 | 8.4520666e-16 | 3.8072832e-16 | 7.1256596e-16 | 9.7609745e-16 |
| 52 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 52 | beta_final | 30 | 0.40833333 | 0.23196437 | 0.33333333 | 0.5 |
| 52 | early_decays | 30 | 1.3 | 0.83666003 | 0.96666667 | 1.6 |
| 52 | total_decays | 30 | 1.4666667 | 0.68144539 | 1.2 | 1.7 |
| 52 | excess_trap_vs_sparse | 30 | 377.76667 | 1004.8276 | 25 | 726.34583 |
| 53 | goals | 30 | 160 | 74.499248 | 133.9325 | 189.47167 |
| 53 | truncations | 30 | 21.8 | 7.8845112 | 18.8 | 24.5 |
| 53 | shaped_return | 30 | 564.6659 | 141.95811 | 516.9956 | 619.51745 |
| 53 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 53 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 53 | threshold_restricted | 30 | 6813.3333 | 1720.8124 | 6169.9167 | 7440 |
| 53 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 53 | trap_visits | 30 | 2337.0667 | 2412.0272 | 1495.005 | 3207.4625 |
| 53 | residual_max | 30 | 2.0062601e-15 | 5.8882533e-16 | 1.788755e-15 | 2.2173816e-15 |
| 53 | local_defect_sum | 30 | 2.4142956e-14 | 1.0935676e-13 | -1.4962071e-14 | 6.0712329e-14 |
| 53 | beta_final | 30 | 0.66410431 | 0.16962762 | 0.60516785 | 0.72768818 |
| 53 | early_decays | 30 | 3.4 | 2.4438522 | 2.5325 | 4.2341667 |
| 53 | total_decays | 30 | 4.1666667 | 2.3205727 | 3.3 | 4.9675 |
| 53 | excess_trap_vs_sparse | 30 | 1661.4333 | 2411.8927 | 820.41833 | 2531.9517 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 1 − 18 | goals | 33.9 | 2.7209278 | 32.9, 34.866667 | 30 / 0 / 0 |
| 1 − 18 | trap_visits | -149.8 | 9.0378514 | -152.9675, -146.63333 | 0 / 0 / 30 |
| 2 − 18 | goals | 106.96667 | 2.735253 | 105.96667, 107.93333 | 30 / 0 / 0 |
| 2 − 18 | trap_visits | -450.43333 | 9.8844473 | -453.7675, -447.06667 | 0 / 0 / 30 |
| 3 − 18 | goals | 7.2666667 | 3.0954175 | 6.1333333, 8.3 | 29 / 1 / 0 |
| 3 − 18 | trap_visits | -0.26666667 | 13.080476 | -4.7, 4.4 | 13 / 3 / 14 |
| 4 − 18 | goals | 106.96667 | 2.735253 | 105.96667, 107.93333 | 30 / 0 / 0 |
| 4 − 18 | trap_visits | -450.43333 | 9.8844473 | -453.7675, -447.06667 | 0 / 0 / 30 |
| 5 − 18 | goals | 106.96667 | 2.735253 | 105.96667, 107.93333 | 30 / 0 / 0 |
| 5 − 18 | trap_visits | -450.43333 | 9.8844473 | -453.7675, -447.06667 | 0 / 0 / 30 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 18 | goals | 69.633333 | 2.735253 | 68.633333, 70.633333 | 30 / 0 / 0 |
| 7 − 18 | trap_visits | -274.96667 | 10.60736 | -278.7, -271.33167 | 0 / 0 / 30 |
| 8 − 18 | goals | 119.16667 | 27.105265 | 109.39667, 128.0675 | 30 / 0 / 0 |
| 8 − 18 | trap_visits | -145.96667 | 538.42481 | -326.43667, 52.415833 | 10 / 0 / 20 |
| 9 − 18 | goals | 29.2 | 17.110997 | 23.230833, 35.000833 | 29 / 1 / 0 |
| 9 − 18 | trap_visits | -42.1 | 100.78326 | -76.3675, -5.8658333 | 9 / 0 / 21 |
| 10 − 18 | goals | 122.43333 | 21.126358 | 115.09833, 129.8 | 30 / 0 / 0 |
| 10 − 18 | trap_visits | -418.53333 | 176.16308 | -482.87667, -359.06583 | 0 / 0 / 30 |
| 11 − 18 | goals | 121.93333 | 21.261805 | 114.56667, 129.33333 | 30 / 0 / 0 |
| 11 − 18 | trap_visits | -407.5 | 184.13521 | -474.40917, -345.64 | 0 / 0 / 30 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 13 − 18 | goals | -61.533333 | 106.69251 | -100.25417, -23.5 | 10 / 0 / 20 |
| 13 − 18 | trap_visits | -381.43333 | 12.615489 | -385.86667, -377 | 0 / 0 / 30 |
| 14 − 18 | goals | -182.73333 | 166.28163 | -241.13417, -120.8625 | 7 / 0 / 23 |
| 14 − 18 | trap_visits | 3405.7333 | 4194.3951 | 1912.4017, 4873.4742 | 19 / 0 / 11 |
| 15 − 18 | goals | 21.5 | 25.947892 | 12.6, 30.566667 | 19 / 0 / 11 |
| 15 − 18 | trap_visits | 22.8 | 198.65451 | -44.335, 94.344167 | 11 / 0 / 19 |
| 16 − 18 | goals | 82.666667 | 35.626737 | 70.399167, 95.766667 | 30 / 0 / 0 |
| 16 − 18 | trap_visits | -229.4 | 369.92027 | -361.00083, -100.55667 | 12 / 0 / 18 |
| 17 − 18 | goals | 81 | 35.655439 | 68.930833, 94.768333 | 30 / 0 / 0 |
| 17 − 18 | trap_visits | -214.86667 | 370.40935 | -344.6325, -86.713333 | 12 / 0 / 18 |
| 19 − 18 | goals | -212.66667 | 98.166408 | -246.8375, -176.25917 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | -456.63333 | 13.285936 | -461.53417, -452.16667 | 0 / 0 / 30 |
| 20 − 18 | goals | -272.6 | 84.484889 | -300.13333, -238.3925 | 1 / 0 / 29 |
| 20 − 18 | trap_visits | 2698.7667 | 4172.2813 | 1259.6242, 4156.5975 | 13 / 0 / 17 |
| 21 − 18 | goals | -0.33333333 | 22.597426 | -8.1666667, 7.8008333 | 14 / 0 / 16 |
| 21 − 18 | trap_visits | 129.96667 | 268.23465 | 37.396667, 225.10917 | 14 / 0 / 16 |
| 22 − 18 | goals | 53.7 | 45.018885 | 37.465, 69.739167 | 28 / 0 / 2 |
| 22 − 18 | trap_visits | -85.366667 | 495.5352 | -261.32833, 97.374167 | 12 / 0 / 18 |
| 23 − 18 | goals | 45.533333 | 49.250054 | 27.7975, 62.835 | 23 / 0 / 7 |
| 23 − 18 | trap_visits | -48.466667 | 524.51178 | -240.575, 142.06417 | 12 / 0 / 18 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 25 − 18 | goals | -295.76667 | 19.881864 | -302.13417, -288.26583 | 0 / 0 / 30 |
| 25 − 18 | trap_visits | -560.46667 | 14.947571 | -565.63417, -555.26667 | 0 / 0 / 30 |
| 26 − 18 | goals | -291.5 | 39.210088 | -303.63333, -275.93333 | 0 / 0 / 30 |
| 26 − 18 | trap_visits | 2487.2667 | 3634.9335 | 1187.755, 3762.1017 | 16 / 0 / 14 |
| 27 − 18 | goals | -47.133333 | 18.210897 | -52.8675, -40.199167 | 1 / 0 / 29 |
| 27 − 18 | trap_visits | 340 | 402.15154 | 195.74583, 485.28083 | 20 / 0 / 10 |
| 28 − 18 | goals | -42.633333 | 44.697052 | -57.005, -25.566667 | 3 / 0 / 27 |
| 28 − 18 | trap_visits | 370.5 | 578.62082 | 156.95083, 576.4525 | 18 / 0 / 12 |
| 29 − 18 | goals | -46.966667 | 42.038146 | -60.333333, -30.498333 | 3 / 1 / 26 |
| 29 − 18 | trap_visits | 395.36667 | 570.47412 | 188.43, 598.925 | 19 / 0 / 11 |
| 30 − 18 | goals | -4.6666667 | 4.4900913 | -6.2, -3.1333333 | 3 / 1 / 26 |
| 30 − 18 | trap_visits | 23.266667 | 14.335712 | 18.5, 28.534167 | 30 / 0 / 0 |
| 31 − 19 | goals | -61.4 | 121.93118 | -102.97, -16.960833 | 4 / 5 / 21 |
| 31 − 19 | trap_visits | 1.0333333 | 15.280105 | -4.2666667, 6.7341667 | 16 / 1 / 13 |
| 31 − 30 | goals | -269.4 | 87.890841 | -297.7, -235.94583 | 2 / 0 / 28 |
| 31 − 30 | trap_visits | -478.86667 | 14.478839 | -483.7675, -473.79833 | 0 / 0 / 30 |
| 32 − 20 | goals | 48.766667 | 108.03661 | 14.199167, 88.000833 | 11 / 16 / 3 |
| 32 − 20 | trap_visits | 436 | 1301.4863 | -4.2408333, 923.97583 | 15 / 3 / 12 |
| 32 − 30 | goals | -219.16667 | 135.05888 | -263.53417, -170.52333 | 2 / 0 / 28 |
| 32 − 30 | trap_visits | 3111.5 | 4544.3187 | 1534.4883, 4705.9067 | 14 / 0 / 16 |
| 33 − 23 | goals | 18.4 | 38.556363 | 3.3316667, 31.104167 | 23 / 2 / 5 |
| 33 − 23 | trap_visits | -69.166667 | 258.89448 | -159.2025, 33.135833 | 11 / 0 / 19 |
| 33 − 30 | goals | 68.6 | 50.139529 | 50.464167, 86.068333 | 28 / 0 / 2 |
| 33 − 30 | trap_visits | -140.9 | 442.25405 | -292.28417, 11.8075 | 12 / 0 / 18 |
| 34 − 18 | goals | -3.3333333 | 3.0209993 | -4.4341667, -2.3 | 2 / 1 / 27 |
| 34 − 18 | trap_visits | 21.133333 | 8.7680192 | 17.9, 24.233333 | 29 / 0 / 1 |
| 35 − 19 | goals | -82.866667 | 109.36958 | -121.3, -43.855 | 1 / 6 / 23 |
| 35 − 19 | trap_visits | -0.7 | 12.08918 | -4.8, 3.6 | 15 / 1 / 14 |
| 35 − 34 | goals | -292.2 | 39.552148 | -300.6, -277.36583 | 0 / 0 / 30 |
| 35 − 34 | trap_visits | -478.46667 | 9.3835268 | -481.83333, -475.23333 | 0 / 0 / 30 |
| 36 − 20 | goals | 13.333333 | 66.624699 | -5.3666667, 40.503333 | 6 / 18 / 6 |
| 36 − 20 | trap_visits | 366.9 | 1067.2702 | 27.714167, 784.15833 | 17 / 6 / 7 |
| 36 − 34 | goals | -255.93333 | 98.630251 | -288.03333, -215.93917 | 2 / 0 / 28 |
| 36 − 34 | trap_visits | 3044.5333 | 4567.063 | 1457.2483, 4653.5392 | 13 / 0 / 17 |
| 37 − 23 | goals | 20 | 36.326109 | 7.065, 32.77 | 23 / 1 / 6 |
| 37 − 23 | trap_visits | -117.76667 | 181.04423 | -184.13667, -54.893333 | 9 / 0 / 21 |
| 37 − 34 | goals | 68.866667 | 49.177184 | 51.933333, 86.605833 | 30 / 0 / 0 |
| 37 − 34 | trap_visits | -187.36667 | 489.59332 | -360.13917, -14.128333 | 11 / 0 / 19 |
| 38 − 11 | goals | -123.13333 | 20.459773 | -130.33333, -116.03333 | 0 / 0 / 30 |
| 38 − 11 | trap_visits | 421.76667 | 165.28798 | 365.9575, 482.57417 | 30 / 0 / 0 |
| 38 − 18 | goals | -1.2 | 3.3259689 | -2.4, -0.13333333 | 7 / 6 / 17 |
| 38 − 18 | trap_visits | 14.266667 | 26.225722 | 5.3666667, 23.635 | 18 / 1 / 11 |
| 39 − 11 | goals | -122.43333 | 19.038406 | -129.10083, -115.86583 | 0 / 0 / 30 |
| 39 − 11 | trap_visits | 422.56667 | 159.42195 | 368.26417, 481.46833 | 30 / 0 / 0 |
| 39 − 18 | goals | -0.5 | 3.9370039 | -1.9, 0.86666667 | 12 / 5 / 13 |
| 39 − 18 | trap_visits | 15.066667 | 34.309879 | 3.5, 27.069167 | 15 / 0 / 15 |
| 40 − 11 | goals | -80.6 | 28.933455 | -89.500833, -69.53 | 1 / 0 / 29 |
| 40 − 11 | trap_visits | 319.16667 | 164.96605 | 257.66083, 375.27167 | 29 / 0 / 1 |
| 40 − 18 | goals | 41.333333 | 37.621833 | 29.1975, 54.8675 | 22 / 1 / 7 |
| 40 − 18 | trap_visits | -88.333333 | 162.76773 | -145.83667, -33.964167 | 10 / 0 / 20 |
| 41 − 11 | goals | -25.233333 | 26.167476 | -34.403333, -16.198333 | 0 / 11 / 19 |
| 41 − 11 | trap_visits | 123.16667 | 125.21708 | 79.5, 167.03583 | 19 / 11 / 0 |
| 41 − 18 | goals | 96.7 | 47.119913 | 80.229167, 113.00167 | 30 / 0 / 0 |
| 41 − 18 | trap_visits | -284.33333 | 300.90213 | -394.90583, -183.66333 | 11 / 0 / 19 |
| 42 − 11 | goals | 8.9 | 11.351287 | 4.965, 12.8675 | 15 / 15 / 0 |
| 42 − 11 | trap_visits | 19.2 | 48.432961 | 2.0316667, 36.068333 | 16 / 11 / 3 |
| 42 − 18 | goals | 130.83333 | 10.837621 | 127.09917, 134.50083 | 30 / 0 / 0 |
| 42 − 18 | trap_visits | -388.3 | 208.11621 | -461.27583, -317.06333 | 0 / 0 / 30 |
| 43 − 11 | goals | -13.9 | 34.383587 | -26.800833, -3.0983333 | 5 / 12 / 13 |
| 43 − 11 | trap_visits | 251.3 | 365.37162 | 128.39083, 384.11 | 17 / 11 / 2 |
| 43 − 18 | goals | 108.03333 | 49.385523 | 89.630833, 123.735 | 30 / 0 / 0 |
| 43 − 18 | trap_visits | -156.2 | 513.80463 | -328.20583, 27.7525 | 10 / 0 / 20 |
| 44 − 11 | goals | -4.3 | 13.380763 | -9.3, 0 | 5 / 12 / 13 |
| 44 − 11 | trap_visits | 203.86667 | 283.31519 | 107.8775, 306.61 | 17 / 11 / 2 |
| 44 − 18 | goals | 117.63333 | 29.624644 | 106.9625, 127.43417 | 30 / 0 / 0 |
| 44 − 18 | trap_visits | -203.63333 | 437.65854 | -354.03917, -46.656667 | 10 / 0 / 20 |
| 45 − 11 | goals | 0.63333333 | 5.9043136 | -1.1666667, 2.9666667 | 6 / 12 / 12 |
| 45 − 11 | trap_visits | 192.73333 | 267.04293 | 101.1275, 289.40083 | 17 / 11 / 2 |
| 45 − 18 | goals | 122.56667 | 21.123093 | 114.96667, 129.63417 | 30 / 0 / 0 |
| 45 − 18 | trap_visits | -214.76667 | 422.0052 | -359.315, -64.8675 | 10 / 0 / 20 |
| 46 − 18 | goals | -4.5666667 | 3.8298585 | -5.9666667, -3.2666667 | 3 / 3 / 24 |
| 46 − 18 | trap_visits | 29.433333 | 47.460098 | 13.498333, 46.634167 | 20 / 0 / 10 |
| 46 − 23 | goals | -50.1 | 48.204557 | -67.2, -32.698333 | 7 / 0 / 23 |
| 46 − 23 | trap_visits | 77.9 | 488.85033 | -103.66917, 255.615 | 18 / 0 / 12 |
| 47 − 18 | goals | -4.9333333 | 3.5809201 | -6.2008333, -3.7 | 1 / 2 / 27 |
| 47 − 18 | trap_visits | 35.3 | 57.417497 | 16.365833, 56.166667 | 19 / 2 / 9 |
| 47 − 23 | goals | -50.466667 | 48.038586 | -67.634167, -33.229167 | 7 / 0 / 23 |
| 47 − 23 | trap_visits | 83.766667 | 478.61299 | -91.494167, 256.96167 | 18 / 0 / 12 |
| 48 − 18 | goals | 4.4 | 28.331291 | -4.8, 15.103333 | 15 / 0 / 15 |
| 48 − 18 | trap_visits | 74.166667 | 226.81742 | -5.9033333, 153.70583 | 12 / 0 / 18 |
| 48 − 23 | goals | -41.133333 | 35.65905 | -53.835, -28.333333 | 4 / 1 / 25 |
| 48 − 23 | trap_visits | 122.63333 | 339.0654 | -0.17333333, 244.9425 | 18 / 0 / 12 |
| 49 − 18 | goals | 8.3 | 48.230874 | -8.37, 26.6 | 11 / 0 / 19 |
| 49 − 18 | trap_visits | 59.6 | 421.90018 | -93.238333, 211.48167 | 12 / 0 / 18 |
| 49 − 23 | goals | -37.233333 | 40.230957 | -50.966667, -23.165 | 4 / 0 / 26 |
| 49 − 23 | trap_visits | 108.06667 | 218.40881 | 33.964167, 186.46833 | 18 / 0 / 12 |
| 50 − 18 | goals | 38.233333 | 25.919881 | 29.4325, 47.735 | 30 / 0 / 0 |
| 50 − 18 | trap_visits | 251 | 1035.9901 | -108.89, 620.07667 | 12 / 0 / 18 |
| 50 − 23 | goals | -7.3 | 32.252399 | -18.866667, 3.7375 | 14 / 0 / 16 |
| 50 − 23 | trap_visits | 299.46667 | 569.27411 | 104.46583, 498.94417 | 18 / 0 / 12 |
| 51 − 18 | goals | -9.8333333 | 60.632917 | -32.871667, 10.634167 | 21 / 0 / 9 |
| 51 − 18 | trap_visits | 271.36667 | 809.15479 | -7.6375, 543.94583 | 15 / 0 / 15 |
| 51 − 23 | goals | -55.366667 | 82.695321 | -86.906667, -28.199167 | 8 / 0 / 22 |
| 51 − 23 | trap_visits | 319.83333 | 476.43758 | 156.08583, 486.11833 | 22 / 0 / 8 |
| 52 − 18 | goals | -5.8666667 | 54.266096 | -26.101667, 12.0375 | 9 / 1 / 20 |
| 52 − 18 | trap_visits | 377.76667 | 1004.8276 | 25, 726.34583 | 14 / 0 / 16 |
| 52 − 23 | goals | -51.4 | 78.606659 | -81.771667, -27.03 | 6 / 0 / 24 |
| 52 − 23 | trap_visits | 426.23333 | 619.10941 | 215.18333, 629.07417 | 24 / 0 / 6 |
| 53 − 18 | goals | -143.53333 | 75.399046 | -169.76833, -113.73333 | 2 / 0 / 28 |
| 53 − 18 | trap_visits | 1661.4333 | 2411.8927 | 820.41833, 2531.9517 | 17 / 0 / 13 |
| 53 − 23 | goals | -189.06667 | 53.976964 | -206.86667, -168.7 | 0 / 0 / 30 |
| 53 − 23 | trap_visits | 1709.9 | 1939.5928 | 1018.745, 2400.4133 | 21 / 0 / 9 |

## d2

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 1 | naive_dense / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 2 | fixed_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 3 | blind_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 4 | naive_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 5 | adaptive_dyn_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 6 | sparse / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 7 | naive_dense / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 8 | fixed_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 9 | blind_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 10 | naive_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 11 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 12 | sparse / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 13 | naive_dense / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 14 | fixed_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 15 | blind_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 16 | naive_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 17 | adaptive_dyn_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 18 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 19 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 20 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 21 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 22 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 24 | sparse / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 25 | naive_dense / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 26 | fixed_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 27 | blind_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 28 | naive_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 29 | adaptive_dyn_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 0 | truncations | 30 | 1.6 | 0.67466467 | 1.3666667 | 1.8333333 |
| 0 | shaped_return | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 30 | 4750 | 110.64077 | 4713.3333 | 4786.75 |
| 0 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | trap_visits | 30 | 672.96667 | 7.9977727 | 670.06667 | 675.63333 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 332.66667 | 2.2488822 | 331.83333 | 333.46667 |
| 1 | truncations | 30 | 0.8 | 0.4068381 | 0.66666667 | 0.93333333 |
| 1 | shaped_return | 30 | 391.04394 | 2.2617906 | 390.20493 | 391.84521 |
| 1 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 30 | 4060 | 119.19269 | 4020 | 4100 |
| 1 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | trap_visits | 30 | 602.03333 | 7.184674 | 599.5 | 604.63333 |
| 1 | residual_max | 30 | 0.15257005 | 0.0029592554 | 0.15158722 | 0.15364832 |
| 1 | local_defect_sum | 30 | -74.926292 | 0.45763253 | -75.08927 | -74.762359 |
| 1 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 30 | -70.933333 | 8.2793192 | -73.966667 | -68 |
| 2 | goals | 30 | 398.53333 | 2.0965215 | 397.8 | 399.3 |
| 2 | truncations | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 2 | shaped_return | 30 | 540.84333 | 2.4582422 | 539.9924 | 541.74312 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 30 | 2533.3333 | 95.89266 | 2500 | 2566.6667 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 367.53333 | 7.7403258 | 364.66583 | 370.2 |
| 2 | residual_max | 30 | 1.54117e-16 | 3.8934524e-17 | 1.4140276e-16 | 1.6789923e-16 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 30 | -305.43333 | 10.354687 | -308.83417 | -301.69917 |
| 3 | goals | 30 | 306.03333 | 3.7368928 | 304.66667 | 307.33333 |
| 3 | truncations | 30 | 0.4 | 0.62145547 | 0.2 | 0.63333333 |
| 3 | shaped_return | 30 | 309.42093 | 3.7498243 | 308.05925 | 310.72376 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 30 | 4716.6667 | 126.17266 | 4673.3333 | 4763.3333 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | trap_visits | 30 | 694.06667 | 9.2099397 | 690.9325 | 697.36667 |
| 3 | residual_max | 30 | 9.2179485e-17 | 4.3744124e-17 | 7.7030005e-17 | 1.0793096e-16 |
| 3 | local_defect_sum | 30 | -7.3572115e-17 | 1.5774065e-16 | -1.3168005e-16 | -1.7552108e-17 |
| 3 | beta_final | 30 | 2.2737368e-13 | 5.1350188e-29 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 30 | 267.86667 | 70.186811 | 243.96333 | 295.46833 |
| 3 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 30 | 21.1 | 12.035436 | 16.865833 | 25.433333 |
| 4 | goals | 30 | 362.93333 | 24.855352 | 354.33333 | 371.7 |
| 4 | truncations | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 4 | shaped_return | 30 | 453.90125 | 59.104659 | 433.04312 | 474.9109 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 30 | 3386.6667 | 612.9259 | 3166.6667 | 3593.4167 |
| 4 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | trap_visits | 30 | 500.9 | 89.917721 | 469.09667 | 531.93333 |
| 4 | residual_max | 30 | 6.4056755e-08 | 5.7276314e-08 | 4.3266405e-08 | 8.3737351e-08 |
| 4 | local_defect_sum | 30 | -0.0225625 | 0.020174248 | -0.029494531 | -0.015239583 |
| 4 | beta_final | 30 | 0.1625 | 0.05826145 | 0.14166667 | 0.18333333 |
| 4 | early_decays | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 4 | total_decays | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 4 | excess_trap_vs_sparse | 30 | -172.06667 | 90.049386 | -204.24 | -140.665 |
| 5 | goals | 30 | 362.8 | 24.930801 | 354.13333 | 371.60333 |
| 5 | truncations | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 5 | shaped_return | 30 | 453.77236 | 59.184487 | 432.8748 | 474.83967 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 30 | 3373.3333 | 603.40033 | 3156.6667 | 3583.3333 |
| 5 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | trap_visits | 30 | 501.9 | 90.480461 | 469.69833 | 533.2675 |
| 5 | residual_max | 30 | 1.2326941e-16 | 4.8797835e-17 | 1.0707711e-16 | 1.4058385e-16 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.1625 | 0.05826145 | 0.14166667 | 0.18333333 |
| 5 | early_decays | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 5 | total_decays | 30 | 0.7 | 0.4660916 | 0.53333333 | 0.86666667 |
| 5 | excess_trap_vs_sparse | 30 | -171.06667 | 90.521071 | -203.30083 | -139.66667 |
| 6 | goals | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 6 | truncations | 30 | 1.6 | 0.67466467 | 1.3666667 | 1.8333333 |
| 6 | shaped_return | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 30 | 4750 | 110.64077 | 4713.3333 | 4786.75 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 672.96667 | 7.9977727 | 670.06667 | 675.63333 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 364.63333 | 1.5862194 | 364.06583 | 365.16667 |
| 7 | truncations | 30 | 0.16666667 | 0.37904902 | 0.033333333 | 0.3 |
| 7 | shaped_return | 30 | 484.91575 | 1.6474886 | 484.31438 | 485.47915 |
| 7 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 30 | 3270 | 120.77337 | 3230 | 3313.3333 |
| 7 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | trap_visits | 30 | 528.76667 | 6.1961241 | 526.66583 | 530.96667 |
| 7 | residual_max | 30 | 0.30061231 | 0.0065518181 | 0.29841092 | 0.30295077 |
| 7 | local_defect_sum | 30 | -155.45017 | 0.66347827 | -155.68134 | -155.21601 |
| 7 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 30 | -144.2 | 9.6504422 | -147.63417 | -140.96667 |
| 8 | goals | 30 | 395.63333 | 10.313979 | 391.96667 | 399.23417 |
| 8 | truncations | 30 | 3.7 | 1.2905492 | 3.2333333 | 4.1333333 |
| 8 | shaped_return | 30 | 680.97308 | 12.71815 | 676.45722 | 685.43643 |
| 8 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 30 | 1513.3333 | 177.59569 | 1450 | 1576.6667 |
| 8 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | trap_visits | 30 | 785.86667 | 100.94612 | 749.96333 | 821.13417 |
| 8 | residual_max | 30 | 4.3777571e-16 | 1.2736673e-16 | 3.9248301e-16 | 4.8189543e-16 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 30 | 112.9 | 102.86729 | 76.528333 | 148.735 |
| 9 | goals | 30 | 308.03333 | 4.5598195 | 306.5325 | 309.73417 |
| 9 | truncations | 30 | 0.86666667 | 0.3457459 | 0.73333333 | 0.96666667 |
| 9 | shaped_return | 30 | 315.02578 | 4.6529669 | 313.48042 | 316.77689 |
| 9 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 30 | 4683.3333 | 126.17266 | 4640 | 4726.6667 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | trap_visits | 30 | 757.03333 | 23.575972 | 747.96583 | 764.6 |
| 9 | residual_max | 30 | 1.6346507e-16 | 8.1152963e-17 | 1.3546562e-16 | 1.9516304e-16 |
| 9 | local_defect_sum | 30 | -3.8057888e-16 | 3.0524268e-16 | -4.8232448e-16 | -2.6777193e-16 |
| 9 | beta_final | 30 | 4.5474735e-13 | 1.0270038e-28 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 30 | 331.83333 | 107.14833 | 291.16333 | 366.60083 |
| 9 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 30 | 84.066667 | 22.529572 | 75.6325 | 91.134167 |
| 10 | goals | 30 | 393.26667 | 2.2117762 | 392.5 | 394.06667 |
| 10 | truncations | 30 | 1 | 0 | 1 | 1 |
| 10 | shaped_return | 30 | 537.25117 | 2.6979974 | 536.32496 | 538.24225 |
| 10 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 30 | 2720 | 132.35272 | 2673.3333 | 2763.3333 |
| 10 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | trap_visits | 30 | 505.16667 | 7.5570626 | 502.56667 | 507.66667 |
| 10 | residual_max | 30 | 4.8773038e-07 | 3.6217508e-08 | 4.7312095e-07 | 4.9896841e-07 |
| 10 | local_defect_sum | 30 | -0.17179167 | 0.012756774 | -0.17575 | -0.16664583 |
| 10 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 10 | early_decays | 30 | 0.86666667 | 0.3457459 | 0.73333333 | 0.96666667 |
| 10 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 10 | excess_trap_vs_sparse | 30 | -167.8 | 10.999687 | -171.70083 | -164.03333 |
| 11 | goals | 30 | 392.63333 | 2.3705569 | 391.83333 | 393.53333 |
| 11 | truncations | 30 | 1 | 0 | 1 | 1 |
| 11 | shaped_return | 30 | 536.7394 | 2.8875704 | 535.76989 | 537.83118 |
| 11 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 30 | 2706.6667 | 101.48325 | 2673.3333 | 2743.3333 |
| 11 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | trap_visits | 30 | 518.1 | 10.353577 | 514.36667 | 521.40083 |
| 11 | residual_max | 30 | 2.6232059e-16 | 1.2423157e-16 | 2.1985526e-16 | 3.1009217e-16 |
| 11 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 11 | early_decays | 30 | 0.86666667 | 0.3457459 | 0.73333333 | 0.96666667 |
| 11 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 11 | excess_trap_vs_sparse | 30 | -154.86667 | 10.852406 | -158.8675 | -151.29917 |
| 12 | goals | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 12 | truncations | 30 | 1.6 | 0.67466467 | 1.3666667 | 1.8333333 |
| 12 | shaped_return | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 12 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 30 | 4750 | 110.64077 | 4713.3333 | 4786.75 |
| 12 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | trap_visits | 30 | 672.96667 | 7.9977727 | 670.06667 | 675.63333 |
| 12 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 13 | goals | 30 | 215.23333 | 119.61481 | 171.4975 | 256.34833 |
| 13 | truncations | 30 | 17.6 | 12.383526 | 13.3 | 22.1 |
| 13 | shaped_return | 30 | 439.37596 | 93.168753 | 404.82576 | 471.60438 |
| 13 | greedy_success | 30 | 0.93333333 | 0.25370813 | 0.78676542 | 0.98152298 |
| 13 | greedy_path_success_only | 28 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 30 | 5926.6667 | 2372.6797 | 5093.3333 | 6803.5 |
| 13 | threshold_attainment | 30 | 0.93333333 | 0.25370813 | 0.78676542 | 0.98152298 |
| 13 | trap_visits | 30 | 455.63333 | 11.496576 | 451.3 | 459.46667 |
| 13 | residual_max | 30 | 0.44251998 | 0.010655046 | 0.43894477 | 0.44661324 |
| 13 | local_defect_sum | 30 | -64.1635 | 119.47569 | -105.87838 | -20.108525 |
| 13 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 30 | -217.33333 | 14.660134 | -222.5675 | -212.66583 |
| 14 | goals | 30 | 1.1333333 | 4.5843311 | 0.1 | 2.9333333 |
| 14 | truncations | 30 | 39.466667 | 1.8519949 | 38.733333 | 39.933333 |
| 14 | shaped_return | 30 | 277.9619 | 12.670398 | 273.97459 | 282.53728 |
| 14 | greedy_success | 30 | 0.033333333 | 0.18257419 | 0.0059085904 | 0.16670391 |
| 14 | greedy_path_success_only | 1 | 20 | — | 20 | 20 |
| 14 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 14 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 14 | trap_visits | 30 | 8235.8333 | 2743.2077 | 7239.0667 | 9103.6725 |
| 14 | residual_max | 30 | 1.7163068e-15 | 3.5066371e-16 | 1.598499e-15 | 1.8517775e-15 |
| 14 | local_defect_sum | 30 | 1.8866506e-13 | 3.0048574e-13 | 9.4196069e-14 | 2.973305e-13 |
| 14 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 30 | 7562.8667 | 2744.2731 | 6567.0983 | 8429.4225 |
| 15 | goals | 30 | 302.16667 | 7.1249118 | 299.73333 | 304.86667 |
| 15 | truncations | 30 | 1.3666667 | 0.55605342 | 1.1666667 | 1.5666667 |
| 15 | shaped_return | 30 | 312.83441 | 7.154873 | 310.39343 | 315.54566 |
| 15 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 30 | 4806.6667 | 222.73122 | 4726.6667 | 4883.3333 |
| 15 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | trap_visits | 30 | 835.7 | 53.749194 | 816.32833 | 854.76917 |
| 15 | residual_max | 30 | 6.4229486e-16 | 2.9208616e-16 | 5.3548605e-16 | 7.4993739e-16 |
| 15 | local_defect_sum | 30 | -6.6172354e-16 | 5.4433691e-16 | -8.3928118e-16 | -4.8341241e-16 |
| 15 | beta_final | 30 | 6.8212103e-13 | 2.0540075e-28 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 30 | 457.2 | 143.2657 | 402.79417 | 505.73333 |
| 15 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 30 | 162.73333 | 53.25536 | 143.59917 | 181.5025 |
| 16 | goals | 30 | 360.33333 | 13.717176 | 356.36667 | 365.8 |
| 16 | truncations | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 16 | shaped_return | 30 | 477.75433 | 41.585894 | 466.37478 | 494.21715 |
| 16 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 30 | 3370 | 600.66056 | 3133.3333 | 3546.6667 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | trap_visits | 30 | 717.53333 | 110.96527 | 676.33 | 756.60167 |
| 16 | residual_max | 30 | 7.3496698e-07 | 4.1433288e-08 | 7.2148135e-07 | 7.5018046e-07 |
| 16 | local_defect_sum | 30 | -0.3764375 | 0.049556635 | -0.3921793 | -0.35891445 |
| 16 | beta_final | 30 | 0.2 | 0.047570275 | 0.1875 | 0.21875 |
| 16 | early_decays | 30 | 1.7333333 | 0.63968383 | 1.4666667 | 1.9333333 |
| 16 | total_decays | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 16 | excess_trap_vs_sparse | 30 | 44.566667 | 111.17606 | 2.8291667 | 82.57 |
| 17 | goals | 30 | 355.6 | 2.8719812 | 354.66667 | 356.6675 |
| 17 | truncations | 30 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 30 | 466.00028 | 3.4381986 | 464.8736 | 467.34406 |
| 17 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 30 | 3573.3333 | 104.82607 | 3536.6667 | 3610 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | trap_visits | 30 | 751.76667 | 116.1805 | 708.6625 | 789.13667 |
| 17 | residual_max | 30 | 6.9887396e-16 | 3.1860393e-16 | 5.8617321e-16 | 8.1149857e-16 |
| 17 | local_defect_sum | 30 | 8.2308697e-14 | 1.1892628e-14 | 7.8439888e-14 | 8.6753478e-14 |
| 17 | beta_final | 30 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 30 | 1.7666667 | 0.62606232 | 1.5333333 | 1.9666667 |
| 17 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 30 | 78.8 | 116.75362 | 35.166667 | 116.6 |
| 18 | goals | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 18 | truncations | 30 | 1.6 | 0.67466467 | 1.3666667 | 1.8333333 |
| 18 | shaped_return | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 18 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 30 | 4750 | 110.64077 | 4713.3333 | 4786.75 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | trap_visits | 30 | 672.96667 | 7.9977727 | 670.06667 | 675.63333 |
| 18 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 19 | goals | 30 | 123.13333 | 105.51964 | 85.63 | 160.87333 |
| 19 | truncations | 30 | 25.433333 | 11.521145 | 21.298333 | 29.6 |
| 19 | shaped_return | 30 | 427.64658 | 88.889212 | 395.38949 | 459.35569 |
| 19 | greedy_success | 30 | 0.73333333 | 0.44977645 | 0.55552038 | 0.85817337 |
| 19 | greedy_path_success_only | 22 | 20 | 0 | 20 | 20 |
| 19 | threshold_restricted | 30 | 7653.3333 | 2137.1482 | 6886.5833 | 8396.9167 |
| 19 | threshold_attainment | 30 | 0.7 | 0.4660916 | 0.52124213 | 0.83335252 |
| 19 | trap_visits | 30 | 431.33333 | 13.699568 | 426.39917 | 436.06667 |
| 19 | residual_max | 30 | 0.58404339 | 0.013460793 | 0.57936213 | 0.58901771 |
| 19 | local_defect_sum | 30 | -2.8051667 | 121.89784 | -46.139946 | 41.103517 |
| 19 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 30 | -241.63333 | 15.949237 | -247.4 | -236.3 |
| 20 | goals | 30 | 0.23333333 | 0.97143099 | 0 | 0.63333333 |
| 20 | truncations | 30 | 39.8 | 0.8051558 | 39.466667 | 40 |
| 20 | shaped_return | 30 | 374.28658 | 20.451179 | 367.56102 | 382.04504 |
| 20 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | trap_visits | 30 | 7401.1333 | 3860.592 | 5925.1692 | 8684.1275 |
| 20 | residual_max | 30 | 1.3507949e-15 | 3.5141895e-16 | 1.2296089e-15 | 1.4774093e-15 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 30 | 6728.1667 | 3861.1259 | 5251.3958 | 8011.0233 |
| 21 | goals | 30 | 292.16667 | 6.341344 | 289.96667 | 294.66667 |
| 21 | truncations | 30 | 1.9333333 | 0.44977645 | 1.7666667 | 2.1 |
| 21 | shaped_return | 30 | 306.44477 | 6.3240247 | 304.30087 | 308.91229 |
| 21 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 30 | 5020 | 176.94729 | 4953.3333 | 5076.6667 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | trap_visits | 30 | 924.86667 | 141.01546 | 875.7975 | 972.80583 |
| 21 | residual_max | 30 | 3.5997662e-16 | 1.742888e-16 | 3.0129051e-16 | 4.2517207e-16 |
| 21 | local_defect_sum | 30 | -1.94449e-16 | 6.4925091e-16 | -4.2245495e-16 | 2.5953117e-17 |
| 21 | beta_final | 30 | 9.094947e-13 | 2.0540075e-28 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 30 | 617 | 140.45002 | 563.03333 | 663.26667 |
| 21 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 30 | 251.9 | 140.9711 | 203.1325 | 300.1 |
| 22 | goals | 30 | 322.06667 | 10.995088 | 318.53333 | 326.2675 |
| 22 | truncations | 30 | 3 | 0.26261287 | 2.9 | 3.1 |
| 22 | shaped_return | 30 | 402.80445 | 25.019462 | 395.3173 | 412.74436 |
| 22 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 30 | 4326.6667 | 259.88503 | 4233.3333 | 4416.6667 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | trap_visits | 30 | 935.36667 | 204.89753 | 860.75 | 1005.5408 |
| 22 | residual_max | 30 | 9.9568921e-07 | 6.7853095e-08 | 9.7321316e-07 | 1.0204129e-06 |
| 22 | local_defect_sum | 30 | -0.6068125 | 0.048822642 | -0.62482786 | -0.59097917 |
| 22 | beta_final | 30 | 0.12708333 | 0.025865062 | 0.11875 | 0.1375 |
| 22 | early_decays | 30 | 2.8333333 | 0.69893186 | 2.5666667 | 3.0333333 |
| 22 | total_decays | 30 | 3 | 0.26261287 | 2.9 | 3.1 |
| 22 | excess_trap_vs_sparse | 30 | 262.4 | 204.56372 | 188.0325 | 332.30417 |
| 23 | goals | 30 | 318.9 | 5.6345608 | 316.63333 | 320.53333 |
| 23 | truncations | 30 | 3.0333333 | 0.18257419 | 3 | 3.1 |
| 23 | shaped_return | 30 | 397.81325 | 10.892089 | 393.35235 | 400.48699 |
| 23 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 30 | 4433.3333 | 180.67562 | 4370 | 4496.6667 |
| 23 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | trap_visits | 30 | 961.66667 | 218.53404 | 882.9125 | 1035.775 |
| 23 | residual_max | 30 | 6.6350343e-16 | 3.6020374e-16 | 5.390828e-16 | 7.9363623e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 0.12291667 | 0.011410887 | 0.11875 | 0.125 |
| 23 | early_decays | 30 | 2.8666667 | 0.62881022 | 2.6333333 | 3.0666667 |
| 23 | total_decays | 30 | 3.0333333 | 0.18257419 | 3 | 3.1 |
| 23 | excess_trap_vs_sparse | 30 | 288.7 | 218.07309 | 209.34917 | 362.3025 |
| 24 | goals | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 24 | truncations | 30 | 1.6 | 0.67466467 | 1.3666667 | 1.8333333 |
| 24 | shaped_return | 30 | 304.46667 | 2.9680289 | 303.43333 | 305.46667 |
| 24 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 30 | 4750 | 110.64077 | 4713.3333 | 4786.75 |
| 24 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | trap_visits | 30 | 672.96667 | 7.9977727 | 670.06667 | 675.63333 |
| 24 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 25 | goals | 30 | 0 | 0 | 0 | 0 |
| 25 | truncations | 30 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 30 | 297.60567 | 1.5116226 | 297.04342 | 298.11285 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 9954.6 | 62.246784 | 9929.4983 | 9972.0675 |
| 25 | residual_max | 30 | 1.1346646 | 0.037578363 | 1.1209949 | 1.148099 |
| 25 | local_defect_sum | 30 | -412.632 | 2.9106788 | -413.71534 | -411.64932 |
| 25 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 30 | 9281.6333 | 63.398294 | 9256.63 | 9299.8333 |
| 26 | goals | 30 | 0.066666667 | 0.36514837 | 0 | 0.2 |
| 26 | truncations | 30 | 39.933333 | 0.36514837 | 39.8 | 40 |
| 26 | shaped_return | 30 | 752.68317 | 39.757467 | 739.89503 | 767.27918 |
| 26 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | trap_visits | 30 | 6855.8667 | 3950.8625 | 5423.7025 | 8150.14 |
| 26 | residual_max | 30 | 2.6587187e-15 | 6.5475161e-16 | 2.4222626e-15 | 2.9053888e-15 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 30 | 6182.9 | 3952.0353 | 4751.7658 | 7477.4292 |
| 27 | goals | 30 | 260.16667 | 6.3738871 | 258.065 | 262.6 |
| 27 | truncations | 30 | 4.6 | 0.8136762 | 4.3333333 | 4.8666667 |
| 27 | shaped_return | 30 | 289.08024 | 5.7229829 | 287.2089 | 291.28978 |
| 27 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 30 | 5733.3333 | 139.78637 | 5680 | 5780.0833 |
| 27 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | trap_visits | 30 | 1245.7333 | 339.8321 | 1127.0267 | 1363.5692 |
| 27 | residual_max | 30 | 5.6140986e-16 | 3.6362722e-16 | 4.4111791e-16 | 6.8856629e-16 |
| 27 | local_defect_sum | 30 | -2.5127829e-16 | 1.2679807e-15 | -7.1497157e-16 | 1.9989256e-16 |
| 27 | beta_final | 30 | 1.8189894e-12 | 4.108015e-28 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 30 | 1214.3 | 191.49667 | 1136.1875 | 1271.9342 |
| 27 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 30 | 572.76667 | 339.50539 | 454.47417 | 690.275 |
| 28 | goals | 30 | 265.63333 | 14.167674 | 260.6 | 270.83333 |
| 28 | truncations | 30 | 5.4333333 | 0.77385436 | 5.1666667 | 5.7333333 |
| 28 | shaped_return | 30 | 326.92818 | 26.472344 | 317.87774 | 336.6603 |
| 28 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 30 | 5633.3333 | 333.56314 | 5513.3333 | 5746.6667 |
| 28 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | trap_visits | 30 | 1370.4 | 411.6761 | 1225.2975 | 1510.0142 |
| 28 | residual_max | 30 | 1.982388e-06 | 1.6287053e-07 | 1.9283331e-06 | 2.045321e-06 |
| 28 | local_defect_sum | 30 | -1.3767331 | 0.10201241 | -1.4146341 | -1.3419727 |
| 28 | beta_final | 30 | 0.052604167 | 0.02642852 | 0.043229167 | 0.0625 |
| 28 | early_decays | 30 | 4.8 | 1.2972119 | 4.3333333 | 5.2333333 |
| 28 | total_decays | 30 | 5.4333333 | 0.77385436 | 5.1666667 | 5.7333333 |
| 28 | excess_trap_vs_sparse | 30 | 697.43333 | 411.80659 | 552.44417 | 836.64333 |
| 29 | goals | 30 | 259.73333 | 11.578617 | 255.76667 | 263.83333 |
| 29 | truncations | 30 | 5.7333333 | 0.69149181 | 5.5 | 5.9666667 |
| 29 | shaped_return | 30 | 316.85621 | 18.335376 | 310.54896 | 323.22564 |
| 29 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 30 | 5773.3333 | 280.31181 | 5680 | 5870 |
| 29 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | trap_visits | 30 | 1409.5667 | 410.65723 | 1267.1825 | 1548.0742 |
| 29 | residual_max | 30 | 1.3342213e-15 | 7.2469892e-16 | 1.0789824e-15 | 1.5928764e-15 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.041666667 | 0.018042196 | 0.035416667 | 0.047916667 |
| 29 | early_decays | 30 | 5.4333333 | 0.56832078 | 5.2333333 | 5.6333333 |
| 29 | total_decays | 30 | 5.7333333 | 0.69149181 | 5.5 | 5.9666667 |
| 29 | excess_trap_vs_sparse | 30 | 736.6 | 410.55728 | 593.91 | 874.9725 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 1 − 18 | goals | 28.2 | 2.9172495 | 27.133333, 29.233333 | 30 / 0 / 0 |
| 1 − 18 | trap_visits | -70.933333 | 8.2793192 | -73.966667, -68 | 0 / 0 / 30 |
| 2 − 18 | goals | 94.066667 | 2.6383555 | 93.166667, 95.033333 | 30 / 0 / 0 |
| 2 − 18 | trap_visits | -305.43333 | 10.354687 | -308.83417, -301.69917 | 0 / 0 / 30 |
| 3 − 18 | goals | 1.5666667 | 4.1909865 | 0.033333333, 3.0333333 | 20 / 2 / 8 |
| 3 − 18 | trap_visits | 21.1 | 12.035436 | 16.865833, 25.433333 | 28 / 0 / 2 |
| 4 − 18 | goals | 58.466667 | 23.969425 | 50.199167, 66.900833 | 30 / 0 / 0 |
| 4 − 18 | trap_visits | -172.06667 | 90.049386 | -204.24, -140.665 | 0 / 0 / 30 |
| 5 − 18 | goals | 58.333333 | 24.060747 | 49.999167, 66.866667 | 30 / 0 / 0 |
| 5 − 18 | trap_visits | -171.06667 | 90.521071 | -203.30083, -139.66667 | 0 / 0 / 30 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 18 | goals | 60.166667 | 2.7302057 | 59.2, 61.166667 | 30 / 0 / 0 |
| 7 − 18 | trap_visits | -144.2 | 9.6504422 | -147.63417, -140.96667 | 0 / 0 / 30 |
| 8 − 18 | goals | 91.166667 | 10.88841 | 87.366667, 95.000833 | 30 / 0 / 0 |
| 8 − 18 | trap_visits | 112.9 | 102.86729 | 76.528333, 148.735 | 26 / 0 / 4 |
| 9 − 18 | goals | 3.5666667 | 4.8258166 | 1.9666667, 5.2008333 | 22 / 2 / 6 |
| 9 − 18 | trap_visits | 84.066667 | 22.529572 | 75.6325, 91.134167 | 30 / 0 / 0 |
| 10 − 18 | goals | 88.8 | 3.1883408 | 87.7, 89.9 | 30 / 0 / 0 |
| 10 − 18 | trap_visits | -167.8 | 10.999687 | -171.70083, -164.03333 | 0 / 0 / 30 |
| 11 − 18 | goals | 88.166667 | 3.3018629 | 87, 89.366667 | 30 / 0 / 0 |
| 11 − 18 | trap_visits | -154.86667 | 10.852406 | -158.8675, -151.29917 | 0 / 0 / 30 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 13 − 18 | goals | -89.233333 | 119.2276 | -132.97083, -48.026667 | 9 / 0 / 21 |
| 13 − 18 | trap_visits | -217.33333 | 14.660134 | -222.5675, -212.66583 | 0 / 0 / 30 |
| 14 − 18 | goals | -303.33333 | 5.8032888 | -305.03333, -301.1 | 0 / 0 / 30 |
| 14 − 18 | trap_visits | 7562.8667 | 2744.2731 | 6567.0983, 8429.4225 | 30 / 0 / 0 |
| 15 − 18 | goals | -2.3 | 7.287921 | -4.8008333, 0.3 | 8 / 2 / 20 |
| 15 − 18 | trap_visits | 162.73333 | 53.25536 | 143.59917, 181.5025 | 30 / 0 / 0 |
| 16 − 18 | goals | 55.866667 | 14.082842 | 51.8, 61.4 | 30 / 0 / 0 |
| 16 − 18 | trap_visits | 44.566667 | 111.17606 | 2.8291667, 82.57 | 22 / 0 / 8 |
| 17 − 18 | goals | 51.133333 | 3.2348675 | 50.0325, 52.333333 | 30 / 0 / 0 |
| 17 − 18 | trap_visits | 78.8 | 116.75362 | 35.166667, 116.6 | 24 / 0 / 6 |
| 19 − 18 | goals | -181.33333 | 105.50089 | -218.505, -143.36583 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | -241.63333 | 15.949237 | -247.4, -236.3 | 0 / 0 / 30 |
| 20 − 18 | goals | -304.23333 | 3.4107673 | -305.36667, -303.03333 | 0 / 0 / 30 |
| 20 − 18 | trap_visits | 6728.1667 | 3861.1259 | 5251.3958, 8011.0233 | 26 / 0 / 4 |
| 21 − 18 | goals | -12.3 | 6.7729177 | -14.6, -9.8325 | 3 / 0 / 27 |
| 21 − 18 | trap_visits | 251.9 | 140.9711 | 203.1325, 300.1 | 30 / 0 / 0 |
| 22 − 18 | goals | 17.6 | 11.70794 | 14.065833, 22.0675 | 29 / 0 / 1 |
| 22 − 18 | trap_visits | 262.4 | 204.56372 | 188.0325, 332.30417 | 24 / 0 / 6 |
| 23 − 18 | goals | 14.433333 | 5.7755927 | 12.266667, 16.166667 | 29 / 0 / 1 |
| 23 − 18 | trap_visits | 288.7 | 218.07309 | 209.34917, 362.3025 | 24 / 0 / 6 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 25 − 18 | goals | -304.46667 | 2.9680289 | -305.46667, -303.43333 | 0 / 0 / 30 |
| 25 − 18 | trap_visits | 9281.6333 | 63.398294 | 9256.63, 9299.8333 | 30 / 0 / 0 |
| 26 − 18 | goals | -304.4 | 2.9313996 | -305.3675, -303.39917 | 0 / 0 / 30 |
| 26 − 18 | trap_visits | 6182.9 | 3952.0353 | 4751.7658, 7477.4292 | 25 / 0 / 5 |
| 27 − 18 | goals | -44.3 | 6.6599679 | -46.6, -41.9325 | 0 / 0 / 30 |
| 27 − 18 | trap_visits | 572.76667 | 339.50539 | 454.47417, 690.275 | 29 / 1 / 0 |
| 28 − 18 | goals | -38.833333 | 14.436743 | -43.8, -33.566667 | 0 / 0 / 30 |
| 28 − 18 | trap_visits | 697.43333 | 411.80659 | 552.44417, 836.64333 | 27 / 0 / 3 |
| 29 − 18 | goals | -44.733333 | 11.132225 | -48.633333, -40.733333 | 0 / 0 / 30 |
| 29 − 18 | trap_visits | 736.6 | 410.55728 | 593.91, 874.9725 | 29 / 0 / 1 |

## d4

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 1 | naive_dense / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 2 | fixed_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 3 | blind_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 4 | naive_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 5 | adaptive_dyn_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 6 | sparse / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 7 | naive_dense / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 8 | fixed_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 9 | blind_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 10 | naive_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 11 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 12 | sparse / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 13 | naive_dense / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 14 | fixed_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 15 | blind_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 16 | naive_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 17 | adaptive_dyn_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 18 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 19 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 20 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 21 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 22 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 24 | sparse / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 25 | naive_dense / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 26 | fixed_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 27 | blind_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 28 | naive_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 29 | adaptive_dyn_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 0 | truncations | 30 | 1.7 | 0.74971259 | 1.4333333 | 1.9666667 |
| 0 | shaped_return | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 30 | 4753.3333 | 133.21834 | 4706.6667 | 4800 |
| 0 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | trap_visits | 30 | 674.4 | 7.6230142 | 671.66667 | 676.93333 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 323.66667 | 2.4400867 | 322.8 | 324.53333 |
| 1 | truncations | 30 | 1.0333333 | 0.49013252 | 0.86666667 | 1.2 |
| 1 | shaped_return | 30 | 387.39869 | 2.4724519 | 386.51323 | 388.2608 |
| 1 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 30 | 4286.6667 | 104.16609 | 4250 | 4323.3333 |
| 1 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | trap_visits | 30 | 689.23333 | 9.3686319 | 685.96667 | 692.50083 |
| 1 | residual_max | 30 | 0.075649158 | 0.0012628381 | 0.075226649 | 0.076088032 |
| 1 | local_defect_sum | 30 | -46.160542 | 0.32163739 | -46.274036 | -46.050415 |
| 1 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 30 | 14.833333 | 12.784914 | 10.465833 | 19.5 |
| 2 | goals | 30 | 384.1 | 1.5833182 | 383.56667 | 384.66667 |
| 2 | truncations | 30 | 1 | 0 | 1 | 1 |
| 2 | shaped_return | 30 | 500.31498 | 1.7882 | 499.70228 | 500.94929 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 30 | 2930 | 83.666003 | 2900 | 2956.6667 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 488.03333 | 4.9374245 | 486.2 | 489.73417 |
| 2 | residual_max | 30 | 1.9103028e-16 | 3.8786855e-17 | 1.7754092e-16 | 2.0481195e-16 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 30 | -186.36667 | 6.5468251 | -188.63333 | -184.13333 |
| 3 | goals | 30 | 304.56667 | 2.7251489 | 303.63333 | 305.53333 |
| 3 | truncations | 30 | 1 | 0.26261287 | 0.9 | 1.1 |
| 3 | shaped_return | 30 | 307.42001 | 2.7410009 | 306.48245 | 308.39012 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 30 | 4706.6667 | 138.79614 | 4656.6667 | 4756.6667 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | trap_visits | 30 | 692.96667 | 10.377307 | 689.23333 | 696.3675 |
| 3 | residual_max | 30 | 1.2140472e-16 | 6.541415e-17 | 9.9198792e-17 | 1.4443589e-16 |
| 3 | local_defect_sum | 30 | 1.5302953e-17 | 1.2792228e-16 | -2.8647371e-17 | 5.9119338e-17 |
| 3 | beta_final | 30 | 2.2737368e-13 | 5.1350188e-29 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 30 | 398.3 | 64.355237 | 372.365 | 417.16667 |
| 3 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 30 | 18.566667 | 11.984712 | 14.065833 | 22.6 |
| 4 | goals | 30 | 341.86667 | 2.0965215 | 341.1325 | 342.6 |
| 4 | truncations | 30 | 1 | 0 | 1 | 1 |
| 4 | shaped_return | 30 | 398.72903 | 2.247678 | 397.94813 | 399.52315 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 30 | 3883.3333 | 126.17266 | 3836.6667 | 3923.3333 |
| 4 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | trap_visits | 30 | 604.46667 | 7.8947094 | 601.6 | 607.3 |
| 4 | residual_max | 30 | 2.0172259e-07 | 2.8166668e-08 | 1.9104646e-07 | 2.1127491e-07 |
| 4 | local_defect_sum | 30 | -0.071052083 | 0.0099210526 | -0.074416667 | -0.067291667 |
| 4 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 4 | early_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 4 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 4 | excess_trap_vs_sparse | 30 | -69.933333 | 11.676482 | -74.134167 | -65.966667 |
| 5 | goals | 30 | 341.66667 | 1.9710549 | 341 | 342.4 |
| 5 | truncations | 30 | 1 | 0 | 1 | 1 |
| 5 | shaped_return | 30 | 398.58354 | 2.128497 | 397.86878 | 399.39058 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 30 | 3893.3333 | 86.834497 | 3863.3333 | 3926.6667 |
| 5 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | trap_visits | 30 | 605.46667 | 8.3613781 | 602.49917 | 608.4 |
| 5 | residual_max | 30 | 1.5197599e-16 | 5.3898313e-17 | 1.323216e-16 | 1.7128756e-16 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 5 | early_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 5 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 5 | excess_trap_vs_sparse | 30 | -68.933333 | 11.070101 | -73.2 | -65.165 |
| 6 | goals | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 6 | truncations | 30 | 1.7 | 0.74971259 | 1.4333333 | 1.9666667 |
| 6 | shaped_return | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 30 | 4753.3333 | 133.21834 | 4706.6667 | 4800 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 674.4 | 7.6230142 | 671.66667 | 676.93333 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 345.7 | 2.0367317 | 344.93333 | 346.43333 |
| 7 | truncations | 30 | 0.43333333 | 0.56832078 | 0.23333333 | 0.66666667 |
| 7 | shaped_return | 30 | 475.25746 | 2.1070405 | 474.45726 | 476.02392 |
| 7 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 30 | 3683.3333 | 131.52509 | 3639.9167 | 3726.75 |
| 7 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | trap_visits | 30 | 748.33333 | 8.3017793 | 745.3 | 751.3 |
| 7 | residual_max | 30 | 0.15140525 | 0.0028806916 | 0.1504703 | 0.1524868 |
| 7 | local_defect_sum | 30 | -94.68425 | 0.53525661 | -94.874858 | -94.499246 |
| 7 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 30 | 73.933333 | 10.903759 | 69.965833 | 77.633333 |
| 8 | goals | 30 | 375.5 | 6.9070179 | 373.1 | 377.93417 |
| 8 | truncations | 30 | 5 | 1.2317635 | 4.5333333 | 5.4333333 |
| 8 | shaped_return | 30 | 605.99425 | 8.2815509 | 603.15881 | 608.89393 |
| 8 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 30 | 2080 | 132.35272 | 2033.3333 | 2126.6667 |
| 8 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | trap_visits | 30 | 808.96667 | 46.174693 | 792.7325 | 824.63417 |
| 8 | residual_max | 30 | 4.780968e-16 | 1.4082905e-16 | 4.3095529e-16 | 5.3176141e-16 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 30 | 134.56667 | 47.016273 | 118.16333 | 150.6675 |
| 9 | goals | 30 | 306.4 | 2.9896373 | 305.36667 | 307.5 |
| 9 | truncations | 30 | 0.9 | 0.30512858 | 0.76666667 | 1 |
| 9 | shaped_return | 30 | 312.00698 | 3.0151527 | 310.95145 | 313.1242 |
| 9 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 30 | 4710 | 129.58821 | 4663.3333 | 4753.3333 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | trap_visits | 30 | 729.83333 | 11.62958 | 725.4 | 733.40083 |
| 9 | residual_max | 30 | 2.2734961e-16 | 1.4229957e-16 | 1.7806422e-16 | 2.7931183e-16 |
| 9 | local_defect_sum | 30 | 3.7771777e-17 | 2.6058663e-16 | -4.8130659e-17 | 1.288381e-16 |
| 9 | beta_final | 30 | 4.5474735e-13 | 1.0270038e-28 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 30 | 396.23333 | 89.588594 | 362.695 | 423.80083 |
| 9 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 30 | 55.433333 | 13.050785 | 50.466667 | 59.7 |
| 10 | goals | 30 | 361.06667 | 22.558634 | 353.49917 | 368.7 |
| 10 | truncations | 30 | 1.4333333 | 0.50400693 | 1.2666667 | 1.6 |
| 10 | shaped_return | 30 | 453.38 | 52.032892 | 436.00621 | 470.72301 |
| 10 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 30 | 3436.6667 | 540.42342 | 3249.9167 | 3620 |
| 10 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | trap_visits | 30 | 622.7 | 59.010899 | 602.66417 | 642.835 |
| 10 | residual_max | 30 | 3.7422631e-07 | 2.9828078e-08 | 3.6298828e-07 | 3.8434053e-07 |
| 10 | local_defect_sum | 30 | -0.14744792 | 0.026373387 | -0.15754167 | -0.13873464 |
| 10 | beta_final | 30 | 0.19583333 | 0.063000867 | 0.175 | 0.21666667 |
| 10 | early_decays | 30 | 1.3333333 | 0.66089455 | 1.1 | 1.5666667 |
| 10 | total_decays | 30 | 1.4333333 | 0.50400693 | 1.2666667 | 1.6 |
| 10 | excess_trap_vs_sparse | 30 | -51.7 | 62.798062 | -73.6675 | -30.499167 |
| 11 | goals | 30 | 354.83333 | 22.323767 | 347.09917 | 362.50083 |
| 11 | truncations | 30 | 1.5666667 | 0.50400693 | 1.4 | 1.7333333 |
| 11 | shaped_return | 30 | 439.47568 | 51.765439 | 421.88365 | 456.90685 |
| 11 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 30 | 3553.3333 | 548.81272 | 3356.6667 | 3753.3333 |
| 11 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | trap_visits | 30 | 643.5 | 59.628014 | 622.7325 | 664.66667 |
| 11 | residual_max | 30 | 2.6592326e-16 | 1.6651685e-16 | 2.1502856e-16 | 3.2857491e-16 |
| 11 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 30 | 0.17916667 | 0.063000867 | 0.15833333 | 0.2 |
| 11 | early_decays | 30 | 1.4666667 | 0.68144539 | 1.2333333 | 1.7 |
| 11 | total_decays | 30 | 1.5666667 | 0.50400693 | 1.4 | 1.7333333 |
| 11 | excess_trap_vs_sparse | 30 | -30.9 | 59.514327 | -51.8025 | -10.1 |
| 12 | goals | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 12 | truncations | 30 | 1.7 | 0.74971259 | 1.4333333 | 1.9666667 |
| 12 | shaped_return | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 12 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 30 | 4753.3333 | 133.21834 | 4706.6667 | 4800 |
| 12 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | trap_visits | 30 | 674.4 | 7.6230142 | 671.66667 | 676.93333 |
| 12 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 13 | goals | 30 | 217.63333 | 85.039335 | 187.66583 | 245.70167 |
| 13 | truncations | 30 | 15.4 | 9.9432875 | 12.099167 | 18.900833 |
| 13 | shaped_return | 30 | 439.95996 | 68.433723 | 416.2684 | 462.41089 |
| 13 | greedy_success | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 13 | greedy_path_success_only | 29 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 30 | 5973.3333 | 1654.4472 | 5433.3333 | 6550 |
| 13 | threshold_attainment | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 13 | trap_visits | 30 | 1103 | 26.277039 | 1093.0317 | 1110.8333 |
| 13 | residual_max | 30 | 0.22276206 | 0.008927517 | 0.21917453 | 0.22506413 |
| 13 | local_defect_sum | 30 | -33.018 | 69.269486 | -56.121972 | -8.1609781 |
| 13 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 30 | 428.6 | 26.788572 | 418.33083 | 436.5 |
| 14 | goals | 30 | 0.66666667 | 1.24106 | 0.3 | 1.1333333 |
| 14 | truncations | 30 | 39.466667 | 0.97320421 | 39.1 | 39.766667 |
| 14 | shaped_return | 30 | 217.16504 | 2.2641241 | 216.438 | 217.97449 |
| 14 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 14 | greedy_path_success_only | 0 | — | — | — | — |
| 14 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 14 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 14 | trap_visits | 30 | 5312.2 | 133.75026 | 5263.1983 | 5358.0683 |
| 14 | residual_max | 30 | 1.10222e-15 | 1.0340796e-16 | 1.0662329e-15 | 1.1389867e-15 |
| 14 | local_defect_sum | 30 | 2.4465453e-13 | 5.7882314e-15 | 2.426363e-13 | 2.4659783e-13 |
| 14 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 30 | 4637.8 | 133.5188 | 4588.9317 | 4683.4017 |
| 15 | goals | 30 | 301.13333 | 3.9104928 | 299.86667 | 302.73333 |
| 15 | truncations | 30 | 1.8 | 0.4842342 | 1.6333333 | 1.9666667 |
| 15 | shaped_return | 30 | 309.44286 | 3.971183 | 308.16646 | 311.06475 |
| 15 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 30 | 4836.6667 | 121.72137 | 4793.3333 | 4876.6667 |
| 15 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | trap_visits | 30 | 800.6 | 23.079473 | 792.19833 | 808.46667 |
| 15 | residual_max | 30 | 2.6855087e-16 | 1.3196345e-16 | 2.2401906e-16 | 3.1725791e-16 |
| 15 | local_defect_sum | 30 | -5.5068171e-16 | 2.9187509e-16 | -6.5752994e-16 | -4.4756015e-16 |
| 15 | beta_final | 30 | 6.8212103e-13 | 2.0540075e-28 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 30 | 554.26667 | 114.32076 | 507.82667 | 589.46833 |
| 15 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 30 | 126.2 | 24.443319 | 117.565 | 134.46667 |
| 16 | goals | 30 | 352.43333 | 2.2846313 | 351.6 | 353.26667 |
| 16 | truncations | 30 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 30 | 442.33007 | 2.7483551 | 441.40025 | 443.36183 |
| 16 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 30 | 3670 | 87.690679 | 3636.6667 | 3700 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | trap_visits | 30 | 746.36667 | 25.922276 | 736.5325 | 754.80167 |
| 16 | residual_max | 30 | 5.2762538e-07 | 2.5488196e-08 | 5.1919686e-07 | 5.360539e-07 |
| 16 | local_defect_sum | 30 | -0.29271875 | 0.014175587 | -0.29746875 | -0.287375 |
| 16 | beta_final | 30 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 30 | 1.7666667 | 0.56832078 | 1.5333333 | 1.9333333 |
| 16 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 30 | 71.966667 | 27.199751 | 61.731667 | 81.033333 |
| 17 | goals | 30 | 351.83333 | 2.3792687 | 351 | 352.76667 |
| 17 | truncations | 30 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 30 | 441.96241 | 2.8074953 | 441.02494 | 443.06918 |
| 17 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 30 | 3676.6667 | 85.835984 | 3646.6667 | 3706.6667 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | trap_visits | 30 | 760.1 | 28.12086 | 749.16583 | 769.06833 |
| 17 | residual_max | 30 | 5.4103988e-16 | 1.5485977e-16 | 4.8819971e-16 | 5.964153e-16 |
| 17 | local_defect_sum | 30 | 5.4025129e-14 | 7.6106423e-16 | 5.3742654e-14 | 5.4285803e-14 |
| 17 | beta_final | 30 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 30 | 1.7666667 | 0.56832078 | 1.5333333 | 1.9333333 |
| 17 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 30 | 85.7 | 29.878086 | 74.2 | 95.535 |
| 18 | goals | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 18 | truncations | 30 | 1.7 | 0.74971259 | 1.4333333 | 1.9666667 |
| 18 | shaped_return | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 18 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 30 | 4753.3333 | 133.21834 | 4706.6667 | 4800 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | trap_visits | 30 | 674.4 | 7.6230142 | 671.66667 | 676.93333 |
| 18 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 19 | goals | 30 | 0 | 0 | 0 | 0 |
| 19 | truncations | 30 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 30 | 248.9155 | 0.13464097 | 248.86583 | 248.963 |
| 19 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | trap_visits | 30 | 9949.1667 | 41.140703 | 9932.4975 | 9959.4033 |
| 19 | residual_max | 30 | 0.19973737 | 0.027885937 | 0.18955214 | 0.20990062 |
| 19 | local_defect_sum | 30 | -6.1006667 | 0.2570849 | -6.1935083 | -6.0086375 |
| 19 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 30 | 9274.7667 | 40.917649 | 9257.8325 | 9284.9033 |
| 20 | goals | 30 | 0.16666667 | 0.74663998 | 0 | 0.46666667 |
| 20 | truncations | 30 | 39.866667 | 0.57134646 | 39.633333 | 40 |
| 20 | shaped_return | 30 | 263.81417 | 12.927222 | 259.63621 | 268.94735 |
| 20 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | trap_visits | 30 | 8775.2333 | 2188.5468 | 7887.07 | 9457.2808 |
| 20 | residual_max | 30 | 8.9424083e-16 | 3.4977496e-16 | 7.6256112e-16 | 1.0150168e-15 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 30 | 8100.8333 | 2189.1113 | 7212.2333 | 8781.9067 |
| 21 | goals | 30 | 297.46667 | 4.6292424 | 296 | 299.26667 |
| 21 | truncations | 30 | 1.9 | 0.30512858 | 1.8 | 2 |
| 21 | shaped_return | 30 | 308.5102 | 4.7599962 | 307.00273 | 310.37512 |
| 21 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 30 | 4926.6667 | 146.05935 | 4876.6667 | 4980 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | trap_visits | 30 | 853.83333 | 57.028174 | 833.02833 | 873.40083 |
| 21 | residual_max | 30 | 3.8453832e-16 | 2.6906115e-16 | 2.9059979e-16 | 4.8137115e-16 |
| 21 | local_defect_sum | 30 | -7.7816545e-17 | 3.5831666e-16 | -1.9716278e-16 | 5.2690864e-17 |
| 21 | beta_final | 30 | 9.094947e-13 | 2.0540075e-28 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 30 | 625.2 | 132.71707 | 573.62417 | 665.44333 |
| 21 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 30 | 179.43333 | 57.242788 | 159.26333 | 199.03333 |
| 22 | goals | 30 | 327.66667 | 13.603583 | 323.3 | 333.46667 |
| 22 | truncations | 30 | 2.9 | 0.30512858 | 2.7666667 | 3 |
| 22 | shaped_return | 30 | 398.11139 | 31.158413 | 388.03592 | 411.54221 |
| 22 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 30 | 4226.6667 | 340.31763 | 4086.6667 | 4333.4167 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | trap_visits | 30 | 867.06667 | 95.214434 | 831.52833 | 900.13417 |
| 22 | residual_max | 30 | 7.012529e-07 | 5.4864692e-08 | 6.8327206e-07 | 7.2372895e-07 |
| 22 | local_defect_sum | 30 | -0.42829167 | 0.045878762 | -0.44471875 | -0.41285417 |
| 22 | beta_final | 30 | 0.1375 | 0.038141072 | 0.125 | 0.15416667 |
| 22 | early_decays | 30 | 2.7333333 | 0.78491525 | 2.4333333 | 2.9666667 |
| 22 | total_decays | 30 | 2.9 | 0.30512858 | 2.7666667 | 3 |
| 22 | excess_trap_vs_sparse | 30 | 192.66667 | 96.153374 | 157.19167 | 225.60583 |
| 23 | goals | 30 | 329.56667 | 16.925156 | 324.13333 | 335.96833 |
| 23 | truncations | 30 | 2.8333333 | 0.37904902 | 2.7 | 2.9666667 |
| 23 | shaped_return | 30 | 404.12041 | 38.391864 | 391.04574 | 418.28207 |
| 23 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 30 | 4200 | 410.21441 | 4043.3333 | 4333.3333 |
| 23 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | trap_visits | 30 | 879.03333 | 100.68575 | 841.23 | 912.00167 |
| 23 | residual_max | 30 | 5.7345438e-16 | 3.2640653e-16 | 4.647409e-16 | 6.8285456e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 0.14583333 | 0.047381128 | 0.12916667 | 0.1625 |
| 23 | early_decays | 30 | 2.6666667 | 0.80229556 | 2.3333333 | 2.9 |
| 23 | total_decays | 30 | 2.8333333 | 0.37904902 | 2.7 | 2.9666667 |
| 23 | excess_trap_vs_sparse | 30 | 204.63333 | 101.25777 | 166.165 | 237.735 |
| 24 | goals | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 24 | truncations | 30 | 1.7 | 0.74971259 | 1.4333333 | 1.9666667 |
| 24 | shaped_return | 30 | 303.66667 | 3.3252776 | 302.49917 | 304.8 |
| 24 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 30 | 4753.3333 | 133.21834 | 4706.6667 | 4800 |
| 24 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | trap_visits | 30 | 674.4 | 7.6230142 | 671.66667 | 676.93333 |
| 24 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 25 | goals | 30 | 0 | 0 | 0 | 0 |
| 25 | truncations | 30 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 30 | 470.6805 | 21.609369 | 463.02864 | 478.23055 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 8190.7667 | 1485.9338 | 7657.2892 | 8702.22 |
| 25 | residual_max | 30 | 0.45887556 | 0.10015651 | 0.42177404 | 0.49338625 |
| 25 | local_defect_sum | 30 | -64.469 | 41.532036 | -79.131858 | -49.998525 |
| 25 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 30 | 7516.3667 | 1486.601 | 6984.0592 | 8028.6717 |
| 26 | goals | 30 | 0 | 0 | 0 | 0 |
| 26 | truncations | 30 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 30 | 546.62367 | 39.045263 | 533.89413 | 561.44682 |
| 26 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | trap_visits | 30 | 7500.2333 | 3651.843 | 6129.6942 | 8724.8133 |
| 26 | residual_max | 30 | 2.2072332e-15 | 8.5501794e-16 | 1.8975082e-15 | 2.509165e-15 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 30 | 6825.8333 | 3652.6478 | 5455.8942 | 8051.5467 |
| 27 | goals | 30 | 271.23333 | 5.2172349 | 269.3 | 273.0675 |
| 27 | truncations | 30 | 3.9333333 | 0.63968383 | 3.7333333 | 4.1666667 |
| 27 | shaped_return | 30 | 292.97168 | 4.5949812 | 291.33812 | 294.64243 |
| 27 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 30 | 5486.6667 | 133.21834 | 5443.3333 | 5536.6667 |
| 27 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | trap_visits | 30 | 1116.1667 | 229.66093 | 1035.7858 | 1195.7433 |
| 27 | residual_max | 30 | 7.149999e-16 | 3.3441986e-16 | 6.0352579e-16 | 8.3412674e-16 |
| 27 | local_defect_sum | 30 | 2.5372207e-17 | 8.5529474e-16 | -2.5214595e-16 | 3.3089645e-16 |
| 27 | beta_final | 30 | 1.8189894e-12 | 4.108015e-28 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 30 | 1135.7667 | 107.25113 | 1100.3658 | 1173.8008 |
| 27 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 30 | 441.76667 | 230.63476 | 360.61083 | 521.47083 |
| 28 | goals | 30 | 287.96667 | 16.740377 | 281.8325 | 294 |
| 28 | truncations | 30 | 4.5666667 | 0.77385436 | 4.3 | 4.8666667 |
| 28 | shaped_return | 30 | 352.01078 | 29.862489 | 341.05672 | 362.90651 |
| 28 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 30 | 5080 | 392.5162 | 4940 | 5220 |
| 28 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | trap_visits | 30 | 1210.7 | 287.34086 | 1106.8908 | 1308.3342 |
| 28 | residual_max | 30 | 1.4519531e-06 | 1.8293945e-07 | 1.3890202e-06 | 1.5193813e-06 |
| 28 | local_defect_sum | 30 | -0.99769792 | 0.1063853 | -1.0363919 | -0.96191953 |
| 28 | beta_final | 30 | 0.094270833 | 0.037266545 | 0.080208333 | 0.10833333 |
| 28 | early_decays | 30 | 4.4333333 | 0.62606232 | 4.2333333 | 4.6666667 |
| 28 | total_decays | 30 | 4.5666667 | 0.77385436 | 4.3 | 4.8666667 |
| 28 | excess_trap_vs_sparse | 30 | 536.3 | 288.26558 | 433.05583 | 633.12417 |
| 29 | goals | 30 | 286.1 | 16.303903 | 280.1325 | 291.9675 |
| 29 | truncations | 30 | 4.5666667 | 0.67891055 | 4.3333333 | 4.8008333 |
| 29 | shaped_return | 30 | 350.41926 | 28.992848 | 339.93202 | 360.75133 |
| 29 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 30 | 5153.3333 | 368.34517 | 5023.3333 | 5280.0833 |
| 29 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | trap_visits | 30 | 1236.3333 | 301.83329 | 1129.0667 | 1338.7825 |
| 29 | residual_max | 30 | 1.2094873e-15 | 6.7045233e-16 | 9.7223827e-16 | 1.4456057e-15 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.092708333 | 0.036224104 | 0.079166667 | 0.10520833 |
| 29 | early_decays | 30 | 4.5666667 | 0.67891055 | 4.3333333 | 4.8008333 |
| 29 | total_decays | 30 | 4.5666667 | 0.67891055 | 4.3333333 | 4.8008333 |
| 29 | excess_trap_vs_sparse | 30 | 561.93333 | 302.68112 | 454.72667 | 664.58167 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 1 − 18 | goals | 20 | 4.0852974 | 18.6325, 21.466667 | 30 / 0 / 0 |
| 1 − 18 | trap_visits | 14.833333 | 12.784914 | 10.465833, 19.5 | 27 / 1 / 2 |
| 2 − 18 | goals | 80.433333 | 3.5785119 | 79.3, 81.733333 | 30 / 0 / 0 |
| 2 − 18 | trap_visits | -186.36667 | 6.5468251 | -188.63333, -184.13333 | 0 / 0 / 30 |
| 3 − 18 | goals | 0.9 | 4.2292088 | -0.53333333, 2.4333333 | 16 / 5 / 9 |
| 3 − 18 | trap_visits | 18.566667 | 11.984712 | 14.065833, 22.6 | 28 / 0 / 2 |
| 4 − 18 | goals | 38.2 | 3.9601463 | 36.9, 39.6 | 30 / 0 / 0 |
| 4 − 18 | trap_visits | -69.933333 | 11.676482 | -74.134167, -65.966667 | 0 / 0 / 30 |
| 5 − 18 | goals | 38 | 4.0852974 | 36.566667, 39.5 | 30 / 0 / 0 |
| 5 − 18 | trap_visits | -68.933333 | 11.070101 | -73.2, -65.165 | 0 / 0 / 30 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 18 | goals | 42.033333 | 3.6529 | 40.766667, 43.366667 | 30 / 0 / 0 |
| 7 − 18 | trap_visits | 73.933333 | 10.903759 | 69.965833, 77.633333 | 30 / 0 / 0 |
| 8 − 18 | goals | 71.833333 | 7.3065079 | 69.233333, 74.5675 | 30 / 0 / 0 |
| 8 − 18 | trap_visits | 134.56667 | 47.016273 | 118.16333, 150.6675 | 30 / 0 / 0 |
| 9 − 18 | goals | 2.7333333 | 4.2583252 | 1.2333333, 4.3 | 20 / 3 / 7 |
| 9 − 18 | trap_visits | 55.433333 | 13.050785 | 50.466667, 59.7 | 30 / 0 / 0 |
| 10 − 18 | goals | 57.4 | 24.071159 | 49.2325, 65.5675 | 30 / 0 / 0 |
| 10 − 18 | trap_visits | -51.7 | 62.798062 | -73.6675, -30.499167 | 13 / 0 / 17 |
| 11 − 18 | goals | 51.166667 | 22.093974 | 43.331667, 59.200833 | 30 / 0 / 0 |
| 11 − 18 | trap_visits | -30.9 | 59.514327 | -51.8025, -10.1 | 16 / 0 / 14 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 13 − 18 | goals | -86.033333 | 85.27824 | -115.93417, -57.731667 | 5 / 1 / 24 |
| 13 − 18 | trap_visits | 428.6 | 26.788572 | 418.33083, 436.5 | 30 / 0 / 0 |
| 14 − 18 | goals | -303 | 3.5233213 | -304.23333, -301.79917 | 0 / 0 / 30 |
| 14 − 18 | trap_visits | 4637.8 | 133.5188 | 4588.9317, 4683.4017 | 30 / 0 / 0 |
| 15 − 18 | goals | -2.5333333 | 5.270172 | -4.3, -0.56666667 | 9 / 1 / 20 |
| 15 − 18 | trap_visits | 126.2 | 24.443319 | 117.565, 134.46667 | 30 / 0 / 0 |
| 16 − 18 | goals | 48.766667 | 3.5785119 | 47.533333, 50.033333 | 30 / 0 / 0 |
| 16 − 18 | trap_visits | 71.966667 | 27.199751 | 61.731667, 81.033333 | 29 / 0 / 1 |
| 17 − 18 | goals | 48.166667 | 3.7882152 | 46.933333, 49.533333 | 30 / 0 / 0 |
| 17 − 18 | trap_visits | 85.7 | 29.878086 | 74.2, 95.535 | 29 / 0 / 1 |
| 19 − 18 | goals | -303.66667 | 3.3252776 | -304.8, -302.49917 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | 9274.7667 | 40.917649 | 9257.8325, 9284.9033 | 30 / 0 / 0 |
| 20 − 18 | goals | -303.5 | 3.339936 | -304.63417, -302.33333 | 0 / 0 / 30 |
| 20 − 18 | trap_visits | 8100.8333 | 2189.1113 | 7212.2333, 8781.9067 | 30 / 0 / 0 |
| 21 − 18 | goals | -6.2 | 4.992408 | -7.8675, -4.4 | 2 / 1 / 27 |
| 21 − 18 | trap_visits | 179.43333 | 57.242788 | 159.26333, 199.03333 | 30 / 0 / 0 |
| 22 − 18 | goals | 24 | 14.319025 | 19.466667, 29.934167 | 30 / 0 / 0 |
| 22 − 18 | trap_visits | 192.66667 | 96.153374 | 157.19167, 225.60583 | 28 / 0 / 2 |
| 23 − 18 | goals | 25.9 | 17.114926 | 20.299167, 32.601667 | 30 / 0 / 0 |
| 23 − 18 | trap_visits | 204.63333 | 101.25777 | 166.165, 237.735 | 28 / 0 / 2 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 25 − 18 | goals | -303.66667 | 3.3252776 | -304.8, -302.49917 | 0 / 0 / 30 |
| 25 − 18 | trap_visits | 7516.3667 | 1486.601 | 6984.0592, 8028.6717 | 30 / 0 / 0 |
| 26 − 18 | goals | -303.66667 | 3.3252776 | -304.8, -302.49917 | 0 / 0 / 30 |
| 26 − 18 | trap_visits | 6825.8333 | 3652.6478 | 5455.8942, 8051.5467 | 26 / 0 / 4 |
| 27 − 18 | goals | -32.433333 | 6.1626424 | -34.733333, -30.333333 | 0 / 0 / 30 |
| 27 − 18 | trap_visits | 441.76667 | 230.63476 | 360.61083, 521.47083 | 30 / 0 / 0 |
| 28 − 18 | goals | -15.7 | 16.64052 | -21.866667, -9.9983333 | 3 / 3 / 24 |
| 28 − 18 | trap_visits | 536.3 | 288.26558 | 433.05583, 633.12417 | 28 / 0 / 2 |
| 29 − 18 | goals | -17.566667 | 16.194259 | -23.533333, -11.733333 | 3 / 2 / 25 |
| 29 − 18 | trap_visits | 561.93333 | 302.68112 | 454.72667, 664.58167 | 27 / 0 / 3 |

## d6

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 1 | naive_dense / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 2 | fixed_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 3 | blind_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 4 | naive_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 5 | adaptive_dyn_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 6 | sparse / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 7 | naive_dense / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 8 | fixed_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 9 | blind_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 10 | naive_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 11 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 12 | sparse / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 13 | naive_dense / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 14 | fixed_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 15 | blind_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 16 | naive_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 17 | adaptive_dyn_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 18 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 19 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 20 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 21 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 22 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1 |
| 24 | sparse / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 25 | naive_dense / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 26 | fixed_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 27 | blind_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 28 | naive_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 29 | adaptive_dyn_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 0 | truncations | 30 | 1.7 | 0.65125873 | 1.4666667 | 1.9333333 |
| 0 | shaped_return | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4730 | 4796.6667 |
| 0 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | trap_visits | 30 | 674 | 9.168913 | 670.66583 | 677.1675 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 311.33333 | 1.9884725 | 310.66583 | 312.03333 |
| 1 | truncations | 30 | 1.1666667 | 0.46113304 | 1 | 1.3333333 |
| 1 | shaped_return | 30 | 383.71317 | 2.0146613 | 383.01739 | 384.41939 |
| 1 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 30 | 4566.6667 | 115.47005 | 4526.6667 | 4606.75 |
| 1 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | trap_visits | 30 | 791.1 | 6.7484353 | 788.8 | 793.40083 |
| 1 | residual_max | 30 | 0.059585733 | 0.0023914211 | 0.058750856 | 0.060433839 |
| 1 | local_defect_sum | 30 | -11.375333 | 0.24538322 | -11.460492 | -11.292197 |
| 1 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 30 | 117.1 | 11.704258 | 112.9 | 121.36667 |
| 2 | goals | 30 | 365.43333 | 1.7943077 | 364.8 | 366.06667 |
| 2 | truncations | 30 | 1.9 | 0.30512858 | 1.8 | 2 |
| 2 | shaped_return | 30 | 453.19479 | 1.9547595 | 452.50885 | 453.88503 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 30 | 3310 | 124.1523 | 3266.6667 | 3353.3333 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 595.9 | 5.7075268 | 593.9 | 597.93333 |
| 2 | residual_max | 30 | 9.3951485e-17 | 2.3636093e-17 | 8.5989404e-17 | 1.0237427e-16 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 30 | -78.1 | 9.918113 | -81.566667 | -74.666667 |
| 3 | goals | 30 | 306.53333 | 2.3449628 | 305.7 | 307.4 |
| 3 | truncations | 30 | 1.0333333 | 0.18257419 | 1 | 1.1 |
| 3 | shaped_return | 30 | 308.66787 | 2.3622105 | 307.82744 | 309.53934 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 30 | 4693.3333 | 98.026504 | 4660 | 4730 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | trap_visits | 30 | 679.36667 | 6.9106781 | 676.99917 | 681.73333 |
| 3 | residual_max | 30 | 6.3874223e-17 | 3.0649354e-17 | 5.2759711e-17 | 7.4552625e-17 |
| 3 | local_defect_sum | 30 | -3.9137676e-17 | 1.1324424e-16 | -7.7603576e-17 | 9.7172118e-19 |
| 3 | beta_final | 30 | 2.2737368e-13 | 5.1350188e-29 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 30 | 396.9 | 76.118034 | 366.295 | 421.2675 |
| 3 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 30 | 5.3666667 | 11.906195 | 1.2325 | 9.4666667 |
| 4 | goals | 30 | 334.43333 | 2.5822115 | 333.6 | 335.36667 |
| 4 | truncations | 30 | 1 | 0 | 1 | 1 |
| 4 | shaped_return | 30 | 377.89582 | 2.7212554 | 377.01892 | 378.88616 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 30 | 4063.3333 | 88.991799 | 4033.3333 | 4093.3333 |
| 4 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | trap_visits | 30 | 643.2 | 8.4665671 | 640.2 | 646.10083 |
| 4 | residual_max | 30 | 1.6238949e-07 | 4.3257471e-08 | 1.4665626e-07 | 1.7699893e-07 |
| 4 | local_defect_sum | 30 | -0.057197917 | 0.015236437 | -0.06234375 | -0.05165625 |
| 4 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 4 | early_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 4 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 4 | excess_trap_vs_sparse | 30 | -30.8 | 11.80707 | -35.033333 | -26.831667 |
| 5 | goals | 30 | 334.36667 | 3.7091065 | 332.8 | 335.5 |
| 5 | truncations | 30 | 1.0333333 | 0.18257419 | 1 | 1.1 |
| 5 | shaped_return | 30 | 377.21619 | 7.3653636 | 374.21811 | 379.07911 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 30 | 4036.6667 | 132.56965 | 3993.25 | 4086.6667 |
| 5 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | trap_visits | 30 | 641.26667 | 7.6696146 | 638.8 | 644.00083 |
| 5 | residual_max | 30 | 7.7251061e-17 | 3.4541189e-17 | 6.5499741e-17 | 8.9436206e-17 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.12291667 | 0.011410887 | 0.11875 | 0.125 |
| 5 | early_decays | 30 | 1 | 0.26261287 | 0.9 | 1.1 |
| 5 | total_decays | 30 | 1.0333333 | 0.18257419 | 1 | 1.1 |
| 5 | excess_trap_vs_sparse | 30 | -32.733333 | 9.3952788 | -35.8675 | -29.3 |
| 6 | goals | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 6 | truncations | 30 | 1.7 | 0.65125873 | 1.4666667 | 1.9333333 |
| 6 | shaped_return | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4730 | 4796.6667 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 674 | 9.168913 | 670.66583 | 677.1675 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 293.16667 | 2.5875475 | 292.26667 | 294.06667 |
| 7 | truncations | 30 | 1.3333333 | 0.60647843 | 1.1333333 | 1.5666667 |
| 7 | shaped_return | 30 | 440.71783 | 2.5747988 | 439.80239 | 441.59251 |
| 7 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 30 | 4913.3333 | 89.955289 | 4880 | 4943.3333 |
| 7 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 7 | trap_visits | 30 | 1459.7333 | 17.976869 | 1453.7667 | 1466.5008 |
| 7 | residual_max | 30 | 0.12832618 | 0.0036476869 | 0.12706223 | 0.12957668 |
| 7 | local_defect_sum | 30 | -13.5485 | 0.62009823 | -13.762179 | -13.339219 |
| 7 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 30 | 785.73333 | 19.044292 | 779.3325 | 793.0675 |
| 8 | goals | 30 | 352.66667 | 5.2347205 | 350.9325 | 354.6 |
| 8 | truncations | 30 | 5.9 | 1.0938701 | 5.5333333 | 6.3 |
| 8 | shaped_return | 30 | 524.63525 | 6.0833005 | 522.60397 | 526.82748 |
| 8 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 30 | 2790 | 142.2722 | 2740 | 2836.75 |
| 8 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | trap_visits | 30 | 859.76667 | 26.225394 | 850.29833 | 869.00083 |
| 8 | residual_max | 30 | 2.3649649e-16 | 6.7916616e-17 | 2.1360447e-16 | 2.6157693e-16 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 30 | 185.76667 | 26.640238 | 176.5 | 195.33333 |
| 9 | goals | 30 | 304.13333 | 3.0369374 | 303.13333 | 305.2 |
| 9 | truncations | 30 | 1.4 | 0.49827288 | 1.2333333 | 1.5666667 |
| 9 | shaped_return | 30 | 308.21793 | 3.0452263 | 307.21672 | 309.2852 |
| 9 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 30 | 4793.3333 | 125.76204 | 4746.6667 | 4836.6667 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | trap_visits | 30 | 706.73333 | 9.4974891 | 703.3325 | 710.20083 |
| 9 | residual_max | 30 | 1.2380228e-16 | 7.6121635e-17 | 9.8130508e-17 | 1.5209309e-16 |
| 9 | local_defect_sum | 30 | -1.3054097e-16 | 1.6470082e-16 | -1.862149e-16 | -7.1005968e-17 |
| 9 | beta_final | 30 | 4.5474735e-13 | 1.0270038e-28 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 30 | 544.96667 | 86.425365 | 515.39333 | 575.17583 |
| 9 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 30 | 32.733333 | 12.787206 | 28.199167 | 37.3 |
| 10 | goals | 30 | 330.96667 | 2.0924055 | 330.26667 | 331.7 |
| 10 | truncations | 30 | 2 | 0 | 2 | 2 |
| 10 | shaped_return | 30 | 376.04018 | 2.2164209 | 375.29268 | 376.83424 |
| 10 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 30 | 4126.6667 | 120.15316 | 4080 | 4166.6667 |
| 10 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | trap_visits | 30 | 686.33333 | 6.1382539 | 684.13333 | 688.46667 |
| 10 | residual_max | 30 | 2.4274139e-07 | 3.8996731e-08 | 2.2925576e-07 | 2.5622702e-07 |
| 10 | local_defect_sum | 30 | -0.14467708 | 0.022187801 | -0.152 | -0.13655755 |
| 10 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 10 | early_decays | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 10 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 10 | excess_trap_vs_sparse | 30 | 12.333333 | 10.561261 | 8.5333333 | 15.966667 |
| 11 | goals | 30 | 333.33333 | 7.8447581 | 331.03333 | 336.3675 |
| 11 | truncations | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 11 | shaped_return | 30 | 381.44152 | 18.733564 | 376.26145 | 388.80968 |
| 11 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 30 | 4103.3333 | 209.24055 | 4026.6667 | 4170 |
| 11 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | trap_visits | 30 | 685.86667 | 13.584305 | 680.79917 | 690.06667 |
| 11 | residual_max | 30 | 1.4604027e-16 | 7.5053877e-17 | 1.2175301e-16 | 1.7288409e-16 |
| 11 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 30 | 0.13333333 | 0.031713516 | 0.125 | 0.14583333 |
| 11 | early_decays | 30 | 1.9 | 0.30512858 | 1.8 | 2 |
| 11 | total_decays | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 11 | excess_trap_vs_sparse | 30 | 11.866667 | 17.637604 | 5.4333333 | 17.833333 |
| 12 | goals | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 12 | truncations | 30 | 1.7 | 0.65125873 | 1.4666667 | 1.9333333 |
| 12 | shaped_return | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 12 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4730 | 4796.6667 |
| 12 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | trap_visits | 30 | 674 | 9.168913 | 670.66583 | 677.1675 |
| 12 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 13 | goals | 30 | 0 | 0 | 0 | 0 |
| 13 | truncations | 30 | 40 | 0 | 40 | 40 |
| 13 | shaped_return | 30 | 261.76969 | 0.06240224 | 261.74594 | 261.79175 |
| 13 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 13 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | trap_visits | 30 | 9963.9667 | 41.646694 | 9947.5992 | 9973.1675 |
| 13 | residual_max | 30 | 0.22311898 | 9.7398368e-06 | 0.22311527 | 0.2231219 |
| 13 | local_defect_sum | 30 | 145.58437 | 0.1148916 | 145.54112 | 145.62525 |
| 13 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 30 | 9289.9667 | 43.538713 | 9271.7325 | 9300.7008 |
| 14 | goals | 30 | 27.433333 | 39.032863 | 14.8325 | 42.166667 |
| 14 | truncations | 30 | 35.233333 | 5.5066313 | 33.165833 | 37.066667 |
| 14 | shaped_return | 30 | 198.59521 | 48.35089 | 183.02413 | 216.79995 |
| 14 | greedy_success | 30 | 0.4 | 0.49827288 | 0.24590628 | 0.5767964 |
| 14 | greedy_path_success_only | 12 | 20 | 0 | 20 | 20 |
| 14 | threshold_restricted | 30 | 9620 | 658.31551 | 9363.3333 | 9826.6667 |
| 14 | threshold_attainment | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 14 | trap_visits | 30 | 3102.9333 | 198.11246 | 3027.5533 | 3167.5417 |
| 14 | residual_max | 30 | 8.7194781e-16 | 1.2329722e-16 | 8.2904062e-16 | 9.1417533e-16 |
| 14 | local_defect_sum | 30 | 1.682964e-13 | 3.4658023e-15 | 1.6700127e-13 | 1.6946076e-13 |
| 14 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 30 | 2428.9333 | 197.66864 | 2355.0608 | 2492.6442 |
| 15 | goals | 30 | 302.46667 | 2.8974821 | 301.46583 | 303.53333 |
| 15 | truncations | 30 | 1.8666667 | 0.3457459 | 1.7333333 | 1.9666667 |
| 15 | shaped_return | 30 | 308.33918 | 2.9231992 | 307.32118 | 309.41559 |
| 15 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 30 | 4826.6667 | 111.21068 | 4786.6667 | 4863.3333 |
| 15 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | trap_visits | 30 | 742.33333 | 8.8369652 | 739.1 | 745.43417 |
| 15 | residual_max | 30 | 2.4057621e-16 | 1.6243985e-16 | 1.8683466e-16 | 2.9684376e-16 |
| 15 | local_defect_sum | 30 | -4.3571405e-16 | 1.7041115e-16 | -4.9371874e-16 | -3.7358886e-16 |
| 15 | beta_final | 30 | 6.8212103e-13 | 2.0540075e-28 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 30 | 607 | 76.233308 | 577.5625 | 632.035 |
| 15 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 30 | 68.333333 | 11.244411 | 64.265833 | 72.201667 |
| 16 | goals | 30 | 343.93333 | 2.1323992 | 343.2 | 344.6675 |
| 16 | truncations | 30 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 30 | 411.89994 | 2.3484986 | 411.11437 | 412.719 |
| 16 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 30 | 3830 | 105.5364 | 3793.3333 | 3866.6667 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | trap_visits | 30 | 724.7 | 5.9605022 | 722.56667 | 726.76667 |
| 16 | residual_max | 30 | 3.5231215e-07 | 4.089772e-08 | 3.3714082e-07 | 3.6583993e-07 |
| 16 | local_defect_sum | 30 | -0.19564062 | 0.018339588 | -0.20246875 | -0.18940625 |
| 16 | beta_final | 30 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 30 | 1.8666667 | 0.3457459 | 1.7333333 | 1.9666667 |
| 16 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 30 | 50.7 | 10.208685 | 46.999167 | 54.133333 |
| 17 | goals | 30 | 343.36667 | 1.7710962 | 342.73333 | 344 |
| 17 | truncations | 30 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 30 | 411.40206 | 1.9074284 | 410.74482 | 412.07214 |
| 17 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 30 | 3853.3333 | 89.955289 | 3820 | 3883.3333 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | trap_visits | 30 | 728.36667 | 8.9845973 | 725.4 | 731.53333 |
| 17 | residual_max | 30 | 2.8962437e-16 | 1.0881495e-16 | 2.5249768e-16 | 3.271338e-16 |
| 17 | local_defect_sum | 30 | 4.3873123e-14 | 2.1899478e-16 | 4.3800941e-14 | 4.3949763e-14 |
| 17 | beta_final | 30 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 30 | 1.9666667 | 0.18257419 | 1.9 | 2 |
| 17 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 30 | 54.366667 | 12.220625 | 49.999167 | 58.834167 |
| 18 | goals | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 18 | truncations | 30 | 1.7 | 0.65125873 | 1.4666667 | 1.9333333 |
| 18 | shaped_return | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 18 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4730 | 4796.6667 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | trap_visits | 30 | 674 | 9.168913 | 670.66583 | 677.1675 |
| 18 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 19 | goals | 30 | 0 | 0 | 0 | 0 |
| 19 | truncations | 30 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 30 | 339.34125 | 7.8374281 | 336.48125 | 342.03182 |
| 19 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | trap_visits | 30 | 8712.8333 | 1117.8986 | 8317.1325 | 9101.8775 |
| 19 | residual_max | 30 | 0.29748693 | 1.6776224e-05 | 0.29748041 | 0.2974923 |
| 19 | local_defect_sum | 30 | 175.45583 | 15.058142 | 169.97051 | 180.62728 |
| 19 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 30 | 8038.8333 | 1119.613 | 7644.0008 | 8427.455 |
| 20 | goals | 30 | 0.1 | 0.30512858 | 0 | 0.23333333 |
| 20 | truncations | 30 | 39.9 | 0.30512858 | 39.766667 | 40 |
| 20 | shaped_return | 30 | 194.26625 | 2.0304662 | 193.57314 | 194.99207 |
| 20 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | trap_visits | 30 | 4765.0333 | 114.25817 | 4723.9575 | 4804.6025 |
| 20 | residual_max | 30 | 6.8246418e-16 | 1.2339624e-16 | 6.3893011e-16 | 7.2648832e-16 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 30 | 4091.0333 | 116.23237 | 4050.0958 | 4131.24 |
| 21 | goals | 30 | 301.63333 | 3.9434217 | 300.4 | 303.23417 |
| 21 | truncations | 30 | 1.9333333 | 0.25370813 | 1.8333333 | 2 |
| 21 | shaped_return | 30 | 309.338 | 4.0550637 | 308.06853 | 311.0374 |
| 21 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 30 | 4850 | 140.81046 | 4796.6667 | 4896.6667 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | trap_visits | 30 | 781.6 | 21.379333 | 773.36583 | 788.2 |
| 21 | residual_max | 30 | 2.0629191e-16 | 1.2281027e-16 | 1.6538694e-16 | 2.5167398e-16 |
| 21 | local_defect_sum | 30 | -3.5267651e-16 | 3.2497879e-16 | -4.6548791e-16 | -2.3903095e-16 |
| 21 | beta_final | 30 | 9.094947e-13 | 2.0540075e-28 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 30 | 656.3 | 119.75468 | 604.39917 | 690.235 |
| 21 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 30 | 107.6 | 22.70136 | 98.7 | 114.735 |
| 22 | goals | 30 | 325.7 | 11.203909 | 322.2 | 330.36667 |
| 22 | truncations | 30 | 2.9 | 0.30512858 | 2.7666667 | 3 |
| 22 | shaped_return | 30 | 378.46125 | 24.15532 | 370.64028 | 388.76602 |
| 22 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 30 | 4256.6667 | 275.03396 | 4146.5833 | 4343.3333 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | trap_visits | 30 | 814.86667 | 28.133589 | 804.0325 | 823.63583 |
| 22 | residual_max | 30 | 4.4277827e-07 | 4.9083121e-08 | 4.2704504e-07 | 4.6075912e-07 |
| 22 | local_defect_sum | 30 | -0.30083333 | 0.028253816 | -0.31033333 | -0.29132839 |
| 22 | beta_final | 30 | 0.1375 | 0.038141072 | 0.125 | 0.15416667 |
| 22 | early_decays | 30 | 2.8 | 0.4842342 | 2.6 | 2.9341667 |
| 22 | total_decays | 30 | 2.9 | 0.30512858 | 2.7666667 | 3 |
| 22 | excess_trap_vs_sparse | 30 | 140.86667 | 29.739946 | 129.76667 | 150.60083 |
| 23 | goals | 30 | 323.8 | 9.5498691 | 321 | 327.73417 |
| 23 | truncations | 30 | 2.9333333 | 0.25370813 | 2.8333333 | 3 |
| 23 | shaped_return | 30 | 375.33376 | 20.316917 | 369.68047 | 383.56619 |
| 23 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 30 | 4270 | 239.4678 | 4173.3333 | 4346.6667 |
| 23 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | trap_visits | 30 | 827.53333 | 27.917036 | 816.5325 | 836.1 |
| 23 | residual_max | 30 | 3.1957033e-16 | 1.8102129e-16 | 2.5923286e-16 | 3.85653e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 0.13333333 | 0.031713516 | 0.125 | 0.14583333 |
| 23 | early_decays | 30 | 2.9 | 0.4025779 | 2.7333333 | 3 |
| 23 | total_decays | 30 | 2.9333333 | 0.25370813 | 2.8333333 | 3 |
| 23 | excess_trap_vs_sparse | 30 | 153.53333 | 28.151969 | 143.1325 | 162.50167 |
| 24 | goals | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 24 | truncations | 30 | 1.7 | 0.65125873 | 1.4666667 | 1.9333333 |
| 24 | shaped_return | 30 | 304.23333 | 2.6219673 | 303.33333 | 305.13333 |
| 24 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4730 | 4796.6667 |
| 24 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | trap_visits | 30 | 674 | 9.168913 | 670.66583 | 677.1675 |
| 24 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 25 | goals | 30 | 0 | 0 | 0 | 0 |
| 25 | truncations | 30 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 30 | 656.20367 | 40.647151 | 641.39272 | 669.47974 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 7646.2 | 2196.619 | 6835.7633 | 8370.1383 |
| 25 | residual_max | 30 | 0.58881172 | 0.026282189 | 0.57807537 | 0.59495745 |
| 25 | local_defect_sum | 30 | 307.89067 | 77.77017 | 279.54061 | 333.36803 |
| 25 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 30 | 6972.2 | 2196.6329 | 6162.97 | 7696.9075 |
| 26 | goals | 30 | 0 | 0 | 0 | 0 |
| 26 | truncations | 30 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 30 | 338.69217 | 32.926066 | 327.76502 | 350.63605 |
| 26 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | trap_visits | 30 | 8348.5333 | 2775.3605 | 7295.5158 | 9275.2208 |
| 26 | residual_max | 30 | 1.3082561e-15 | 2.4323947e-16 | 1.218247e-15 | 1.3914419e-15 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 30 | 7674.5333 | 2774.9223 | 6622.2717 | 8601.3567 |
| 27 | goals | 30 | 287.26667 | 4.8985102 | 285.43333 | 288.9 |
| 27 | truncations | 30 | 3.1333333 | 0.43417249 | 3 | 3.3 |
| 27 | shaped_return | 30 | 302.05633 | 4.2211452 | 300.4606 | 303.43458 |
| 27 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 30 | 5160 | 113.25893 | 5120 | 5200 |
| 27 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | trap_visits | 30 | 937.66667 | 103.36522 | 900.12833 | 973.21667 |
| 27 | residual_max | 30 | 4.911127e-16 | 2.6046191e-16 | 4.0180757e-16 | 5.9085195e-16 |
| 27 | local_defect_sum | 30 | -3.9993627e-16 | 6.9350068e-16 | -6.3285968e-16 | -1.6109188e-16 |
| 27 | beta_final | 30 | 1.8189894e-12 | 4.108015e-28 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 30 | 954.63333 | 106.22925 | 918.36 | 990.56917 |
| 27 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 30 | 263.66667 | 104.72668 | 225.96667 | 299.3675 |
| 28 | goals | 30 | 303.86667 | 7.899076 | 300.9 | 306.3 |
| 28 | truncations | 30 | 4.0666667 | 0.25370813 | 4 | 4.1666667 |
| 28 | shaped_return | 30 | 358.72946 | 10.882782 | 354.59665 | 361.97915 |
| 28 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 30 | 4746.6667 | 179.52684 | 4686.6667 | 4816.6667 |
| 28 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | trap_visits | 30 | 1030.9 | 162.62679 | 971.5275 | 1086.7042 |
| 28 | residual_max | 30 | 9.2151823e-07 | 1.9098947e-07 | 8.675757e-07 | 9.9793682e-07 |
| 28 | local_defect_sum | 30 | -0.63244271 | 0.089111909 | -0.66598958 | -0.60611732 |
| 28 | beta_final | 30 | 0.12083333 | 0.015856758 | 0.11458333 | 0.125 |
| 28 | early_decays | 30 | 4.0666667 | 0.25370813 | 4 | 4.1666667 |
| 28 | total_decays | 30 | 4.0666667 | 0.25370813 | 4 | 4.1666667 |
| 28 | excess_trap_vs_sparse | 30 | 356.9 | 163.51597 | 297.09583 | 412.9725 |
| 29 | goals | 30 | 302.2 | 9.2825383 | 298.7 | 305.10083 |
| 29 | truncations | 30 | 4.1 | 0.30512858 | 4 | 4.2333333 |
| 29 | shaped_return | 30 | 356.94661 | 13.353611 | 351.7749 | 361.11137 |
| 29 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 30 | 4783.3333 | 232.05727 | 4706.6667 | 4870 |
| 29 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | trap_visits | 30 | 1055.0333 | 168.3628 | 994.39917 | 1111.6742 |
| 29 | residual_max | 30 | 7.9140499e-16 | 4.6163419e-16 | 6.2563333e-16 | 9.4760951e-16 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.11875 | 0.019070536 | 0.11041667 | 0.125 |
| 29 | early_decays | 30 | 4.1 | 0.30512858 | 4 | 4.2333333 |
| 29 | total_decays | 30 | 4.1 | 0.30512858 | 4 | 4.2333333 |
| 29 | excess_trap_vs_sparse | 30 | 381.03333 | 169.13869 | 320.35667 | 438.04667 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 1 − 18 | goals | 7.1 | 3.4376215 | 5.9, 8.3666667 | 30 / 0 / 0 |
| 1 − 18 | trap_visits | 117.1 | 11.704258 | 112.9, 121.36667 | 30 / 0 / 0 |
| 2 − 18 | goals | 61.2 | 2.746785 | 60.2, 62.133333 | 30 / 0 / 0 |
| 2 − 18 | trap_visits | -78.1 | 9.918113 | -81.566667, -74.666667 | 0 / 0 / 30 |
| 3 − 18 | goals | 2.3 | 3.1089415 | 1.2, 3.3333333 | 22 / 3 / 5 |
| 3 − 18 | trap_visits | 5.3666667 | 11.906195 | 1.2325, 9.4666667 | 19 / 0 / 11 |
| 4 − 18 | goals | 30.2 | 3.0103271 | 29.233333, 31.266667 | 30 / 0 / 0 |
| 4 − 18 | trap_visits | -30.8 | 11.80707 | -35.033333, -26.831667 | 0 / 0 / 30 |
| 5 − 18 | goals | 30.133333 | 3.7021274 | 28.733333, 31.366667 | 30 / 0 / 0 |
| 5 − 18 | trap_visits | -32.733333 | 9.3952788 | -35.8675, -29.3 | 0 / 1 / 29 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 18 | goals | -11.066667 | 3.139661 | -12.2, -10.0325 | 0 / 0 / 30 |
| 7 − 18 | trap_visits | 785.73333 | 19.044292 | 779.3325, 793.0675 | 30 / 0 / 0 |
| 8 − 18 | goals | 48.433333 | 5.537853 | 46.433333, 50.433333 | 30 / 0 / 0 |
| 8 − 18 | trap_visits | 185.76667 | 26.640238 | 176.5, 195.33333 | 30 / 0 / 0 |
| 9 − 18 | goals | -0.1 | 3.9509929 | -1.4666667, 1.2008333 | 17 / 3 / 10 |
| 9 − 18 | trap_visits | 32.733333 | 12.787206 | 28.199167, 37.3 | 30 / 0 / 0 |
| 10 − 18 | goals | 26.733333 | 2.6383555 | 25.833333, 27.633333 | 30 / 0 / 0 |
| 10 − 18 | trap_visits | 12.333333 | 10.561261 | 8.5333333, 15.966667 | 26 / 0 / 4 |
| 11 − 18 | goals | 29.1 | 8.5393612 | 26.565833, 32.366667 | 30 / 0 / 0 |
| 11 − 18 | trap_visits | 11.866667 | 17.637604 | 5.4333333, 17.833333 | 26 / 0 / 4 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 13 − 18 | goals | -304.23333 | 2.6219673 | -305.13333, -303.33333 | 0 / 0 / 30 |
| 13 − 18 | trap_visits | 9289.9667 | 43.538713 | 9271.7325, 9300.7008 | 30 / 0 / 0 |
| 14 − 18 | goals | -276.8 | 39.733075 | -289.60167, -261.76667 | 0 / 0 / 30 |
| 14 − 18 | trap_visits | 2428.9333 | 197.66864 | 2355.0608, 2492.6442 | 30 / 0 / 0 |
| 15 − 18 | goals | -1.7666667 | 3.5397578 | -3, -0.46666667 | 7 / 3 / 20 |
| 15 − 18 | trap_visits | 68.333333 | 11.244411 | 64.265833, 72.201667 | 30 / 0 / 0 |
| 16 − 18 | goals | 39.7 | 3.007462 | 38.633333, 40.766667 | 30 / 0 / 0 |
| 16 − 18 | trap_visits | 50.7 | 10.208685 | 46.999167, 54.133333 | 30 / 0 / 0 |
| 17 − 18 | goals | 39.133333 | 2.921187 | 38.066667, 40.166667 | 30 / 0 / 0 |
| 17 − 18 | trap_visits | 54.366667 | 12.220625 | 49.999167, 58.834167 | 30 / 0 / 0 |
| 19 − 18 | goals | -304.23333 | 2.6219673 | -305.13333, -303.33333 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | 8038.8333 | 1119.613 | 7644.0008, 8427.455 | 30 / 0 / 0 |
| 20 − 18 | goals | -304.13333 | 2.6617771 | -305.06667, -303.23333 | 0 / 0 / 30 |
| 20 − 18 | trap_visits | 4091.0333 | 116.23237 | 4050.0958, 4131.24 | 30 / 0 / 0 |
| 21 − 18 | goals | -2.6 | 4.0734633 | -3.9666667, -1.0666667 | 5 / 2 / 23 |
| 21 − 18 | trap_visits | 107.6 | 22.70136 | 98.7, 114.735 | 30 / 0 / 0 |
| 22 − 18 | goals | 21.466667 | 11.288485 | 17.933333, 26.034167 | 30 / 0 / 0 |
| 22 − 18 | trap_visits | 140.86667 | 29.739946 | 129.76667, 150.60083 | 30 / 0 / 0 |
| 23 − 18 | goals | 19.566667 | 9.2052584 | 16.866667, 23.3 | 30 / 0 / 0 |
| 23 − 18 | trap_visits | 153.53333 | 28.151969 | 143.1325, 162.50167 | 30 / 0 / 0 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 25 − 18 | goals | -304.23333 | 2.6219673 | -305.13333, -303.33333 | 0 / 0 / 30 |
| 25 − 18 | trap_visits | 6972.2 | 2196.6329 | 6162.97, 7696.9075 | 30 / 0 / 0 |
| 26 − 18 | goals | -304.23333 | 2.6219673 | -305.13333, -303.33333 | 0 / 0 / 30 |
| 26 − 18 | trap_visits | 7674.5333 | 2774.9223 | 6622.2717, 8601.3567 | 30 / 0 / 0 |
| 27 − 18 | goals | -16.966667 | 5.3529453 | -19.000833, -15.2 | 0 / 0 / 30 |
| 27 − 18 | trap_visits | 263.66667 | 104.72668 | 225.96667, 299.3675 | 30 / 0 / 0 |
| 28 − 18 | goals | -0.36666667 | 7.3507369 | -3.1, 1.9008333 | 19 / 1 / 10 |
| 28 − 18 | trap_visits | 356.9 | 163.51597 | 297.09583, 412.9725 | 30 / 0 / 0 |
| 29 − 18 | goals | -2.0333333 | 8.5318201 | -5.2341667, 0.6 | 17 / 3 / 10 |
| 29 − 18 | trap_visits | 381.03333 | 169.13869 | 320.35667, 438.04667 | 30 / 0 / 0 |

## d8

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 1 | naive_dense / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 2 | fixed_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 3 | blind_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 4 | naive_decay_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 5 | adaptive_dyn_pbrs / q_learning / 0.25 / 250 / 0.5 / 0 | E1 |
| 6 | sparse / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 7 | naive_dense / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 8 | fixed_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 9 | blind_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 10 | naive_decay_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1 |
| 11 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E1, E4_sensitivity |
| 12 | sparse / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 13 | naive_dense / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 14 | fixed_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 15 | blind_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 16 | naive_decay_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 17 | adaptive_dyn_pbrs / q_learning / 0.75 / 250 / 0.5 / 0 | E1 |
| 18 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism, E3_algorithm |
| 19 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism, E3_algorithm |
| 20 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism, E3_algorithm |
| 21 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism |
| 22 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E1, E3_mechanism, E3_algorithm, E4_sensitivity |
| 24 | sparse / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 25 | naive_dense / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 26 | fixed_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 27 | blind_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 28 | naive_decay_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 29 | adaptive_dyn_pbrs / q_learning / 2 / 250 / 0.5 / 0 | E1 |
| 30 | sparse / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 31 | naive_dense / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 32 | fixed_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 33 | adaptive_dyn_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 34 | sparse / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 35 | naive_dense / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 36 | fixed_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 37 | adaptive_dyn_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 38 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.25 / 0 | E4_sensitivity |
| 39 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.5 / 0 | E4_sensitivity |
| 40 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.9 / 0 | E4_sensitivity |
| 41 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.25 / 0 | E4_sensitivity |
| 42 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.9 / 0 | E4_sensitivity |
| 43 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.25 / 0 | E4_sensitivity |
| 44 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.5 / 0 | E4_sensitivity |
| 45 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.9 / 0 | E4_sensitivity |
| 46 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.25 / 0 | E4_sensitivity |
| 47 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.5 / 0 | E4_sensitivity |
| 48 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.9 / 0 | E4_sensitivity |
| 49 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.25 / 0 | E4_sensitivity |
| 50 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.9 / 0 | E4_sensitivity |
| 51 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.25 / 0 | E4_sensitivity |
| 52 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.5 / 0 | E4_sensitivity |
| 53 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.9 / 0 | E4_sensitivity |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 0 | truncations | 30 | 1.6666667 | 0.60647843 | 1.4666667 | 1.9 |
| 0 | shaped_return | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 30 | 4726.6667 | 141.25871 | 4676.6667 | 4776.6667 |
| 0 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | trap_visits | 30 | 672.83333 | 6.0176942 | 670.76667 | 674.93333 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 293.96667 | 2.8945053 | 293 | 295.03333 |
| 1 | truncations | 30 | 1.4333333 | 0.50400693 | 1.2666667 | 1.6 |
| 1 | shaped_return | 30 | 378.41494 | 2.8846569 | 377.4653 | 379.4749 |
| 1 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 30 | 4906.6667 | 125.76204 | 4863.3333 | 4950 |
| 1 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 1 | trap_visits | 30 | 920.8 | 9.8204572 | 917.36583 | 924.23333 |
| 1 | residual_max | 30 | 0.15952803 | 0.0019665706 | 0.15887803 | 0.16023195 |
| 1 | local_defect_sum | 30 | 29.296125 | 0.1611801 | 29.237124 | 29.350543 |
| 1 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 30 | 247.96667 | 9.2828479 | 244.56667 | 251.13417 |
| 2 | goals | 30 | 343.46667 | 2.1452969 | 342.73333 | 344.2 |
| 2 | truncations | 30 | 2.5 | 0.50854763 | 2.3333333 | 2.7 |
| 2 | shaped_return | 30 | 400.92352 | 2.2588024 | 400.16265 | 401.70067 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 30 | 3793.3333 | 98.026504 | 3756.6667 | 3826.6667 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 690.63333 | 6.244906 | 688.43333 | 692.80083 |
| 2 | residual_max | 30 | 4.8485461e-17 | 1.3157951e-17 | 4.4066665e-17 | 5.3185886e-17 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 30 | 17.8 | 8.6995838 | 14.733333 | 20.7 |
| 3 | goals | 30 | 306.83333 | 3.2598216 | 305.73333 | 307.96667 |
| 3 | truncations | 30 | 1.2 | 0.4068381 | 1.0666667 | 1.3341667 |
| 3 | shaped_return | 30 | 308.18286 | 3.2646814 | 307.08274 | 309.32214 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 30 | 4740 | 106.99662 | 4703.25 | 4776.6667 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | trap_visits | 30 | 669.03333 | 8.6601877 | 665.8 | 672 |
| 3 | residual_max | 30 | 3.0307385e-17 | 1.6083474e-17 | 2.4594558e-17 | 3.5969898e-17 |
| 3 | local_defect_sum | 30 | -5.2933824e-17 | 5.3483827e-17 | -7.1362001e-17 | -3.3765499e-17 |
| 3 | beta_final | 30 | 2.2737368e-13 | 5.1350188e-29 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 30 | 448.7 | 89.488643 | 419.86417 | 484.77083 |
| 3 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 30 | -3.8 | 10.962003 | -7.9666667 | -0.16583333 |
| 4 | goals | 30 | 320.83333 | 5.2985576 | 318.9 | 322.7 |
| 4 | truncations | 30 | 1.3666667 | 0.49013252 | 1.2 | 1.5666667 |
| 4 | shaped_return | 30 | 344.67905 | 11.805873 | 340.30368 | 348.81775 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 30 | 4383.3333 | 155.54871 | 4333.3333 | 4443.3333 |
| 4 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | trap_visits | 30 | 677.83333 | 8.8242743 | 674.83333 | 681.06667 |
| 4 | residual_max | 30 | 8.9342317e-08 | 3.0797823e-08 | 7.8378216e-08 | 9.9737492e-08 |
| 4 | local_defect_sum | 30 | -0.036911458 | 0.014305414 | -0.042059766 | -0.031765625 |
| 4 | beta_final | 30 | 0.10208333 | 0.030633282 | 0.089583333 | 0.1125 |
| 4 | early_decays | 30 | 1.2333333 | 0.43018307 | 1.1 | 1.4 |
| 4 | total_decays | 30 | 1.3666667 | 0.49013252 | 1.2 | 1.5666667 |
| 4 | excess_trap_vs_sparse | 30 | 5 | 9.591663 | 1.5658333 | 8.5 |
| 5 | goals | 30 | 319.83333 | 6.0004789 | 317.76583 | 321.86667 |
| 5 | truncations | 30 | 1.4333333 | 0.50400693 | 1.2666667 | 1.6333333 |
| 5 | shaped_return | 30 | 342.77259 | 12.751705 | 338.06927 | 347.07889 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 30 | 4393.3333 | 161.74338 | 4336.5833 | 4450 |
| 5 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | trap_visits | 30 | 679.26667 | 6.5491949 | 676.86583 | 681.4 |
| 5 | residual_max | 30 | 2.6985636e-17 | 9.8230549e-18 | 2.370749e-17 | 3.0543408e-17 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.097916667 | 0.031500433 | 0.085416667 | 0.10833333 |
| 5 | early_decays | 30 | 1.3666667 | 0.49013252 | 1.2 | 1.5666667 |
| 5 | total_decays | 30 | 1.4333333 | 0.50400693 | 1.2666667 | 1.6333333 |
| 5 | excess_trap_vs_sparse | 30 | 6.4333333 | 8.8733749 | 3.3666667 | 9.4333333 |
| 6 | goals | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 6 | truncations | 30 | 1.6666667 | 0.60647843 | 1.4666667 | 1.9 |
| 6 | shaped_return | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 30 | 4726.6667 | 141.25871 | 4676.6667 | 4776.6667 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 672.83333 | 6.0176942 | 670.76667 | 674.93333 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 6.4 | 1.3025175 | 5.9333333 | 6.8666667 |
| 7 | truncations | 30 | 35.766667 | 1.0726485 | 35.4 | 36.133333 |
| 7 | shaped_return | 30 | 221.17158 | 1.0970483 | 220.78345 | 221.56384 |
| 7 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | greedy_path_success_only | 0 | — | — | — | — |
| 7 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 7 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | trap_visits | 30 | 8419.3 | 43.353519 | 8404.0317 | 8434.7342 |
| 7 | residual_max | 30 | 0.34874309 | 7.4219069e-06 | 0.34874017 | 0.34874536 |
| 7 | local_defect_sum | 30 | 177.79483 | 0.92641735 | 177.45949 | 178.12812 |
| 7 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 30 | 7746.4667 | 44.852812 | 7730.7608 | 7762.3375 |
| 8 | goals | 30 | 322.73333 | 4.4639038 | 321.16667 | 324.26667 |
| 8 | truncations | 30 | 7.3666667 | 0.80871688 | 7.0666667 | 7.6333333 |
| 8 | shaped_return | 30 | 432.96754 | 4.9306578 | 431.24989 | 434.66313 |
| 8 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 30 | 3683.3333 | 105.31835 | 3646.6667 | 3720 |
| 8 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 8 | trap_visits | 30 | 938.96667 | 15.676654 | 933.39917 | 944.33417 |
| 8 | residual_max | 30 | 1.2148181e-16 | 3.6158305e-17 | 1.0925963e-16 | 1.3426531e-16 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 30 | 266.13333 | 16.645872 | 260.19917 | 271.80083 |
| 9 | goals | 30 | 305.83333 | 3.4046959 | 304.63333 | 307.03333 |
| 9 | truncations | 30 | 1.9666667 | 0.18257419 | 1.9 | 2 |
| 9 | shaped_return | 30 | 308.27221 | 3.4120189 | 307.07551 | 309.47781 |
| 9 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 30 | 4743.3333 | 89.763418 | 4713.3333 | 4773.3333 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | trap_visits | 30 | 676.93333 | 8.1025042 | 674 | 679.83417 |
| 9 | residual_max | 30 | 5.3495683e-17 | 3.0155315e-17 | 4.3780469e-17 | 6.5598431e-17 |
| 9 | local_defect_sum | 30 | -9.2876641e-17 | 1.1480014e-16 | -1.3256734e-16 | -5.0908906e-17 |
| 9 | beta_final | 30 | 4.5474735e-13 | 1.0270038e-28 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 30 | 651.8 | 46.516145 | 635.06583 | 667.43333 |
| 9 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 30 | 4.1 | 9.4699161 | 0.53333333 | 7.5666667 |
| 10 | goals | 30 | 323.76667 | 2.0457413 | 323.03333 | 324.46667 |
| 10 | truncations | 30 | 2 | 0 | 2 | 2 |
| 10 | shaped_return | 30 | 353.53495 | 2.1068191 | 352.79866 | 354.26861 |
| 10 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 30 | 4290 | 99.481414 | 4253.3333 | 4326.6667 |
| 10 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | trap_visits | 30 | 691.6 | 7.0837356 | 689.1 | 694.2 |
| 10 | residual_max | 30 | 1.4047534e-07 | 4.4120949e-08 | 1.247421e-07 | 1.5564668e-07 |
| 10 | local_defect_sum | 30 | -0.07778125 | 0.021681619 | -0.085307031 | -0.0700625 |
| 10 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 10 | early_decays | 30 | 2 | 0 | 2 | 2 |
| 10 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 10 | excess_trap_vs_sparse | 30 | 18.766667 | 8.3776523 | 15.8325 | 21.534167 |
| 11 | goals | 30 | 323.46667 | 4.1831627 | 321.8 | 324.76667 |
| 11 | truncations | 30 | 2.0333333 | 0.18257419 | 2 | 2.1 |
| 11 | shaped_return | 30 | 352.88173 | 6.40447 | 350.10526 | 354.65405 |
| 11 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 30 | 4306.6667 | 157.42176 | 4253.25 | 4360 |
| 11 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 11 | trap_visits | 30 | 692.13333 | 7.3565984 | 689.43333 | 694.63333 |
| 11 | residual_max | 30 | 6.3857564e-17 | 4.5499975e-17 | 4.8275644e-17 | 7.9558344e-17 |
| 11 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 30 | 0.12291667 | 0.011410887 | 0.11875 | 0.125 |
| 11 | early_decays | 30 | 1.9666667 | 0.31984191 | 1.8666667 | 2.0666667 |
| 11 | total_decays | 30 | 2.0333333 | 0.18257419 | 2 | 2.1 |
| 11 | excess_trap_vs_sparse | 30 | 19.3 | 7.9574298 | 16.465833 | 22.066667 |
| 12 | goals | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 12 | truncations | 30 | 1.6666667 | 0.60647843 | 1.4666667 | 1.9 |
| 12 | shaped_return | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 12 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 30 | 4726.6667 | 141.25871 | 4676.6667 | 4776.6667 |
| 12 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 12 | trap_visits | 30 | 672.83333 | 6.0176942 | 670.76667 | 674.93333 |
| 12 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 13 | goals | 30 | 0 | 0 | 0 | 0 |
| 13 | truncations | 30 | 40 | 0 | 40 | 40 |
| 13 | shaped_return | 30 | 326.39331 | 8.3538143 | 323.41177 | 329.23727 |
| 13 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 13 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | trap_visits | 30 | 8180.1667 | 1563.3983 | 7611.0842 | 8699.9025 |
| 13 | residual_max | 30 | 0.52311386 | 1.3046724e-05 | 0.52310871 | 0.5231181 |
| 13 | local_defect_sum | 30 | 275.59412 | 16.070059 | 269.86475 | 281.08352 |
| 13 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 30 | 7507.3333 | 1564.3122 | 6936.0775 | 8026.9058 |
| 14 | goals | 30 | 175.3 | 30.295271 | 164.865 | 185.735 |
| 14 | truncations | 30 | 20.833333 | 3.4449697 | 19.633333 | 22.033333 |
| 14 | shaped_return | 30 | 310.98425 | 35.206348 | 298.87886 | 323.13268 |
| 14 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 14 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 14 | threshold_restricted | 30 | 6793.3333 | 624.73903 | 6579.9167 | 7006.6667 |
| 14 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 14 | trap_visits | 30 | 1810.5333 | 128.47185 | 1766.1267 | 1854.7017 |
| 14 | residual_max | 30 | 4.8496218e-16 | 6.4085373e-17 | 4.6411989e-16 | 5.0794765e-16 |
| 14 | local_defect_sum | 30 | 1.2608618e-13 | 8.1247498e-16 | 1.2580606e-13 | 1.2637093e-13 |
| 14 | beta_final | 30 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 30 | 1137.7 | 129.41757 | 1092.7975 | 1182.3708 |
| 15 | goals | 30 | 306.56667 | 3.3392476 | 305.43333 | 307.83333 |
| 15 | truncations | 30 | 1.9666667 | 0.18257419 | 1.9 | 2 |
| 15 | shaped_return | 30 | 310.01747 | 3.3610623 | 308.89647 | 311.28527 |
| 15 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 30 | 4703.3333 | 112.90317 | 4663.3333 | 4743.3333 |
| 15 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | trap_visits | 30 | 685.56667 | 7.8769998 | 682.7 | 688.36667 |
| 15 | residual_max | 30 | 1.1515885e-16 | 4.4738347e-17 | 1.0009886e-16 | 1.3172717e-16 |
| 15 | local_defect_sum | 30 | -5.926463e-17 | 1.5810572e-16 | -1.1352351e-16 | -4.0525425e-18 |
| 15 | beta_final | 30 | 6.8212103e-13 | 2.0540075e-28 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 30 | 643.2 | 82.79905 | 610.79 | 665.1 |
| 15 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 30 | 12.733333 | 10.126556 | 8.9991667 | 16.266667 |
| 16 | goals | 30 | 329.53333 | 7.2906806 | 326.83333 | 331.8 |
| 16 | truncations | 30 | 2.1666667 | 0.37904902 | 2.0333333 | 2.3 |
| 16 | shaped_return | 30 | 370.59254 | 15.019191 | 365.09595 | 375.37669 |
| 16 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 30 | 4170 | 155.69643 | 4116.6667 | 4223.3333 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | trap_visits | 30 | 714.3 | 5.6455659 | 712.2 | 716.36667 |
| 16 | residual_max | 30 | 1.7109896e-07 | 4.3382818e-08 | 1.5508478e-07 | 1.862703e-07 |
| 16 | local_defect_sum | 30 | -0.10123437 | 0.030917101 | -0.11177715 | -0.090546875 |
| 16 | beta_final | 30 | 0.171875 | 0.035535846 | 0.159375 | 0.184375 |
| 16 | early_decays | 30 | 2.1333333 | 0.43417249 | 2 | 2.3 |
| 16 | total_decays | 30 | 2.1666667 | 0.37904902 | 2.0333333 | 2.3 |
| 16 | excess_trap_vs_sparse | 30 | 41.466667 | 7.3472178 | 38.833333 | 44.066667 |
| 17 | goals | 30 | 326.4 | 8.2570764 | 323.36667 | 329.1 |
| 17 | truncations | 30 | 2.3333333 | 0.4794633 | 2.1666667 | 2.5 |
| 17 | shaped_return | 30 | 364.06995 | 18.06529 | 357.51392 | 370.07831 |
| 17 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 30 | 4260 | 181.18385 | 4200 | 4326.6667 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | trap_visits | 30 | 716.36667 | 8.2857723 | 713.3325 | 719.3 |
| 17 | residual_max | 30 | 1.8852918e-16 | 6.8592574e-17 | 1.6421575e-16 | 2.1287085e-16 |
| 17 | local_defect_sum | 30 | 3.1204379e-14 | 7.4488518e-15 | 2.8592591e-14 | 3.3780051e-14 |
| 17 | beta_final | 30 | 0.15625 | 0.044949685 | 0.140625 | 0.171875 |
| 17 | early_decays | 30 | 2.3333333 | 0.4794633 | 2.1666667 | 2.5 |
| 17 | total_decays | 30 | 2.3333333 | 0.4794633 | 2.1666667 | 2.5 |
| 17 | excess_trap_vs_sparse | 30 | 43.533333 | 8.7206981 | 40.533333 | 46.5 |
| 18 | goals | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 18 | truncations | 30 | 1.6666667 | 0.60647843 | 1.4666667 | 1.9 |
| 18 | shaped_return | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 18 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 30 | 4726.6667 | 141.25871 | 4676.6667 | 4776.6667 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | trap_visits | 30 | 672.83333 | 6.0176942 | 670.76667 | 674.93333 |
| 18 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 19 | goals | 30 | 0 | 0 | 0 | 0 |
| 19 | truncations | 30 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 30 | 428.231 | 19.293491 | 421.27224 | 434.5943 |
| 19 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | trap_visits | 30 | 7622.6 | 2074.4974 | 6866.4233 | 8323.6383 |
| 19 | residual_max | 30 | 0.69670563 | 0.004201336 | 0.69516338 | 0.69748207 |
| 19 | local_defect_sum | 30 | 354.187 | 36.917742 | 341.00207 | 366.36771 |
| 19 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 30 | 6949.7667 | 2075.6396 | 6194.3525 | 7651.085 |
| 20 | goals | 30 | 0.33333333 | 0.60647843 | 0.13333333 | 0.56666667 |
| 20 | truncations | 30 | 39.666667 | 0.60647843 | 39.433333 | 39.866667 |
| 20 | shaped_return | 30 | 125.10283 | 1.2689513 | 124.68582 | 125.6022 |
| 20 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | trap_visits | 30 | 3047.7333 | 12.977257 | 3043.0325 | 3052.1342 |
| 20 | residual_max | 30 | 3.1288807e-16 | 6.3603944e-17 | 2.9083195e-16 | 3.3611945e-16 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 30 | 2374.9 | 14.874996 | 2369.6 | 2379.9008 |
| 21 | goals | 30 | 305.26667 | 2.8879456 | 304.26667 | 306.23333 |
| 21 | truncations | 30 | 2.1 | 0.30512858 | 2 | 2.2008333 |
| 21 | shaped_return | 30 | 309.63205 | 2.8925492 | 308.62133 | 310.60094 |
| 21 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 30 | 4773.3333 | 108.06554 | 4736.6667 | 4810 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | trap_visits | 30 | 700.43333 | 9.0579869 | 697.46667 | 703.83333 |
| 21 | residual_max | 30 | 1.1028132e-16 | 5.3564302e-17 | 9.3139493e-17 | 1.3001788e-16 |
| 21 | local_defect_sum | 30 | -2.4955753e-16 | 1.3957462e-16 | -2.9662386e-16 | -1.990608e-16 |
| 21 | beta_final | 30 | 9.094947e-13 | 2.0540075e-28 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 30 | 729.16667 | 57.262904 | 711.39833 | 750.87083 |
| 21 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 30 | 27.6 | 10.070784 | 23.999167 | 31 |
| 22 | goals | 30 | 320.3 | 4.0781165 | 319.1 | 322.06667 |
| 22 | truncations | 30 | 2.9666667 | 0.18257419 | 2.9 | 3 |
| 22 | shaped_return | 30 | 352.62639 | 8.8391565 | 350.48712 | 356.44334 |
| 22 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 30 | 4360 | 127.57689 | 4310 | 4406.6667 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | trap_visits | 30 | 738.23333 | 7.3328892 | 735.6 | 740.76667 |
| 22 | residual_max | 30 | 2.4049378e-07 | 5.5984375e-08 | 2.1968939e-07 | 2.5959843e-07 |
| 22 | local_defect_sum | 30 | -0.1745625 | 0.026580762 | -0.1840625 | -0.16545339 |
| 22 | beta_final | 30 | 0.12916667 | 0.022821773 | 0.125 | 0.1375 |
| 22 | early_decays | 30 | 2.9333333 | 0.25370813 | 2.8333333 | 3 |
| 22 | total_decays | 30 | 2.9666667 | 0.18257419 | 2.9 | 3 |
| 22 | excess_trap_vs_sparse | 30 | 65.4 | 8.704339 | 62.2 | 68.366667 |
| 23 | goals | 30 | 319.6 | 4.3358967 | 318.4 | 321.36667 |
| 23 | truncations | 30 | 2.9666667 | 0.18257419 | 2.9 | 3 |
| 23 | shaped_return | 30 | 352.09372 | 9.1393078 | 349.9524 | 355.72456 |
| 23 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 30 | 4380 | 115.66897 | 4336.6667 | 4420 |
| 23 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | trap_visits | 30 | 741.66667 | 8.3017793 | 738.83333 | 744.66667 |
| 23 | residual_max | 30 | 1.3268669e-16 | 5.8726749e-17 | 1.1354895e-16 | 1.5404059e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 0.12916667 | 0.022821773 | 0.125 | 0.1375 |
| 23 | early_decays | 30 | 2.9 | 0.30512858 | 2.7666667 | 3 |
| 23 | total_decays | 30 | 2.9666667 | 0.18257419 | 2.9 | 3 |
| 23 | excess_trap_vs_sparse | 30 | 68.833333 | 10.648242 | 65.133333 | 72.600833 |
| 24 | goals | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 24 | truncations | 30 | 1.6666667 | 0.60647843 | 1.4666667 | 1.9 |
| 24 | shaped_return | 30 | 304.33333 | 2.844636 | 303.26583 | 305.3 |
| 24 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 30 | 4726.6667 | 141.25871 | 4676.6667 | 4776.6667 |
| 24 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | trap_visits | 30 | 672.83333 | 6.0176942 | 670.76667 | 674.93333 |
| 24 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 25 | goals | 30 | 0 | 0 | 0 | 0 |
| 25 | truncations | 30 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 30 | 851.32483 | 42.864002 | 835.61923 | 865.23777 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 7460.7333 | 2080.3276 | 6711.7683 | 8148.3408 |
| 25 | residual_max | 30 | 1.3932325 | 0.0084340222 | 1.3899742 | 1.394966 |
| 25 | local_defect_sum | 30 | 698.56967 | 81.855842 | 668.61133 | 725.18968 |
| 25 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 30 | 6787.9 | 2081.6123 | 6038.1717 | 7476.585 |
| 26 | goals | 30 | 0 | 0 | 0 | 0 |
| 26 | truncations | 30 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 30 | 172.5985 | 3.8836898 | 171.30578 | 174.02674 |
| 26 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | trap_visits | 30 | 5602.6333 | 147.92507 | 5549.8275 | 5654.1 |
| 26 | residual_max | 30 | 6.2364457e-16 | 6.6803772e-17 | 5.9949425e-16 | 6.4701563e-16 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 30 | 4929.8 | 148.60951 | 4876.5208 | 4980.705 |
| 27 | goals | 30 | 300.13333 | 4.3686448 | 298.63333 | 301.83333 |
| 27 | truncations | 30 | 3.1 | 0.30512858 | 3 | 3.2333333 |
| 27 | shaped_return | 30 | 308.03603 | 3.8549061 | 306.75534 | 309.57719 |
| 27 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 30 | 4840 | 130.25175 | 4793.3333 | 4883.3333 |
| 27 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 27 | trap_visits | 30 | 758.56667 | 18.509426 | 751.26667 | 764.43333 |
| 27 | residual_max | 30 | 2.6747162e-16 | 1.3688727e-16 | 2.210325e-16 | 3.161236e-16 |
| 27 | local_defect_sum | 30 | -3.7174589e-16 | 3.4938131e-16 | -5.0042228e-16 | -2.5360984e-16 |
| 27 | beta_final | 30 | 1.8189894e-12 | 4.108015e-28 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 30 | 937.43333 | 119.94501 | 886.83167 | 973.56917 |
| 27 | total_decays | 30 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 30 | 85.733333 | 19.989537 | 78.133333 | 92.266667 |
| 28 | goals | 30 | 312.03333 | 6.7029758 | 309.73333 | 314.46667 |
| 28 | truncations | 30 | 3.9333333 | 0.25370813 | 3.8333333 | 4 |
| 28 | shaped_return | 30 | 348.7572 | 12.547621 | 344.98397 | 353.63447 |
| 28 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 30 | 4596.6667 | 171.16907 | 4533.3333 | 4653.3333 |
| 28 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | trap_visits | 30 | 837.4 | 31.2251 | 825.39917 | 847.1675 |
| 28 | residual_max | 30 | 3.5512166e-07 | 1.5225707e-07 | 3.1016955e-07 | 4.1367178e-07 |
| 28 | local_defect_sum | 30 | -0.29548958 | 0.054052357 | -0.31567708 | -0.27826589 |
| 28 | beta_final | 30 | 0.13333333 | 0.031713516 | 0.125 | 0.14583333 |
| 28 | early_decays | 30 | 3.8666667 | 0.43417249 | 3.7 | 4 |
| 28 | total_decays | 30 | 3.9333333 | 0.25370813 | 3.8333333 | 4 |
| 28 | excess_trap_vs_sparse | 30 | 164.56667 | 31.887392 | 152.16583 | 174.4675 |
| 29 | goals | 30 | 311.3 | 5.6333367 | 309.53333 | 313.63333 |
| 29 | truncations | 30 | 3.9666667 | 0.18257419 | 3.9 | 4 |
| 29 | shaped_return | 30 | 347.36736 | 9.6686395 | 344.9878 | 351.45256 |
| 29 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 30 | 4560 | 163.15848 | 4500 | 4613.3333 |
| 29 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 29 | trap_visits | 30 | 844.53333 | 31.713951 | 832.52917 | 854.56833 |
| 29 | residual_max | 30 | 1.9695458e-16 | 9.8498284e-17 | 1.6238051e-16 | 2.3040127e-16 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.12916667 | 0.022821773 | 0.125 | 0.1375 |
| 29 | early_decays | 30 | 3.9 | 0.4025779 | 3.7333333 | 4 |
| 29 | total_decays | 30 | 3.9666667 | 0.18257419 | 3.9 | 4 |
| 29 | excess_trap_vs_sparse | 30 | 171.7 | 32.531311 | 159.63167 | 181.76667 |
| 30 | goals | 30 | 298.73333 | 4.0080379 | 297.36667 | 300.1 |
| 30 | truncations | 30 | 1.8333333 | 0.74663998 | 1.5666667 | 2.1 |
| 30 | shaped_return | 30 | 298.73333 | 4.0080379 | 297.36667 | 300.1 |
| 30 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 30 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 30 | threshold_restricted | 30 | 5006.6667 | 176.03552 | 4943.3333 | 5070 |
| 30 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 30 | trap_visits | 30 | 699.36667 | 8.9036348 | 696.2 | 702.63333 |
| 30 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 30 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 30 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 30 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 30 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 31 | goals | 30 | 0 | 0 | 0 | 0 |
| 31 | truncations | 30 | 40 | 0 | 40 | 40 |
| 31 | shaped_return | 30 | 409.27792 | 31.013875 | 397.9025 | 420.05402 |
| 31 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 31 | greedy_path_success_only | 0 | — | — | — | — |
| 31 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 31 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 31 | trap_visits | 30 | 4918.5 | 4296.6664 | 3396.5508 | 6410.8083 |
| 31 | residual_max | 30 | 0.65564424 | 0.049358621 | 0.63692296 | 0.67281579 |
| 31 | local_defect_sum | 30 | 317.79917 | 59.509056 | 295.96017 | 338.49071 |
| 31 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 31 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 31 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 31 | excess_trap_vs_sparse | 30 | 4219.1333 | 4297.3361 | 2696.155 | 5713.2592 |
| 32 | goals | 30 | 0.33333333 | 0.54667227 | 0.16666667 | 0.53333333 |
| 32 | truncations | 30 | 39.666667 | 0.54667227 | 39.466667 | 39.833333 |
| 32 | shaped_return | 30 | 123.94808 | 1.0728776 | 123.56831 | 124.30983 |
| 32 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 32 | greedy_path_success_only | 0 | — | — | — | — |
| 32 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 32 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 32 | trap_visits | 30 | 3081.8667 | 14.026412 | 3077.0333 | 3087.1342 |
| 32 | residual_max | 30 | 3.1805211e-16 | 5.145809e-17 | 3.0023224e-16 | 3.3621505e-16 |
| 32 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 32 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 32 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 32 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 32 | excess_trap_vs_sparse | 30 | 2382.5 | 15.406559 | 2377.2325 | 2387.8342 |
| 33 | goals | 30 | 314.5 | 3.1595504 | 313.43333 | 315.66667 |
| 33 | truncations | 30 | 3 | 0 | 3 | 3 |
| 33 | shaped_return | 30 | 345.98843 | 3.3128511 | 344.87315 | 347.22128 |
| 33 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 33 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 33 | threshold_restricted | 30 | 4656.6667 | 135.65507 | 4610 | 4706.6667 |
| 33 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 33 | trap_visits | 30 | 762.66667 | 10.100643 | 759.33333 | 766.36667 |
| 33 | residual_max | 30 | 1.2640556e-16 | 5.7483509e-17 | 1.0578037e-16 | 1.4658801e-16 |
| 33 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 33 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 33 | early_decays | 30 | 2.9 | 0.4025779 | 2.7333333 | 3 |
| 33 | total_decays | 30 | 3 | 0 | 3 | 3 |
| 33 | excess_trap_vs_sparse | 30 | 63.3 | 12.07491 | 59.333333 | 67.600833 |
| 34 | goals | 30 | 300.23333 | 2.4869776 | 299.36667 | 301.10083 |
| 34 | truncations | 30 | 1.5333333 | 0.57134646 | 1.3333333 | 1.7333333 |
| 34 | shaped_return | 30 | 300.23333 | 2.4869776 | 299.36667 | 301.10083 |
| 34 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 34 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 34 | threshold_restricted | 30 | 4973.3333 | 133.73503 | 4930 | 5020 |
| 34 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 34 | trap_visits | 30 | 695.26667 | 7.8473951 | 692.56583 | 698.2 |
| 34 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 34 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 34 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 34 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 34 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 34 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 35 | goals | 30 | 0 | 0 | 0 | 0 |
| 35 | truncations | 30 | 40 | 0 | 40 | 40 |
| 35 | shaped_return | 30 | 405.78525 | 35.837686 | 392.68666 | 418.07737 |
| 35 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 35 | greedy_path_success_only | 0 | — | — | — | — |
| 35 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 35 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 35 | trap_visits | 30 | 4751.7667 | 4314.664 | 3203.155 | 6282.1733 |
| 35 | residual_max | 30 | 0.65191122 | 0.0517162 | 0.63266525 | 0.67019178 |
| 35 | local_defect_sum | 30 | 311.15383 | 68.620056 | 286.09345 | 334.70212 |
| 35 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 35 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 35 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 35 | excess_trap_vs_sparse | 30 | 4056.5 | 4314.7759 | 2507.6475 | 5587.5208 |
| 36 | goals | 30 | 0.033333333 | 0.18257419 | 0 | 0.1 |
| 36 | truncations | 30 | 39.966667 | 0.18257419 | 39.9 | 40 |
| 36 | shaped_return | 30 | 123.81833 | 1.1131292 | 123.44973 | 124.25971 |
| 36 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 36 | greedy_path_success_only | 0 | — | — | — | — |
| 36 | threshold_restricted | 30 | 10000 | 0 | 10000 | 10000 |
| 36 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 36 | trap_visits | 30 | 3077.1 | 17.887291 | 3070.1983 | 3082.7675 |
| 36 | residual_max | 30 | 3.1800437e-16 | 6.2619213e-17 | 2.9653037e-16 | 3.406953e-16 |
| 36 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 36 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 36 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 36 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 36 | excess_trap_vs_sparse | 30 | 2381.8333 | 18.747107 | 2374.8667 | 2388.1342 |
| 37 | goals | 30 | 317.83333 | 8.2381925 | 315.2 | 321.0675 |
| 37 | truncations | 30 | 2.8666667 | 0.3457459 | 2.7333333 | 2.9666667 |
| 37 | shaped_return | 30 | 353.01951 | 17.69074 | 347.54901 | 360.00157 |
| 37 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 37 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 37 | threshold_restricted | 30 | 4540 | 267.2981 | 4436.6667 | 4626.6667 |
| 37 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 37 | trap_visits | 30 | 761.8 | 7.7120595 | 759 | 764.53333 |
| 37 | residual_max | 30 | 1.3197956e-16 | 6.9217145e-17 | 1.0887316e-16 | 1.5616787e-16 |
| 37 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 37 | beta_final | 30 | 0.14166667 | 0.043218238 | 0.12916667 | 0.15833333 |
| 37 | early_decays | 30 | 2.7333333 | 0.63968383 | 2.4666667 | 2.9333333 |
| 37 | total_decays | 30 | 2.8666667 | 0.3457459 | 2.7333333 | 2.9666667 |
| 37 | excess_trap_vs_sparse | 30 | 66.533333 | 10.737409 | 62.633333 | 70.333333 |
| 38 | goals | 30 | 303.36667 | 2.2966743 | 302.53333 | 304.16667 |
| 38 | truncations | 30 | 1.6 | 0.49827288 | 1.4333333 | 1.7666667 |
| 38 | shaped_return | 30 | 303.5925 | 2.2916261 | 302.77226 | 304.39081 |
| 38 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 38 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 38 | threshold_restricted | 30 | 4786.6667 | 113.66416 | 4746.6667 | 4826.6667 |
| 38 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 38 | trap_visits | 30 | 678.33333 | 9.2599744 | 675.16667 | 681.63333 |
| 38 | residual_max | 30 | 3.7156481e-17 | 3.519993e-17 | 2.5137625e-17 | 5.0221076e-17 |
| 38 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 38 | beta_final | 30 | 6.2768787e-99 | 1.7746552e-98 | 5.2152921e-100 | 1.3845002e-98 |
| 38 | early_decays | 30 | 14.266667 | 6.8376913 | 12.1325 | 16.866667 |
| 38 | total_decays | 30 | 167.86667 | 4.4079343 | 166.3 | 169.4 |
| 38 | excess_trap_vs_sparse | 30 | 5.5 | 10.354909 | 1.8991667 | 9 |
| 39 | goals | 30 | 303.26667 | 2.8153928 | 302.2 | 304.23333 |
| 39 | truncations | 30 | 1.6333333 | 0.55605342 | 1.4333333 | 1.8333333 |
| 39 | shaped_return | 30 | 303.57006 | 2.8150619 | 302.50632 | 304.53535 |
| 39 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 39 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 39 | threshold_restricted | 30 | 4763.3333 | 96.430548 | 4726.6667 | 4796.6667 |
| 39 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 39 | trap_visits | 30 | 680.86667 | 9.4128794 | 677.53333 | 684.2 |
| 39 | residual_max | 30 | 4.8513266e-17 | 3.164156e-17 | 3.7814098e-17 | 5.9661975e-17 |
| 39 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 39 | beta_final | 30 | 1.3563019e-50 | 3.4514152e-50 | 3.8038381e-51 | 2.7636959e-50 |
| 39 | early_decays | 30 | 16.233333 | 5.685331 | 14.233333 | 18.201667 |
| 39 | total_decays | 30 | 168.63333 | 4.2869757 | 167.09917 | 170.13333 |
| 39 | excess_trap_vs_sparse | 30 | 8.0333333 | 11.360802 | 3.9991667 | 11.866667 |
| 40 | goals | 30 | 304.66667 | 3.6230425 | 303.4 | 305.93333 |
| 40 | truncations | 30 | 1.4 | 0.49827288 | 1.2333333 | 1.5666667 |
| 40 | shaped_return | 30 | 306.29094 | 3.6303749 | 305.02474 | 307.56254 |
| 40 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 40 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 40 | threshold_restricted | 30 | 4763.3333 | 106.61996 | 4723.3333 | 4800 |
| 40 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 40 | trap_visits | 30 | 680.93333 | 8.8119563 | 677.83333 | 684.06667 |
| 40 | residual_max | 30 | 5.8644673e-17 | 3.728136e-17 | 4.608657e-17 | 7.2579641e-17 |
| 40 | local_defect_sum | 30 | 9.6147476e-17 | 8.584855e-17 | 6.4662916e-17 | 1.2738436e-16 |
| 40 | beta_final | 30 | 1.1585605e-08 | 5.8209552e-09 | 9.5213183e-09 | 1.3743928e-08 |
| 40 | early_decays | 30 | 20.466667 | 4.0914826 | 19.033333 | 21.966667 |
| 40 | total_decays | 30 | 168.06667 | 5.0167535 | 166.33333 | 169.8675 |
| 40 | excess_trap_vs_sparse | 30 | 8.1 | 9.9493545 | 4.4325 | 11.4 |
| 41 | goals | 30 | 311.23333 | 7.7177955 | 308.7 | 314.00083 |
| 41 | truncations | 30 | 1.8 | 0.4068381 | 1.6658333 | 1.9333333 |
| 41 | shaped_return | 30 | 324.00285 | 16.096199 | 318.68781 | 329.98331 |
| 41 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 41 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 41 | threshold_restricted | 30 | 4563.3333 | 182.85727 | 4496.6667 | 4626.6667 |
| 41 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 41 | trap_visits | 30 | 693.2 | 6.0821956 | 691.13333 | 695.33333 |
| 41 | residual_max | 30 | 5.9959808e-17 | 4.6560603e-17 | 4.4602527e-17 | 7.5803676e-17 |
| 41 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 41 | beta_final | 30 | 0.05 | 0.038141072 | 0.0375 | 0.062578125 |
| 41 | early_decays | 30 | 1.6333333 | 0.49013252 | 1.4666667 | 1.8 |
| 41 | total_decays | 30 | 1.8 | 0.4068381 | 1.6658333 | 1.9333333 |
| 41 | excess_trap_vs_sparse | 30 | 20.366667 | 6.6513329 | 17.966667 | 22.733333 |
| 42 | goals | 30 | 347.93333 | 1.928611 | 347.26667 | 348.6 |
| 42 | truncations | 30 | 3.9 | 0.4025779 | 3.7333333 | 4.0333333 |
| 42 | shaped_return | 30 | 424.82205 | 3.95415 | 423.53489 | 426.2846 |
| 42 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 42 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 42 | threshold_restricted | 30 | 3493.3333 | 117.24814 | 3450 | 3533.3333 |
| 42 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 42 | trap_visits | 30 | 738.23333 | 10.434305 | 734.69917 | 741.93417 |
| 42 | residual_max | 30 | 2.0305335e-16 | 2.0427894e-17 | 1.9593115e-16 | 2.1039511e-16 |
| 42 | local_defect_sum | 30 | 6.563812e-14 | 4.7501993e-14 | 4.7698914e-14 | 8.1436307e-14 |
| 42 | beta_final | 30 | 0.3318165 | 0.014341863 | 0.327078 | 0.33777 |
| 42 | early_decays | 30 | 3.6666667 | 0.60647843 | 3.4333333 | 3.8666667 |
| 42 | total_decays | 30 | 3.9 | 0.4025779 | 3.7333333 | 4.0333333 |
| 42 | excess_trap_vs_sparse | 30 | 65.4 | 13.369033 | 60.866667 | 70.200833 |
| 43 | goals | 30 | 316.6 | 2.4996551 | 315.8325 | 317.53333 |
| 43 | truncations | 30 | 4.1 | 0.4025779 | 4 | 4.2666667 |
| 43 | shaped_return | 30 | 351.69131 | 16.166726 | 348.25647 | 357.95772 |
| 43 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 43 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 43 | threshold_restricted | 30 | 4426.6667 | 187.42048 | 4350 | 4486.6667 |
| 43 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 43 | trap_visits | 30 | 733.16667 | 38.163969 | 724.43333 | 748.66833 |
| 43 | residual_max | 30 | 9.7334135e-17 | 4.1814263e-17 | 8.3309428e-17 | 1.1247745e-16 |
| 43 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 43 | beta_final | 30 | 0.1375 | 0.06846532 | 0.125 | 0.1625 |
| 43 | early_decays | 30 | 0.93333333 | 0.25370813 | 0.83333333 | 1 |
| 43 | total_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 43 | excess_trap_vs_sparse | 30 | 60.333333 | 38.164195 | 51.433333 | 75.700833 |
| 44 | goals | 30 | 336.6 | 2.9780808 | 335.5 | 337.6 |
| 44 | truncations | 30 | 4.1 | 0.4025779 | 4 | 4.2666667 |
| 44 | shaped_return | 30 | 398.08513 | 7.6624699 | 396.10349 | 401.23184 |
| 44 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 44 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 44 | threshold_restricted | 30 | 3916.6667 | 153.31584 | 3860 | 3970 |
| 44 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 44 | trap_visits | 30 | 734.1 | 38.084615 | 725.26667 | 749.00083 |
| 44 | residual_max | 30 | 9.7747037e-17 | 4.2004283e-17 | 8.3672075e-17 | 1.1293843e-16 |
| 44 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 44 | beta_final | 30 | 0.25833333 | 0.045643546 | 0.25 | 0.275 |
| 44 | early_decays | 30 | 0.93333333 | 0.25370813 | 0.83333333 | 1 |
| 44 | total_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 44 | excess_trap_vs_sparse | 30 | 61.266667 | 38.314428 | 52.133333 | 76.4 |
| 45 | goals | 30 | 334.23333 | 4.0230657 | 332.86667 | 335.63333 |
| 45 | truncations | 30 | 6.1666667 | 0.91287093 | 5.8333333 | 6.4666667 |
| 45 | shaped_return | 30 | 435.82496 | 4.1082984 | 434.40287 | 437.30223 |
| 45 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 45 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 45 | threshold_restricted | 30 | 3463.3333 | 106.61996 | 3426.6667 | 3503.3333 |
| 45 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 45 | trap_visits | 30 | 861.86667 | 17.504154 | 856.26667 | 868.80083 |
| 45 | residual_max | 30 | 1.2579893e-16 | 3.8271883e-17 | 1.1160209e-16 | 1.3868023e-16 |
| 45 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 45 | beta_final | 30 | 0.45166667 | 0.0091287093 | 0.45 | 0.455 |
| 45 | early_decays | 30 | 0.93333333 | 0.25370813 | 0.83333333 | 1 |
| 45 | total_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 45 | excess_trap_vs_sparse | 30 | 189.03333 | 18.402555 | 183.09917 | 196.16667 |
| 46 | goals | 30 | 303.33333 | 2.8807726 | 302.33333 | 304.36667 |
| 46 | truncations | 30 | 1.5 | 0.57235147 | 1.3 | 1.7 |
| 46 | shaped_return | 30 | 303.77588 | 2.8681594 | 302.77926 | 304.80763 |
| 46 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 46 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 46 | threshold_restricted | 30 | 4800 | 101.70953 | 4763.3333 | 4836.6667 |
| 46 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 46 | trap_visits | 30 | 686.33333 | 8.3390785 | 683.56583 | 689.23333 |
| 46 | residual_max | 30 | 1.0942394e-16 | 7.0447117e-17 | 8.4366657e-17 | 1.3634944e-16 |
| 46 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 46 | beta_final | 30 | 1.6709973e-98 | 8.5303207e-98 | 4.6393824e-100 | 4.8345235e-98 |
| 46 | early_decays | 30 | 16.3 | 6.3525721 | 14.133333 | 18.7 |
| 46 | total_decays | 30 | 168.8 | 4.9993103 | 167.03333 | 170.63333 |
| 46 | excess_trap_vs_sparse | 30 | 13.5 | 9.3688773 | 10.1 | 16.733333 |
| 47 | goals | 30 | 303.2 | 3.1557282 | 302.03333 | 304.23333 |
| 47 | truncations | 30 | 1.6666667 | 0.711159 | 1.4333333 | 1.9333333 |
| 47 | shaped_return | 30 | 303.77486 | 3.1698111 | 302.6067 | 304.81296 |
| 47 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 47 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 47 | threshold_restricted | 30 | 4743.3333 | 110.4328 | 4703.3333 | 4783.3333 |
| 47 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 47 | trap_visits | 30 | 687.76667 | 8.7756848 | 684.56583 | 690.93333 |
| 47 | residual_max | 30 | 1.0439758e-16 | 6.8958826e-17 | 8.0333534e-17 | 1.2937707e-16 |
| 47 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 47 | beta_final | 30 | 6.2574799e-50 | 1.483349e-49 | 1.7455555e-50 | 1.2121404e-49 |
| 47 | early_decays | 30 | 17.6 | 5.0827633 | 15.933333 | 19.533333 |
| 47 | total_decays | 30 | 168.6 | 4.8180694 | 166.89917 | 170.3 |
| 47 | excess_trap_vs_sparse | 30 | 14.933333 | 8.9247171 | 11.7 | 18.033333 |
| 48 | goals | 30 | 302.66667 | 2.3390734 | 301.9 | 303.53333 |
| 48 | truncations | 30 | 2.0333333 | 0.18257419 | 2 | 2.1 |
| 48 | shaped_return | 30 | 305.50753 | 2.3314846 | 304.74634 | 306.36694 |
| 48 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 48 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 48 | threshold_restricted | 30 | 4780 | 115.66897 | 4736.6667 | 4820 |
| 48 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 48 | trap_visits | 30 | 701.03333 | 7.2705515 | 698.36667 | 703.43333 |
| 48 | residual_max | 30 | 1.5590407e-16 | 1.135857e-16 | 1.1707016e-16 | 1.9726186e-16 |
| 48 | local_defect_sum | 30 | 6.396103e-16 | 1.6409598e-16 | 5.8126371e-16 | 6.9586928e-16 |
| 48 | beta_final | 30 | 2.1074195e-08 | 1.2022729e-08 | 1.7494033e-08 | 2.5578731e-08 |
| 48 | early_decays | 30 | 25.2 | 1.3493293 | 24.733333 | 25.666667 |
| 48 | total_decays | 30 | 168.83333 | 4.4262799 | 167.36667 | 170.33333 |
| 48 | excess_trap_vs_sparse | 30 | 28.2 | 8.3517498 | 25.2 | 31.033333 |
| 49 | goals | 30 | 311.56667 | 2.9205967 | 310.56667 | 312.63333 |
| 49 | truncations | 30 | 2 | 0 | 2 | 2 |
| 49 | shaped_return | 30 | 328.15339 | 2.9705197 | 327.15344 | 329.22918 |
| 49 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 49 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 49 | threshold_restricted | 30 | 4583.3333 | 105.31835 | 4546.6667 | 4620 |
| 49 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 49 | trap_visits | 30 | 730.06667 | 8.3001177 | 727.13333 | 732.90083 |
| 49 | residual_max | 30 | 1.2270661e-16 | 6.3579192e-17 | 1.0268791e-16 | 1.4641998e-16 |
| 49 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 49 | beta_final | 30 | 0.0625 | 0 | 0.0625 | 0.0625 |
| 49 | early_decays | 30 | 1.9666667 | 0.18257419 | 1.9 | 2 |
| 49 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 49 | excess_trap_vs_sparse | 30 | 57.233333 | 10.549337 | 53.466667 | 60.966667 |
| 50 | goals | 30 | 320.93333 | 2.1803722 | 320.2 | 321.73333 |
| 50 | truncations | 30 | 7.6333333 | 0.49013252 | 7.4666667 | 7.8 |
| 50 | shaped_return | 30 | 424.83326 | 4.8056391 | 423.15361 | 426.61146 |
| 50 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 50 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 50 | threshold_restricted | 30 | 3816.6667 | 74.663998 | 3790 | 3843.3333 |
| 50 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 50 | trap_visits | 30 | 947.76667 | 22.083983 | 940.03333 | 955.53417 |
| 50 | residual_max | 30 | 3.459182e-16 | 5.7302378e-17 | 3.2469488e-16 | 3.6598222e-16 |
| 50 | local_defect_sum | 30 | -4.7627643e-14 | 3.6227834e-14 | -6.014404e-14 | -3.5223303e-14 |
| 50 | beta_final | 30 | 0.44800476 | 0.023442886 | 0.44003315 | 0.45597638 |
| 50 | early_decays | 30 | 6.9666667 | 1.4967398 | 6.4 | 7.4666667 |
| 50 | total_decays | 30 | 7.6333333 | 0.49013252 | 7.4666667 | 7.8 |
| 50 | excess_trap_vs_sparse | 30 | 274.93333 | 22.21204 | 267.13167 | 282.56833 |
| 51 | goals | 30 | 328.23333 | 1.8134238 | 327.63333 | 328.9 |
| 51 | truncations | 30 | 4.9 | 0.30512858 | 4.7666667 | 5 |
| 51 | shaped_return | 30 | 390.80738 | 2.0698644 | 390.09406 | 391.54808 |
| 51 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 51 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 51 | threshold_restricted | 30 | 4163.3333 | 112.90317 | 4123.25 | 4200 |
| 51 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 51 | trap_visits | 30 | 856.03333 | 9.625696 | 852.6325 | 859.53333 |
| 51 | residual_max | 30 | 1.8415121e-16 | 7.281793e-17 | 1.6014735e-16 | 2.0990983e-16 |
| 51 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 51 | beta_final | 30 | 0.25 | 0 | 0.25 | 0.25 |
| 51 | early_decays | 30 | 0.96666667 | 0.18257419 | 0.9 | 1 |
| 51 | total_decays | 30 | 1 | 0 | 1 | 1 |
| 51 | excess_trap_vs_sparse | 30 | 183.2 | 12.652927 | 178.66667 | 187.7 |
| 52 | goals | 30 | 315.8 | 2.2190399 | 315 | 316.5675 |
| 52 | truncations | 30 | 7.4333333 | 0.50400693 | 7.2666667 | 7.6 |
| 52 | shaped_return | 30 | 411.4164 | 22.8691 | 403.46201 | 419.35136 |
| 52 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 52 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 52 | threshold_restricted | 30 | 4100 | 290.06539 | 3996.6667 | 4203.3333 |
| 52 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 52 | trap_visits | 30 | 978.33333 | 89.802209 | 946.83083 | 1009.1758 |
| 52 | residual_max | 30 | 1.8785e-16 | 6.8708666e-17 | 1.6515849e-16 | 2.1256396e-16 |
| 52 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 52 | beta_final | 30 | 0.40833333 | 0.12253313 | 0.36666667 | 0.45 |
| 52 | early_decays | 30 | 1.3333333 | 0.54667227 | 1.1333333 | 1.5333333 |
| 52 | total_decays | 30 | 1.3666667 | 0.49013252 | 1.2 | 1.5333333 |
| 52 | excess_trap_vs_sparse | 30 | 305.5 | 91.847606 | 272.165 | 337.26667 |
| 53 | goals | 30 | 214.5 | 13.536031 | 209.86667 | 219.2 |
| 53 | truncations | 30 | 17.7 | 1.3429253 | 17.2 | 18.166667 |
| 53 | shaped_return | 30 | 349.99874 | 14.621125 | 344.93653 | 355.2265 |
| 53 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 53 | greedy_path_success_only | 30 | 20 | 0 | 20 | 20 |
| 53 | threshold_restricted | 30 | 5973.3333 | 274.09202 | 5876.6667 | 6066.6667 |
| 53 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 53 | trap_visits | 30 | 1548.1 | 82.075386 | 1520.3983 | 1576.7742 |
| 53 | residual_max | 30 | 4.9604752e-16 | 8.9742732e-17 | 4.6625528e-16 | 5.2720745e-16 |
| 53 | local_defect_sum | 30 | 9.1505507e-14 | 6.1522063e-14 | 6.8932366e-14 | 1.1167753e-13 |
| 53 | beta_final | 30 | 0.663633 | 0.028683727 | 0.654156 | 0.673353 |
| 53 | early_decays | 30 | 3.5 | 1.0747895 | 3.1 | 3.8666667 |
| 53 | total_decays | 30 | 3.9 | 0.4025779 | 3.7666667 | 4.0333333 |
| 53 | excess_trap_vs_sparse | 30 | 875.26667 | 82.285011 | 847.43 | 904.535 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 1 − 18 | goals | -10.366667 | 3.4188457 | -11.566667, -9.1 | 0 / 0 / 30 |
| 1 − 18 | trap_visits | 247.96667 | 9.2828479 | 244.56667, 251.13417 | 30 / 0 / 0 |
| 2 − 18 | goals | 39.133333 | 3.277229 | 38.033333, 40.366667 | 30 / 0 / 0 |
| 2 − 18 | trap_visits | 17.8 | 8.6995838 | 14.733333, 20.7 | 30 / 0 / 0 |
| 3 − 18 | goals | 2.5 | 4.4158804 | 1.0325, 4.1666667 | 22 / 0 / 8 |
| 3 − 18 | trap_visits | -3.8 | 10.962003 | -7.9666667, -0.16583333 | 10 / 2 / 18 |
| 4 − 18 | goals | 16.5 | 5.6735928 | 14.433333, 18.434167 | 30 / 0 / 0 |
| 4 − 18 | trap_visits | 5 | 9.591663 | 1.5658333, 8.5 | 21 / 2 / 7 |
| 5 − 18 | goals | 15.5 | 6.595453 | 13.166667, 17.8675 | 30 / 0 / 0 |
| 5 − 18 | trap_visits | 6.4333333 | 8.8733749 | 3.3666667, 9.4333333 | 22 / 1 / 7 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 18 | goals | -297.93333 | 3.1286588 | -299, -296.8 | 0 / 0 / 30 |
| 7 − 18 | trap_visits | 7746.4667 | 44.852812 | 7730.7608, 7762.3375 | 30 / 0 / 0 |
| 8 − 18 | goals | 18.4 | 4.7749346 | 16.8, 20.0675 | 30 / 0 / 0 |
| 8 − 18 | trap_visits | 266.13333 | 16.645872 | 260.19917, 271.80083 | 30 / 0 / 0 |
| 9 − 18 | goals | 1.5 | 4.0577724 | 0.16666667, 3 | 17 / 2 / 11 |
| 9 − 18 | trap_visits | 4.1 | 9.4699161 | 0.53333333, 7.5666667 | 18 / 1 / 11 |
| 10 − 18 | goals | 19.433333 | 3.390487 | 18.265833, 20.634167 | 30 / 0 / 0 |
| 10 − 18 | trap_visits | 18.766667 | 8.3776523 | 15.8325, 21.534167 | 29 / 0 / 1 |
| 11 − 18 | goals | 19.133333 | 4.3449006 | 17.466667, 20.666667 | 30 / 0 / 0 |
| 11 − 18 | trap_visits | 19.3 | 7.9574298 | 16.465833, 22.066667 | 30 / 0 / 0 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 13 − 18 | goals | -304.33333 | 2.844636 | -305.3, -303.26583 | 0 / 0 / 30 |
| 13 − 18 | trap_visits | 7507.3333 | 1564.3122 | 6936.0775, 8026.9058 | 30 / 0 / 0 |
| 14 − 18 | goals | -129.03333 | 31.160854 | -140.03583, -118.23333 | 0 / 0 / 30 |
| 14 − 18 | trap_visits | 1137.7 | 129.41757 | 1092.7975, 1182.3708 | 30 / 0 / 0 |
| 15 − 18 | goals | 2.2333333 | 3.8835048 | 0.96666667, 3.7666667 | 19 / 7 / 4 |
| 15 − 18 | trap_visits | 12.733333 | 10.126556 | 8.9991667, 16.266667 | 24 / 1 / 5 |
| 16 − 18 | goals | 25.2 | 8.0746517 | 22.3, 27.800833 | 30 / 0 / 0 |
| 16 − 18 | trap_visits | 41.466667 | 7.3472178 | 38.833333, 44.066667 | 30 / 0 / 0 |
| 17 − 18 | goals | 22.066667 | 7.9391363 | 19.1, 24.6675 | 30 / 0 / 0 |
| 17 − 18 | trap_visits | 43.533333 | 8.7206981 | 40.533333, 46.5 | 30 / 0 / 0 |
| 18 − 23 | goals | -15.266667 | 4.8985102 | -17.100833, -13.733333 | 0 / 0 / 30 |
| 18 − 23 | trap_visits | -68.833333 | 10.648242 | -72.600833, -65.133333 | 0 / 0 / 30 |
| 19 − 18 | goals | -304.33333 | 2.844636 | -305.3, -303.26583 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | 6949.7667 | 2075.6396 | 6194.3525, 7651.085 | 30 / 0 / 0 |
| 19 − 23 | goals | -319.6 | 4.3358967 | -321.36667, -318.4 | 0 / 0 / 30 |
| 19 − 23 | trap_visits | 6880.9333 | 2075.7411 | 6124.3683, 7582.5092 | 30 / 0 / 0 |
| 20 − 18 | goals | -304 | 2.9594967 | -305.03333, -302.9 | 0 / 0 / 30 |
| 20 − 18 | trap_visits | 2374.9 | 14.874996 | 2369.6, 2379.9008 | 30 / 0 / 0 |
| 20 − 23 | goals | -319.26667 | 4.4484273 | -321.06667, -318 | 0 / 0 / 30 |
| 20 − 23 | trap_visits | 2306.0667 | 14.904138 | 2300.6333, 2311.2333 | 30 / 0 / 0 |
| 21 − 18 | goals | 0.93333333 | 4.0593301 | -0.46666667, 2.3666667 | 17 / 2 / 11 |
| 21 − 18 | trap_visits | 27.6 | 10.070784 | 23.999167, 31 | 30 / 0 / 0 |
| 21 − 23 | goals | -14.333333 | 4.6038465 | -16.134167, -12.933333 | 0 / 0 / 30 |
| 21 − 23 | trap_visits | -41.233333 | 11.485173 | -45.266667, -37.0325 | 0 / 0 / 30 |
| 22 − 18 | goals | 15.966667 | 4.3902976 | 14.533333, 17.733333 | 30 / 0 / 0 |
| 22 − 18 | trap_visits | 65.4 | 8.704339 | 62.2, 68.366667 | 30 / 0 / 0 |
| 22 − 23 | goals | 0.7 | 5.4339292 | -1.2, 2.7666667 | 19 / 4 / 7 |
| 22 − 23 | trap_visits | -3.4333333 | 10.434305 | -7.2008333, -0.066666667 | 12 / 2 / 16 |
| 23 − 18 | goals | 15.266667 | 4.8985102 | 13.733333, 17.100833 | 30 / 0 / 0 |
| 23 − 18 | trap_visits | 68.833333 | 10.648242 | 65.133333, 72.600833 | 30 / 0 / 0 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 25 − 18 | goals | -304.33333 | 2.844636 | -305.3, -303.26583 | 0 / 0 / 30 |
| 25 − 18 | trap_visits | 6787.9 | 2081.6123 | 6038.1717, 7476.585 | 30 / 0 / 0 |
| 26 − 18 | goals | -304.33333 | 2.844636 | -305.3, -303.26583 | 0 / 0 / 30 |
| 26 − 18 | trap_visits | 4929.8 | 148.60951 | 4876.5208, 4980.705 | 30 / 0 / 0 |
| 27 − 18 | goals | -4.2 | 5.0746157 | -5.9333333, -2.2666667 | 3 / 2 / 25 |
| 27 − 18 | trap_visits | 85.733333 | 19.989537 | 78.133333, 92.266667 | 30 / 0 / 0 |
| 28 − 18 | goals | 7.7 | 7.0473766 | 5.3666667, 10.2675 | 26 / 2 / 2 |
| 28 − 18 | trap_visits | 164.56667 | 31.887392 | 152.16583, 174.4675 | 30 / 0 / 0 |
| 29 − 18 | goals | 6.9666667 | 5.3850581 | 5.2666667, 9.2008333 | 27 / 1 / 2 |
| 29 − 18 | trap_visits | 171.7 | 32.531311 | 159.63167, 181.76667 | 30 / 0 / 0 |
| 30 − 18 | goals | -5.6 | 4.1820635 | -7.0333333, -4.0991667 | 3 / 1 / 26 |
| 30 − 18 | trap_visits | 26.533333 | 9.67661 | 23.166667, 30.034167 | 30 / 0 / 0 |
| 31 − 19 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 31 − 19 | trap_visits | -2704.1 | 2814.7171 | -3712.7775, -1716.3267 | 8 / 2 / 20 |
| 31 − 30 | goals | -298.73333 | 4.0080379 | -300.1, -297.36667 | 0 / 0 / 30 |
| 31 − 30 | trap_visits | 4219.1333 | 4297.3361 | 2696.155, 5713.2592 | 20 / 0 / 10 |
| 32 − 20 | goals | 0 | 0.74278135 | -0.3, 0.23333333 | 7 / 17 / 6 |
| 32 − 20 | trap_visits | 34.133333 | 15.397567 | 29.0325, 39.866667 | 30 / 0 / 0 |
| 32 − 30 | goals | -298.4 | 4.1071846 | -299.8, -296.96667 | 0 / 0 / 30 |
| 32 − 30 | trap_visits | 2382.5 | 15.406559 | 2377.2325, 2387.8342 | 30 / 0 / 0 |
| 33 − 23 | goals | -5.1 | 4.6412691 | -6.8666667, -3.6666667 | 1 / 1 / 28 |
| 33 − 23 | trap_visits | 21 | 12.974777 | 16.566667, 25.535 | 28 / 0 / 2 |
| 33 − 30 | goals | 15.766667 | 4.3046353 | 14.266667, 17.334167 | 30 / 0 / 0 |
| 33 − 30 | trap_visits | 63.3 | 12.07491 | 59.333333, 67.600833 | 30 / 0 / 0 |
| 34 − 18 | goals | -4.1 | 3.4476379 | -5.3, -2.8 | 2 / 3 / 25 |
| 34 − 18 | trap_visits | 22.433333 | 8.9968705 | 19.166667, 25.700833 | 29 / 0 / 1 |
| 35 − 19 | goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 35 − 19 | trap_visits | -2870.8333 | 2810.4766 | -3877.4808, -1889.9958 | 3 / 1 / 26 |
| 35 − 34 | goals | -300.23333 | 2.4869776 | -301.10083, -299.36667 | 0 / 0 / 30 |
| 35 − 34 | trap_visits | 4056.5 | 4314.7759 | 2507.6475, 5587.5208 | 17 / 0 / 13 |
| 36 − 20 | goals | -0.3 | 0.53498308 | -0.5, -0.13333333 | 0 / 22 / 8 |
| 36 − 20 | trap_visits | 29.366667 | 23.609588 | 20.498333, 37.17 | 27 / 0 / 3 |
| 36 − 34 | goals | -300.2 | 2.4691196 | -301.1, -299.36667 | 0 / 0 / 30 |
| 36 − 34 | trap_visits | 2381.8333 | 18.747107 | 2374.8667, 2388.1342 | 30 / 0 / 0 |
| 37 − 23 | goals | -1.7666667 | 9.4638453 | -4.8666667, 1.6675 | 4 / 1 / 25 |
| 37 − 23 | trap_visits | 20.133333 | 12.483737 | 15.699167, 24.433333 | 28 / 0 / 2 |
| 37 − 34 | goals | 17.6 | 8.6007217 | 14.866667, 20.968333 | 30 / 0 / 0 |
| 37 − 34 | trap_visits | 66.533333 | 10.737409 | 62.633333, 70.333333 | 30 / 0 / 0 |
| 38 − 11 | goals | -20.1 | 4.3259442 | -21.533333, -18.466667 | 0 / 0 / 30 |
| 38 − 11 | trap_visits | -13.8 | 12.488339 | -18.066667, -9.6666667 | 3 / 2 / 25 |
| 38 − 18 | goals | -0.96666667 | 3.5182611 | -2.1341667, 0.36666667 | 9 / 3 / 18 |
| 38 − 18 | trap_visits | 5.5 | 10.354909 | 1.8991667, 9 | 22 / 0 / 8 |
| 39 − 11 | goals | -20.2 | 4.9716437 | -21.833333, -18.166667 | 0 / 0 / 30 |
| 39 − 11 | trap_visits | -11.266667 | 11.881406 | -15.234167, -7 | 6 / 0 / 24 |
| 39 − 18 | goals | -1.0666667 | 4.0508265 | -2.4666667, 0.4 | 8 / 4 / 18 |
| 39 − 18 | trap_visits | 8.0333333 | 11.360802 | 3.9991667, 11.866667 | 22 / 0 / 8 |
| 40 − 11 | goals | -18.8 | 5.0405254 | -20.5, -17 | 0 / 0 / 30 |
| 40 − 11 | trap_visits | -11.2 | 11.618653 | -15.035, -7.1 | 5 / 0 / 25 |
| 40 − 18 | goals | 0.33333333 | 4.8018196 | -1.3008333, 2.1 | 14 / 3 / 13 |
| 40 − 18 | trap_visits | 8.1 | 9.9493545 | 4.4325, 11.4 | 23 / 1 / 6 |
| 41 − 11 | goals | -12.233333 | 7.2857127 | -14.566667, -9.5991667 | 2 / 2 / 26 |
| 41 − 11 | trap_visits | 1.0666667 | 8.2834831 | -1.5675, 4.1008333 | 14 / 2 / 14 |
| 41 − 18 | goals | 6.9 | 7.7386179 | 4.3666667, 9.7 | 25 / 3 / 2 |
| 41 − 18 | trap_visits | 20.366667 | 6.6513329 | 17.966667, 22.733333 | 30 / 0 / 0 |
| 42 − 11 | goals | 24.466667 | 3.6173274 | 23.433333, 26 | 30 / 0 / 0 |
| 42 − 11 | trap_visits | 46.1 | 12.570765 | 42, 50.533333 | 30 / 0 / 0 |
| 42 − 18 | goals | 43.6 | 3.1905031 | 42.566667, 44.866667 | 30 / 0 / 0 |
| 42 − 18 | trap_visits | 65.4 | 13.369033 | 60.866667, 70.200833 | 30 / 0 / 0 |
| 43 − 11 | goals | -6.8666667 | 4.4468767 | -8.2666667, -5.1333333 | 2 / 0 / 28 |
| 43 − 11 | trap_visits | 41.033333 | 38.828077 | 31.665833, 56.9 | 30 / 0 / 0 |
| 43 − 18 | goals | 12.266667 | 3.532444 | 11.066667, 13.533333 | 30 / 0 / 0 |
| 43 − 18 | trap_visits | 60.333333 | 38.164195 | 51.433333, 75.700833 | 30 / 0 / 0 |
| 44 − 11 | goals | 13.133333 | 4.0405986 | 11.8, 14.7 | 30 / 0 / 0 |
| 44 − 11 | trap_visits | 41.966667 | 38.441611 | 32.833333, 57.3675 | 30 / 0 / 0 |
| 44 − 18 | goals | 32.266667 | 3.9386094 | 30.8, 33.6675 | 30 / 0 / 0 |
| 44 − 18 | trap_visits | 61.266667 | 38.314428 | 52.133333, 76.4 | 30 / 0 / 0 |
| 45 − 11 | goals | 10.766667 | 5.1036385 | 9.1333333, 12.734167 | 30 / 0 / 0 |
| 45 − 11 | trap_visits | 169.73333 | 18.71185 | 163.6325, 177.0675 | 30 / 0 / 0 |
| 45 − 18 | goals | 29.9 | 4.5284541 | 28.299167, 31.533333 | 30 / 0 / 0 |
| 45 − 18 | trap_visits | 189.03333 | 18.402555 | 183.09917, 196.16667 | 30 / 0 / 0 |
| 46 − 18 | goals | -1 | 3.5428413 | -2.2666667, 0.3 | 10 / 2 / 18 |
| 46 − 18 | trap_visits | 13.5 | 9.3688773 | 10.1, 16.733333 | 29 / 0 / 1 |
| 46 − 23 | goals | -16.266667 | 4.9753415 | -18.1675, -14.766667 | 0 / 0 / 30 |
| 46 − 23 | trap_visits | -55.333333 | 11.757121 | -59.5, -51.1 | 0 / 0 / 30 |
| 47 − 18 | goals | -1.1333333 | 3.6740782 | -2.4333333, 0.1 | 7 / 6 / 17 |
| 47 − 18 | trap_visits | 14.933333 | 8.9247171 | 11.7, 18.033333 | 28 / 1 / 1 |
| 47 − 23 | goals | -16.4 | 5.5123685 | -18.633333, -14.8 | 0 / 0 / 30 |
| 47 − 23 | trap_visits | -53.9 | 10.293453 | -57.5, -50.2 | 0 / 0 / 30 |
| 48 − 18 | goals | -1.6666667 | 3.0998702 | -2.7, -0.53333333 | 8 / 0 / 22 |
| 48 − 18 | trap_visits | 28.2 | 8.3517498 | 25.2, 31.033333 | 30 / 0 / 0 |
| 48 − 23 | goals | -16.933333 | 4.2664152 | -18.633333, -15.7 | 0 / 0 / 30 |
| 48 − 23 | trap_visits | -40.633333 | 8.6082692 | -43.4675, -37.566667 | 0 / 0 / 30 |
| 49 − 18 | goals | 7.2333333 | 3.4006423 | 6.0666667, 8.5 | 30 / 0 / 0 |
| 49 − 18 | trap_visits | 57.233333 | 10.549337 | 53.466667, 60.966667 | 30 / 0 / 0 |
| 49 − 23 | goals | -8.0333333 | 4.5065725 | -9.8, -6.6666667 | 0 / 0 / 30 |
| 49 − 23 | trap_visits | -11.6 | 9.9363492 | -15, -7.9325 | 4 / 0 / 26 |
| 50 − 18 | goals | 16.6 | 3.4601176 | 15.433333, 17.834167 | 30 / 0 / 0 |
| 50 − 18 | trap_visits | 274.93333 | 22.21204 | 267.13167, 282.56833 | 30 / 0 / 0 |
| 50 − 23 | goals | 1.3333333 | 4.1963312 | -0.36666667, 2.4341667 | 25 / 3 / 2 |
| 50 − 23 | trap_visits | 206.1 | 20.848137 | 198.86583, 213.73667 | 30 / 0 / 0 |
| 51 − 18 | goals | 23.9 | 2.9048117 | 22.9, 25.000833 | 30 / 0 / 0 |
| 51 − 18 | trap_visits | 183.2 | 12.652927 | 178.66667, 187.7 | 30 / 0 / 0 |
| 51 − 23 | goals | 8.6333333 | 3.9434217 | 7.0333333, 9.6666667 | 29 / 0 / 1 |
| 51 − 23 | trap_visits | 114.36667 | 9.8802601 | 110.79917, 117.6675 | 30 / 0 / 0 |
| 52 − 18 | goals | 11.466667 | 3.3190499 | 10.333333, 12.7 | 30 / 0 / 0 |
| 52 − 18 | trap_visits | 305.5 | 91.847606 | 272.165, 337.26667 | 30 / 0 / 0 |
| 52 − 23 | goals | -3.8 | 3.925162 | -5.4, -2.7333333 | 0 / 2 / 28 |
| 52 − 23 | trap_visits | 236.66667 | 90.119206 | 203.6, 267.7725 | 30 / 0 / 0 |
| 53 − 18 | goals | -89.833333 | 13.739155 | -94.5675, -85 | 0 / 0 / 30 |
| 53 − 18 | trap_visits | 875.26667 | 82.285011 | 847.43, 904.535 | 30 / 0 / 0 |
| 53 − 23 | goals | -105.1 | 13.481405 | -109.7, -100.33167 | 0 / 0 / 30 |
| 53 − 23 | trap_visits | 806.43333 | 82.645351 | 778.93333, 835.40333 | 30 / 0 / 0 |

## blocking

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism, E3_algorithm |
| 1 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism, E3_algorithm |
| 2 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism, E3_algorithm |
| 3 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism |
| 4 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism |
| 5 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2, E3_mechanism, E3_algorithm, E4_sensitivity |
| 6 | sparse / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 7 | naive_dense / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 8 | fixed_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 9 | adaptive_dyn_pbrs / sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 10 | sparse / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 11 | naive_dense / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 12 | fixed_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 13 | adaptive_dyn_pbrs / expected_sarsa / 1 / 250 / 0.5 / 0 | E3_algorithm |
| 14 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.25 / 0 | E4_sensitivity |
| 15 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.5 / 0 | E4_sensitivity |
| 16 | adaptive_dyn_pbrs / q_learning / 0.5 / 25 / 0.9 / 0 | E4_sensitivity |
| 17 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.25 / 0 | E4_sensitivity |
| 18 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.5 / 0 | E4_sensitivity |
| 19 | adaptive_dyn_pbrs / q_learning / 0.5 / 250 / 0.9 / 0 | E4_sensitivity |
| 20 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.25 / 0 | E4_sensitivity |
| 21 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.5 / 0 | E4_sensitivity |
| 22 | adaptive_dyn_pbrs / q_learning / 0.5 / 1000 / 0.9 / 0 | E4_sensitivity |
| 23 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.25 / 0 | E4_sensitivity |
| 24 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.5 / 0 | E4_sensitivity |
| 25 | adaptive_dyn_pbrs / q_learning / 1 / 25 / 0.9 / 0 | E4_sensitivity |
| 26 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.25 / 0 | E4_sensitivity |
| 27 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.9 / 0 | E4_sensitivity |
| 28 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.25 / 0 | E4_sensitivity |
| 29 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.5 / 0 | E4_sensitivity |
| 30 | adaptive_dyn_pbrs / q_learning / 1 / 1000 / 0.9 / 0 | E4_sensitivity |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 75.3 | 8.797139 | 72.299167 | 78.534167 |
| 0 | post_goals | 30 | 67.866667 | 8.7680192 | 64.899167 | 71.166667 |
| 0 | truncations | 30 | 0.26666667 | 0.44977645 | 0.13333333 | 0.43333333 |
| 0 | shaped_return | 30 | 75.3 | 8.797139 | 72.299167 | 78.534167 |
| 0 | greedy_success | 30 | 0.83333333 | 0.37904902 | 0.66435649 | 0.92663458 |
| 0 | greedy_path_success_only | 25 | 16 | 0 | 16 | 16 |
| 0 | threshold_restricted | 30 | 4890 | 172.90619 | 4823.3333 | 4943.3333 |
| 0 | threshold_attainment | 30 | 0.53333333 | 0.50741626 | 0.361423 | 0.69767611 |
| 0 | first_gate_restricted | 30 | 461.7 | 136.6872 | 411.89417 | 508.3 |
| 0 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | stable_gate_restricted | 30 | 3890 | 172.90619 | 3823.3333 | 3943.3333 |
| 0 | stable_gate_attainment | 30 | 0.53333333 | 0.50741626 | 0.361423 | 0.69767611 |
| 0 | trap_visits | 30 | 743.13333 | 21.905334 | 734.93333 | 750.56917 |
| 0 | post_trap | 30 | 596.36667 | 24.401079 | 587.26583 | 605.13417 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_at_change | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_post_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 0.53333333 | 1.7366899 | 0.066666667 | 1.2666667 |
| 1 | post_goals | 30 | 0.033333333 | 0.18257419 | 0 | 0.1 |
| 1 | truncations | 30 | 11.833333 | 0.46113304 | 11.633333 | 11.966667 |
| 1 | shaped_return | 30 | 227.57239 | 17.97065 | 221.27865 | 234.09978 |
| 1 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 1 | greedy_path_success_only | 0 | — | — | — | — |
| 1 | threshold_restricted | 30 | 5000 | 0 | 5000 | 5000 |
| 1 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 1 | first_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 1 | first_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 1 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 1 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 1 | trap_visits | 30 | 3312.8 | 1064.2875 | 2931.425 | 3684.4717 |
| 1 | post_trap | 30 | 3021.9667 | 845.82657 | 2709.6533 | 3315.6992 |
| 1 | residual_max | 30 | 0.3076523 | 0.094426825 | 0.27382597 | 0.34035113 |
| 1 | local_defect_sum | 30 | 119.39393 | 26.904869 | 109.93592 | 128.76323 |
| 1 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 1 | excess_trap_vs_sparse | 30 | 2569.6667 | 1063.7856 | 2190.455 | 2941.4025 |
| 1 | excess_post_trap_vs_sparse | 30 | 2425.6 | 848.4205 | 2110.79 | 2718.9167 |
| 2 | goals | 30 | 60.8 | 24.70432 | 51.798333 | 68.9 |
| 2 | post_goals | 30 | 0.36666667 | 0.55605342 | 0.16666667 | 0.56666667 |
| 2 | truncations | 30 | 9.6666667 | 0.4794633 | 9.5 | 9.8333333 |
| 2 | shaped_return | 30 | 226.07846 | 41.936448 | 210.47978 | 239.80296 |
| 2 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 2 | greedy_path_success_only | 0 | — | — | — | — |
| 2 | threshold_restricted | 30 | 1323.3333 | 1877.7616 | 706.66667 | 2060.0833 |
| 2 | threshold_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 2 | first_gate_restricted | 30 | 3870.7 | 521.48258 | 3654.8333 | 4000 |
| 2 | first_gate_attainment | 30 | 0.066666667 | 0.25370813 | 0.018477024 | 0.21323458 |
| 2 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 2 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 2 | trap_visits | 30 | 2245.6333 | 338.33563 | 2131.895 | 2367.0425 |
| 2 | post_trap | 30 | 2095.0667 | 373.94024 | 1971.785 | 2232.0717 |
| 2 | residual_max | 30 | 1.3137559e-15 | 3.5165904e-16 | 1.1882537e-15 | 1.4386675e-15 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 2 | excess_trap_vs_sparse | 30 | 1502.5 | 333.97396 | 1390.2808 | 1621.8208 |
| 2 | excess_post_trap_vs_sparse | 30 | 1498.7 | 368.04002 | 1375.7925 | 1634.7017 |
| 3 | goals | 30 | 105.63333 | 5.7803671 | 103.6 | 107.7 |
| 3 | post_goals | 30 | 28.533333 | 2.5694939 | 27.666667 | 29.4675 |
| 3 | truncations | 30 | 2.0333333 | 0.18257419 | 2 | 2.1 |
| 3 | shaped_return | 30 | 130.7018 | 7.4999268 | 128.08388 | 133.34681 |
| 3 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 3 | greedy_path_success_only | 0 | — | — | — | — |
| 3 | threshold_restricted | 30 | 353.33333 | 73.029674 | 330 | 380 |
| 3 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | first_gate_restricted | 30 | 1098.2667 | 98.550506 | 1064.5275 | 1136.24 |
| 3 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 3 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 3 | trap_visits | 30 | 1020.8667 | 63.094747 | 1000.965 | 1046.705 |
| 3 | post_trap | 30 | 832.6 | 43.391243 | 818.36583 | 849.2675 |
| 3 | residual_max | 30 | 3.1641356e-16 | 1.6243125e-16 | 2.6085615e-16 | 3.793262e-16 |
| 3 | local_defect_sum | 30 | 7.6618547e-17 | 5.2147386e-16 | -1.1703952e-16 | 2.6197732e-16 |
| 3 | beta_final | 30 | 9.5367432e-07 | 0 | 9.5367432e-07 | 9.5367432e-07 |
| 3 | early_decays | 30 | 83.566667 | 48.404676 | 67.999167 | 101.83667 |
| 3 | total_decays | 30 | 5000 | 0 | 5000 | 5000 |
| 3 | beta_at_change | 30 | 0.0625 | 1.4115032e-17 | 0.0625 | 0.0625 |
| 3 | excess_trap_vs_sparse | 30 | 277.73333 | 63.601634 | 257.86667 | 303.10083 |
| 3 | excess_post_trap_vs_sparse | 30 | 236.23333 | 50.665695 | 219.76417 | 255.5 |
| 4 | goals | 30 | 78 | 16.511229 | 71.733333 | 83.501667 |
| 4 | post_goals | 30 | 13.466667 | 4.3844029 | 12.066667 | 15.166667 |
| 4 | truncations | 30 | 4.9666667 | 1.0980652 | 4.5666667 | 5.3 |
| 4 | shaped_return | 30 | 156.98077 | 30.558871 | 146.1079 | 167.20492 |
| 4 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 4 | greedy_path_success_only | 0 | — | — | — | — |
| 4 | threshold_restricted | 30 | 1020 | 1595.9863 | 526.66667 | 1643.3333 |
| 4 | threshold_attainment | 30 | 0.86666667 | 0.3457459 | 0.70318673 | 0.94690345 |
| 4 | first_gate_restricted | 30 | 2203.4 | 399.47825 | 2054.4308 | 2331.1042 |
| 4 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 4 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 4 | trap_visits | 30 | 1160.7333 | 147.35389 | 1110.7967 | 1214.54 |
| 4 | post_trap | 30 | 1000.6333 | 112.21669 | 962.8975 | 1042.3058 |
| 4 | residual_max | 30 | 0.0013073195 | 0.00042545199 | 0.0011510534 | 0.0014550569 |
| 4 | local_defect_sum | 30 | -0.41295598 | 0.058972638 | -0.43559288 | -0.39329824 |
| 4 | beta_final | 30 | 0.0031005859 | 0.0056744565 | 0.0016276042 | 0.0055501302 |
| 4 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 4 | total_decays | 30 | 9.3 | 1.5346571 | 8.7 | 9.8 |
| 4 | beta_at_change | 30 | 0.93333333 | 0.17287295 | 0.86666667 | 0.98333333 |
| 4 | excess_trap_vs_sparse | 30 | 417.6 | 141.84999 | 369.56333 | 468.53667 |
| 4 | excess_post_trap_vs_sparse | 30 | 404.26667 | 111.59005 | 366.56333 | 444.47667 |
| 5 | goals | 30 | 77.8 | 16.178743 | 71.666667 | 83.200833 |
| 5 | post_goals | 30 | 13.533333 | 4.9251874 | 12 | 15.4 |
| 5 | truncations | 30 | 4.9666667 | 1.0333519 | 4.5666667 | 5.3 |
| 5 | shaped_return | 30 | 157.04868 | 30.488789 | 146.07937 | 167.17357 |
| 5 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 5 | greedy_path_success_only | 0 | — | — | — | — |
| 5 | threshold_restricted | 30 | 1026.6667 | 1594.5885 | 533.33333 | 1646.6667 |
| 5 | threshold_attainment | 30 | 0.86666667 | 0.3457459 | 0.70318673 | 0.94690345 |
| 5 | first_gate_restricted | 30 | 2154.9 | 399.24967 | 2007.7992 | 2287.2208 |
| 5 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 5 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 5 | trap_visits | 30 | 1168.2333 | 155.96323 | 1114.6658 | 1224.4192 |
| 5 | post_trap | 30 | 1008.7333 | 120.22305 | 967.19583 | 1052.2017 |
| 5 | residual_max | 30 | 8.3612649e-16 | 4.0030988e-16 | 7.003107e-16 | 9.7956932e-16 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.0027587891 | 0.0032737014 | 0.0017496745 | 0.0040777588 |
| 5 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 5 | total_decays | 30 | 9.2333333 | 1.4546793 | 8.7 | 9.7333333 |
| 5 | beta_at_change | 30 | 0.93333333 | 0.17287295 | 0.86666667 | 0.98333333 |
| 5 | excess_trap_vs_sparse | 30 | 425.1 | 149.87175 | 374.09667 | 478.66917 |
| 5 | excess_post_trap_vs_sparse | 30 | 412.36667 | 118.89157 | 372.2975 | 454.70833 |
| 6 | goals | 30 | 66.633333 | 7.3319487 | 64.2 | 69.233333 |
| 6 | post_goals | 30 | 59.8 | 6.8501196 | 57.5325 | 62.3 |
| 6 | truncations | 30 | 0.23333333 | 0.50400693 | 0.066666667 | 0.43333333 |
| 6 | shaped_return | 30 | 66.633333 | 7.3319487 | 64.2 | 69.233333 |
| 6 | greedy_success | 30 | 0.33333333 | 0.4794633 | 0.19230498 | 0.51219948 |
| 6 | greedy_path_success_only | 10 | 16 | 0 | 16 | 16 |
| 6 | threshold_restricted | 30 | 4976.6667 | 77.385436 | 4946.5833 | 4996.6667 |
| 6 | threshold_attainment | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 6 | first_gate_restricted | 30 | 397 | 129.21167 | 350.83167 | 442.66667 |
| 6 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | stable_gate_restricted | 30 | 3976.6667 | 77.385436 | 3946.5833 | 3996.6667 |
| 6 | stable_gate_attainment | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 6 | trap_visits | 30 | 755.53333 | 10.963052 | 751.6325 | 759.5 |
| 6 | post_trap | 30 | 605.66667 | 12.922403 | 601.33333 | 610.13417 |
| 6 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 6 | beta_at_change | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 6 | excess_post_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 7 | goals | 30 | 0.66666667 | 2.294421 | 0.066666667 | 1.6666667 |
| 7 | post_goals | 30 | 0.033333333 | 0.18257419 | 0 | 0.1 |
| 7 | truncations | 30 | 11.8 | 0.55086139 | 11.566667 | 11.966667 |
| 7 | shaped_return | 30 | 222.21243 | 23.467229 | 213.95086 | 230.44952 |
| 7 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | greedy_path_success_only | 0 | — | — | — | — |
| 7 | threshold_restricted | 30 | 5000 | 0 | 5000 | 5000 |
| 7 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | first_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 7 | first_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 7 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 7 | trap_visits | 30 | 3034.7333 | 1623.2826 | 2439.6592 | 3617.3758 |
| 7 | post_trap | 30 | 2730.2 | 1416.8871 | 2198.4992 | 3222.5708 |
| 7 | residual_max | 30 | 0.30524659 | 0.096462777 | 0.2704667 | 0.33872344 |
| 7 | local_defect_sum | 30 | 110.45307 | 35.409753 | 97.916587 | 123.11054 |
| 7 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 7 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 7 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 7 | excess_trap_vs_sparse | 30 | 2279.2 | 1618.3646 | 1686.2617 | 2860.3017 |
| 7 | excess_post_trap_vs_sparse | 30 | 2124.5333 | 1414.0036 | 1593.0025 | 2615.1425 |
| 8 | goals | 30 | 69.433333 | 15.009614 | 63.9 | 74.334167 |
| 8 | post_goals | 30 | 0.3 | 0.4660916 | 0.13333333 | 0.46666667 |
| 8 | truncations | 30 | 9.7 | 0.4660916 | 9.5333333 | 9.8666667 |
| 8 | shaped_return | 30 | 231.20564 | 24.935499 | 221.94807 | 239.32979 |
| 8 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 8 | greedy_path_success_only | 0 | — | — | — | — |
| 8 | threshold_restricted | 30 | 570 | 855.46922 | 373.33333 | 916.75 |
| 8 | threshold_attainment | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 8 | first_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 8 | first_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 8 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 8 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 8 | trap_visits | 30 | 2864.3333 | 209.17726 | 2792.36 | 2938.7358 |
| 8 | post_trap | 30 | 2694.8667 | 214.61734 | 2620.3625 | 2768.6 |
| 8 | residual_max | 30 | 1.291554e-15 | 2.8570695e-16 | 1.1924205e-15 | 1.3985592e-15 |
| 8 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 8 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 8 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 8 | excess_trap_vs_sparse | 30 | 2108.8 | 206.439 | 2038.03 | 2181.6675 |
| 8 | excess_post_trap_vs_sparse | 30 | 2089.2 | 212.97068 | 2015.5292 | 2161.7483 |
| 9 | goals | 30 | 91.133333 | 11.251769 | 86.8325 | 94.866667 |
| 9 | post_goals | 30 | 20.5 | 4.3845339 | 18.966667 | 22.033333 |
| 9 | truncations | 30 | 3.8333333 | 0.53066863 | 3.6333333 | 4 |
| 9 | shaped_return | 30 | 175.15878 | 21.612408 | 167.56097 | 182.36044 |
| 9 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 9 | greedy_path_success_only | 0 | — | — | — | — |
| 9 | threshold_restricted | 30 | 420 | 176.94729 | 363.33333 | 486.66667 |
| 9 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | first_gate_restricted | 30 | 1728.7667 | 187.564 | 1660.8292 | 1789.3067 |
| 9 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 9 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 9 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 9 | trap_visits | 30 | 1121.1 | 106.79608 | 1087.2267 | 1160.4083 |
| 9 | post_trap | 30 | 947.4 | 80.061873 | 921.63167 | 975.8075 |
| 9 | residual_max | 30 | 7.7329319e-16 | 3.4910715e-16 | 6.5531427e-16 | 8.9332593e-16 |
| 9 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 9 | beta_final | 30 | 0.0092447917 | 0.0064203313 | 0.0069978841 | 0.011621094 |
| 9 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 9 | total_decays | 30 | 7.1333333 | 1.1665846 | 6.7666667 | 7.5675 |
| 9 | beta_at_change | 30 | 0.95 | 0.15256429 | 0.9 | 1 |
| 9 | excess_trap_vs_sparse | 30 | 365.56667 | 103.44537 | 332.36167 | 403.4 |
| 9 | excess_post_trap_vs_sparse | 30 | 341.73333 | 76.945092 | 317.46583 | 369.27417 |
| 10 | goals | 30 | 67.266667 | 5.394335 | 65.5 | 69.266667 |
| 10 | post_goals | 30 | 60.366667 | 4.8028966 | 58.766667 | 62.1 |
| 10 | truncations | 30 | 0.23333333 | 0.43018307 | 0.1 | 0.4 |
| 10 | shaped_return | 30 | 67.266667 | 5.394335 | 65.5 | 69.266667 |
| 10 | greedy_success | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 10 | greedy_path_success_only | 11 | 16 | 0 | 16 | 16 |
| 10 | threshold_restricted | 30 | 4976.6667 | 93.526074 | 4940 | 5000 |
| 10 | threshold_attainment | 30 | 0.16666667 | 0.37904902 | 0.073365424 | 0.33564351 |
| 10 | first_gate_restricted | 30 | 437.96667 | 89.174948 | 407.5925 | 469.96833 |
| 10 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 10 | stable_gate_restricted | 30 | 3976.6667 | 93.526074 | 3940 | 4000 |
| 10 | stable_gate_attainment | 30 | 0.16666667 | 0.37904902 | 0.073365424 | 0.33564351 |
| 10 | trap_visits | 30 | 759.03333 | 9.2007621 | 755.86667 | 762.40083 |
| 10 | post_trap | 30 | 613.76667 | 11.279164 | 609.46667 | 617.8675 |
| 10 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 10 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 10 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 10 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 10 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 10 | beta_at_change | 30 | 0 | 0 | 0 | 0 |
| 10 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 10 | excess_post_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 11 | goals | 30 | 0.56666667 | 1.7356969 | 0.1 | 1.3 |
| 11 | post_goals | 30 | 0.033333333 | 0.18257419 | 0 | 0.1 |
| 11 | truncations | 30 | 11.8 | 0.4842342 | 11.6 | 11.933333 |
| 11 | shaped_return | 30 | 216.51617 | 27.333267 | 206.75141 | 225.94478 |
| 11 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 11 | greedy_path_success_only | 0 | — | — | — | — |
| 11 | threshold_restricted | 30 | 5000 | 0 | 5000 | 5000 |
| 11 | threshold_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 11 | first_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 11 | first_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 11 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 11 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 11 | trap_visits | 30 | 2677.8333 | 1715.6206 | 2049.2933 | 3274.6658 |
| 11 | post_trap | 30 | 2393.7667 | 1506.4215 | 1845.3567 | 2914.0067 |
| 11 | residual_max | 30 | 0.30398365 | 0.09921092 | 0.26834103 | 0.3381363 |
| 11 | local_defect_sum | 30 | 101.54233 | 42.170395 | 86.49257 | 116.17555 |
| 11 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 11 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 11 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 11 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 11 | excess_trap_vs_sparse | 30 | 1918.8 | 1714.2634 | 1291.7033 | 2515.2108 |
| 11 | excess_post_trap_vs_sparse | 30 | 1780 | 1506.1509 | 1236.0033 | 2301.1508 |
| 12 | goals | 30 | 64.066667 | 21.494078 | 55.6325 | 71.234167 |
| 12 | post_goals | 30 | 0.33333333 | 0.4794633 | 0.16666667 | 0.5 |
| 12 | truncations | 30 | 9.7 | 0.4660916 | 9.5333333 | 9.8666667 |
| 12 | shaped_return | 30 | 222.79654 | 35.726264 | 208.81535 | 234.75372 |
| 12 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 12 | greedy_path_success_only | 0 | — | — | — | — |
| 12 | threshold_restricted | 30 | 1020 | 1595.9863 | 533.33333 | 1643.4167 |
| 12 | threshold_attainment | 30 | 0.86666667 | 0.3457459 | 0.70318673 | 0.94690345 |
| 12 | first_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 12 | first_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 12 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 12 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 12 | trap_visits | 30 | 2886.3 | 278.61593 | 2789.2658 | 2983.7683 |
| 12 | post_trap | 30 | 2729.0667 | 305.78457 | 2621.7892 | 2837.9883 |
| 12 | residual_max | 30 | 1.1868128e-15 | 2.7207437e-16 | 1.0925257e-15 | 1.2804728e-15 |
| 12 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 12 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 12 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 12 | excess_trap_vs_sparse | 30 | 2127.2667 | 278.04489 | 2031.1642 | 2224.6675 |
| 12 | excess_post_trap_vs_sparse | 30 | 2115.3 | 304.98029 | 2009.4758 | 2224.4067 |
| 13 | goals | 30 | 89.1 | 11.674759 | 84.633333 | 93.166667 |
| 13 | post_goals | 30 | 20.466667 | 4.0999019 | 19.1 | 22 |
| 13 | truncations | 30 | 3.8 | 0.4842342 | 3.6333333 | 3.9666667 |
| 13 | shaped_return | 30 | 170.32467 | 24.770149 | 161.18798 | 178.76382 |
| 13 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 30 | 583.33333 | 853.42447 | 383.33333 | 936.66667 |
| 13 | threshold_attainment | 30 | 0.96666667 | 0.18257419 | 0.83329609 | 0.99409141 |
| 13 | first_gate_restricted | 30 | 1712.0333 | 219.5482 | 1632.4 | 1787.2017 |
| 13 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 13 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 13 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 13 | trap_visits | 30 | 1100.6 | 120.17045 | 1060.8808 | 1146.1 |
| 13 | post_trap | 30 | 931.76667 | 88.393588 | 902.56167 | 965.5375 |
| 13 | residual_max | 30 | 6.8081652e-16 | 3.216497e-16 | 5.6865328e-16 | 7.9492093e-16 |
| 13 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 13 | beta_final | 30 | 0.0071940104 | 0.0044897222 | 0.0057283529 | 0.0089192708 |
| 13 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 13 | total_decays | 30 | 7.4333333 | 1.0400044 | 7.0666667 | 7.8 |
| 13 | beta_at_change | 30 | 0.91666667 | 0.18952451 | 0.85 | 0.96666667 |
| 13 | excess_trap_vs_sparse | 30 | 341.56667 | 119.43709 | 301.96583 | 386.1025 |
| 13 | excess_post_trap_vs_sparse | 30 | 318 | 91.15731 | 287.86583 | 352.20083 |
| 14 | goals | 30 | 75.1 | 7.2271042 | 72.466667 | 77.833333 |
| 14 | post_goals | 30 | 64.3 | 6.0977667 | 62.133333 | 66.600833 |
| 14 | truncations | 30 | 0.43333333 | 0.50400693 | 0.26666667 | 0.6 |
| 14 | shaped_return | 30 | 76.036864 | 7.2471938 | 73.3772 | 78.781329 |
| 14 | greedy_success | 30 | 0.7 | 0.4660916 | 0.52124213 | 0.83335252 |
| 14 | greedy_path_success_only | 21 | 16 | 0 | 16 | 16 |
| 14 | threshold_restricted | 30 | 4953.3333 | 100.80139 | 4913.3333 | 4986.6667 |
| 14 | threshold_attainment | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 14 | first_gate_restricted | 30 | 455.2 | 146.77179 | 400.73083 | 505.6025 |
| 14 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 14 | stable_gate_restricted | 30 | 3953.3333 | 100.80139 | 3913.3333 | 3986.6667 |
| 14 | stable_gate_attainment | 30 | 0.36666667 | 0.49013252 | 0.21873921 | 0.54486436 |
| 14 | trap_visits | 30 | 770.06667 | 27.919754 | 760.4325 | 780.00167 |
| 14 | post_trap | 30 | 635.53333 | 42.126847 | 621.5325 | 650.93583 |
| 14 | residual_max | 30 | 1.8700319e-16 | 1.1299503e-16 | 1.476799e-16 | 2.2759572e-16 |
| 14 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 14 | beta_final | 30 | 5.3646588e-88 | 2.9368605e-87 | 1.6994103e-94 | 1.6091355e-87 |
| 14 | early_decays | 30 | 2.2 | 1.1264837 | 1.8333333 | 2.6666667 |
| 14 | total_decays | 30 | 158.2 | 5.640983 | 156.06667 | 160.23333 |
| 14 | beta_at_change | 30 | 1.5019218e-19 | 4.4453013e-19 | 1.9475537e-20 | 3.3504693e-19 |
| 14 | excess_trap_vs_sparse | 30 | 26.933333 | 37.146433 | 14.165833 | 39.634167 |
| 14 | excess_post_trap_vs_sparse | 30 | 39.166667 | 50.635331 | 21.566667 | 56.966667 |
| 15 | goals | 30 | 86.733333 | 12.59155 | 82.333333 | 91.433333 |
| 15 | post_goals | 30 | 57.2 | 16.026702 | 51.266667 | 62.333333 |
| 15 | truncations | 30 | 0.8 | 0.92475533 | 0.5 | 1.1333333 |
| 15 | shaped_return | 30 | 91.284955 | 18.409713 | 84.82317 | 98.060111 |
| 15 | greedy_success | 30 | 0.56666667 | 0.50400693 | 0.39197307 | 0.72622514 |
| 15 | greedy_path_success_only | 17 | 16 | 0 | 16 | 16 |
| 15 | threshold_restricted | 30 | 4056.6667 | 1854.6648 | 3353.1667 | 4666.6667 |
| 15 | threshold_attainment | 30 | 0.5 | 0.50854763 | 0.33154126 | 0.66845874 |
| 15 | first_gate_restricted | 30 | 642 | 294.52299 | 543.40833 | 752.305 |
| 15 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 15 | stable_gate_restricted | 30 | 3973.3333 | 58.329228 | 3950 | 3993.3333 |
| 15 | stable_gate_attainment | 30 | 0.3 | 0.4660916 | 0.16664748 | 0.47875787 |
| 15 | trap_visits | 30 | 857.83333 | 108.58751 | 821.63167 | 898.33333 |
| 15 | post_trap | 30 | 723.23333 | 83.714903 | 693.73333 | 752.86667 |
| 15 | residual_max | 30 | 1.5230872e-16 | 8.6399823e-17 | 1.2350075e-16 | 1.8503717e-16 |
| 15 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 15 | beta_final | 30 | 1.4991259e-45 | 3.017853e-45 | 5.8393851e-46 | 2.6759492e-45 |
| 15 | early_decays | 30 | 1.9 | 0.66176358 | 1.6666667 | 2.1333333 |
| 15 | total_decays | 30 | 152.56667 | 5.230437 | 150.73333 | 154.33333 |
| 15 | beta_at_change | 30 | 0.033854421 | 0.079786458 | 0.0088544213 | 0.066666667 |
| 15 | excess_trap_vs_sparse | 30 | 114.7 | 114.46462 | 76.0625 | 157.13833 |
| 15 | excess_post_trap_vs_sparse | 30 | 126.86667 | 92.147832 | 95.398333 | 159.34083 |
| 16 | goals | 30 | 105.53333 | 2.7384029 | 104.56667 | 106.5 |
| 16 | post_goals | 30 | 22.266667 | 2.2117762 | 21.5 | 23.066667 |
| 16 | truncations | 30 | 3.0666667 | 0.25370813 | 3 | 3.1666667 |
| 16 | shaped_return | 30 | 142.97903 | 3.9375775 | 141.62789 | 144.37583 |
| 16 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 16 | greedy_path_success_only | 0 | — | — | — | — |
| 16 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 16 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | first_gate_restricted | 30 | 1468.3667 | 115.71442 | 1430.5317 | 1511.3075 |
| 16 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 16 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 16 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 16 | trap_visits | 30 | 1102.9667 | 77.083244 | 1078.3292 | 1133.5342 |
| 16 | post_trap | 30 | 896.16667 | 59.873478 | 876.265 | 919.4125 |
| 16 | residual_max | 30 | 3.4902191e-16 | 1.5792803e-16 | 2.9457808e-16 | 4.0960724e-16 |
| 16 | local_defect_sum | 30 | 7.2019821e-15 | 4.8599559e-15 | 5.4870813e-15 | 8.8257377e-15 |
| 16 | beta_final | 30 | 6.8851995e-08 | 1.101319e-08 | 6.4943688e-08 | 7.2797656e-08 |
| 16 | early_decays | 30 | 1.4333333 | 0.56832078 | 1.2333333 | 1.6333333 |
| 16 | total_decays | 30 | 150.06667 | 1.5742176 | 149.53333 | 150.63333 |
| 16 | beta_at_change | 30 | 0.41745 | 0.027882559 | 0.4077 | 0.4275 |
| 16 | excess_trap_vs_sparse | 30 | 359.83333 | 75.999584 | 336.23333 | 390.63833 |
| 16 | excess_post_trap_vs_sparse | 30 | 299.8 | 61.658347 | 279.93167 | 323.935 |
| 17 | goals | 30 | 103.56667 | 2.5008045 | 102.6325 | 104.43417 |
| 17 | post_goals | 30 | 20.1 | 1.7290619 | 19.466667 | 20.7 |
| 17 | truncations | 30 | 3.5666667 | 0.50400693 | 3.4 | 3.7333333 |
| 17 | shaped_return | 30 | 148.58734 | 2.9339257 | 147.51989 | 149.61046 |
| 17 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 17 | greedy_path_success_only | 0 | — | — | — | — |
| 17 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 17 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | first_gate_restricted | 30 | 1621.9 | 146.50888 | 1570.8617 | 1673.2017 |
| 17 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 17 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 17 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 17 | trap_visits | 30 | 1137.1667 | 85.631562 | 1109.6667 | 1171.47 |
| 17 | post_trap | 30 | 928.03333 | 65.841232 | 906.06583 | 953.63583 |
| 17 | residual_max | 30 | 2.9767447e-16 | 1.712309e-16 | 2.4170764e-16 | 3.6323634e-16 |
| 17 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 17 | beta_final | 30 | 7.4577332e-05 | 9.2279289e-05 | 4.6916008e-05 | 0.00011064053 |
| 17 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 17 | total_decays | 30 | 6.8 | 0.88668309 | 6.5 | 7.1333333 |
| 17 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 17 | excess_trap_vs_sparse | 30 | 394.03333 | 83.192541 | 366.82833 | 426.4675 |
| 17 | excess_post_trap_vs_sparse | 30 | 331.66667 | 66.39606 | 309.765 | 357.23333 |
| 18 | goals | 30 | 102.8 | 2.6182384 | 101.9 | 103.7 |
| 18 | post_goals | 30 | 19.333333 | 1.8997883 | 18.633333 | 20 |
| 18 | truncations | 30 | 3.9 | 0.4025779 | 3.7666667 | 4.0333333 |
| 18 | shaped_return | 30 | 150.36949 | 3.0575169 | 149.30359 | 151.4626 |
| 18 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 18 | greedy_path_success_only | 0 | — | — | — | — |
| 18 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 18 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | first_gate_restricted | 30 | 1737.2333 | 113.32458 | 1697.4992 | 1777.9708 |
| 18 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 18 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 18 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 18 | trap_visits | 30 | 1149.3333 | 96.864047 | 1118.7258 | 1187.635 |
| 18 | post_trap | 30 | 940.2 | 75.919831 | 915.63167 | 969.90417 |
| 18 | residual_max | 30 | 2.6969143e-16 | 1.2168202e-16 | 2.2757446e-16 | 3.1239198e-16 |
| 18 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 30 | 0.0044921875 | 0.0023588549 | 0.0036458333 | 0.0053401693 |
| 18 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 30 | 7 | 0.7878386 | 6.7 | 7.3 |
| 18 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 18 | excess_trap_vs_sparse | 30 | 406.2 | 93.611228 | 376.43083 | 443.1375 |
| 18 | excess_post_trap_vs_sparse | 30 | 343.83333 | 74.845627 | 320.15917 | 372.81083 |
| 19 | goals | 30 | 99.633333 | 2.9534706 | 98.565833 | 100.63333 |
| 19 | post_goals | 30 | 16.166667 | 1.9841325 | 15.466667 | 16.833333 |
| 19 | truncations | 30 | 6.9333333 | 0.25370813 | 6.8333333 | 7 |
| 19 | shaped_return | 30 | 170.95013 | 3.7104141 | 169.61128 | 172.21869 |
| 19 | greedy_success | 30 | 0.066666667 | 0.25370813 | 0.018477024 | 0.21323458 |
| 19 | greedy_path_success_only | 2 | 16 | 0 | 16 | 16 |
| 19 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 19 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 19 | first_gate_restricted | 30 | 2865.7 | 217.6592 | 2776.6042 | 2931.6667 |
| 19 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 19 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 19 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 19 | trap_visits | 30 | 1414.0667 | 108.33598 | 1379.1917 | 1456.2733 |
| 19 | post_trap | 30 | 1204.9333 | 87.878809 | 1176.1325 | 1238.4333 |
| 19 | residual_max | 30 | 5.4765257e-16 | 1.8082607e-16 | 4.8659968e-16 | 6.1327323e-16 |
| 19 | local_defect_sum | 30 | 1.3933762e-14 | 4.0903317e-15 | 1.2719504e-14 | 1.5562167e-14 |
| 19 | beta_final | 30 | 0.15597549 | 0.0073501532 | 0.15330229 | 0.15865014 |
| 19 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 30 | 11.066667 | 0.44977645 | 10.9 | 11.233333 |
| 19 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 19 | excess_trap_vs_sparse | 30 | 670.93333 | 105.37975 | 636.13 | 712.1 |
| 19 | excess_post_trap_vs_sparse | 30 | 608.56667 | 86.917989 | 579.76583 | 642.60167 |
| 20 | goals | 30 | 100.1 | 2.6175798 | 99.199167 | 101.03333 |
| 20 | post_goals | 30 | 16.633333 | 1.5862194 | 16.066667 | 17.166667 |
| 20 | truncations | 30 | 5 | 0 | 5 | 5 |
| 20 | shaped_return | 30 | 158.97369 | 2.9951102 | 157.96043 | 160.05741 |
| 20 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 20 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 20 | first_gate_restricted | 30 | 2205.2333 | 68.361455 | 2179.8325 | 2229.1017 |
| 20 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 20 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 20 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 20 | trap_visits | 30 | 1241.6667 | 111.96007 | 1205.1958 | 1285.6675 |
| 20 | post_trap | 30 | 1032.5333 | 91.878005 | 1001.7967 | 1069.0692 |
| 20 | residual_max | 30 | 4.4767905e-16 | 1.5753073e-16 | 3.9287531e-16 | 5.0495883e-16 |
| 20 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 30 | 0.03125 | 0 | 0.03125 | 0.03125 |
| 20 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 20 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 20 | excess_trap_vs_sparse | 30 | 498.53333 | 108.02258 | 463.26583 | 541.93583 |
| 20 | excess_post_trap_vs_sparse | 30 | 436.16667 | 89.501718 | 405.93167 | 471.73417 |
| 21 | goals | 30 | 100.96667 | 2.9998084 | 99.9 | 102 |
| 21 | post_goals | 30 | 17.5 | 1.7370208 | 16.866667 | 18.066667 |
| 21 | truncations | 30 | 6.0333333 | 0.31984191 | 5.9333333 | 6.1333333 |
| 21 | shaped_return | 30 | 170.01821 | 3.514556 | 168.74587 | 171.22447 |
| 21 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 21 | greedy_path_success_only | 0 | — | — | — | — |
| 21 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 21 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | first_gate_restricted | 30 | 2626.0333 | 117.53928 | 2587.3 | 2668.0442 |
| 21 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 21 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 21 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 21 | trap_visits | 30 | 1379.4333 | 114.45273 | 1342.1308 | 1424.935 |
| 21 | post_trap | 30 | 1170.3 | 94.485595 | 1138.6992 | 1207.4758 |
| 21 | residual_max | 30 | 4.5297878e-16 | 1.7338291e-16 | 3.9551738e-16 | 5.1452908e-16 |
| 21 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 21 | beta_final | 30 | 0.125 | 0 | 0.125 | 0.125 |
| 21 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 21 | total_decays | 30 | 2 | 0 | 2 | 2 |
| 21 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 21 | excess_trap_vs_sparse | 30 | 636.3 | 110.25586 | 600.3 | 680.86917 |
| 21 | excess_post_trap_vs_sparse | 30 | 573.93333 | 91.780072 | 543.69667 | 610.56917 |
| 22 | goals | 30 | 83.9 | 1.8070742 | 83.265833 | 84.566667 |
| 22 | post_goals | 30 | 0.43333333 | 0.50400693 | 0.26666667 | 0.6 |
| 22 | truncations | 30 | 9.5666667 | 0.50400693 | 9.4 | 9.7333333 |
| 22 | shaped_return | 30 | 170.37628 | 2.4622898 | 169.46866 | 171.25028 |
| 22 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 22 | greedy_path_success_only | 0 | — | — | — | — |
| 22 | threshold_restricted | 30 | 303.33333 | 18.257419 | 300 | 310 |
| 22 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 22 | first_gate_restricted | 30 | 3902.6333 | 411.42129 | 3737.2667 | 4000 |
| 22 | first_gate_attainment | 30 | 0.1 | 0.30512858 | 0.034599889 | 0.25621083 |
| 22 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 22 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 22 | trap_visits | 30 | 1752.1667 | 120.4426 | 1712.8617 | 1799.3367 |
| 22 | post_trap | 30 | 1543.0333 | 100.77373 | 1509.6317 | 1582.8033 |
| 22 | residual_max | 30 | 7.3879848e-16 | 1.5435182e-16 | 6.8455315e-16 | 7.905875e-16 |
| 22 | local_defect_sum | 30 | 1.9930585e-14 | 2.8339232e-15 | 1.9068196e-14 | 2.1066855e-14 |
| 22 | beta_final | 30 | 0.343845 | 0.018371053 | 0.33777 | 0.34992 |
| 22 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 22 | total_decays | 30 | 3.5666667 | 0.50400693 | 3.4 | 3.7333333 |
| 22 | beta_at_change | 30 | 0.5 | 0 | 0.5 | 0.5 |
| 22 | excess_trap_vs_sparse | 30 | 1009.0333 | 115.98052 | 971.89583 | 1055.1125 |
| 22 | excess_post_trap_vs_sparse | 30 | 946.66667 | 97.217259 | 914.96417 | 984.41 |
| 23 | goals | 30 | 73.466667 | 10.27462 | 70.266667 | 77.4 |
| 23 | post_goals | 30 | 62.266667 | 9.2696514 | 58.766667 | 65.2675 |
| 23 | truncations | 30 | 0.23333333 | 0.50400693 | 0.066666667 | 0.43333333 |
| 23 | shaped_return | 30 | 75.684432 | 11.829847 | 72.126993 | 80.29845 |
| 23 | greedy_success | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 23 | greedy_path_success_only | 24 | 16 | 0 | 16 | 16 |
| 23 | threshold_restricted | 30 | 4803.3333 | 860.82692 | 4466.6667 | 4990 |
| 23 | threshold_attainment | 30 | 0.26666667 | 0.44977645 | 0.14182663 | 0.44447962 |
| 23 | first_gate_restricted | 30 | 430.86667 | 171.21528 | 373.79833 | 492.34583 |
| 23 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 23 | stable_gate_restricted | 30 | 3960 | 132.87277 | 3906.6667 | 3993.3333 |
| 23 | stable_gate_attainment | 30 | 0.23333333 | 0.43018307 | 0.11792388 | 0.40928326 |
| 23 | trap_visits | 30 | 768.9 | 63.872367 | 749.5975 | 793.67167 |
| 23 | post_trap | 30 | 626.8 | 68.205268 | 605.99917 | 652.7675 |
| 23 | residual_max | 30 | 5.2550556e-16 | 3.3361943e-16 | 4.0708178e-16 | 6.4402187e-16 |
| 23 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 30 | 8.4833565e-89 | 3.7513024e-88 | 4.9376711e-93 | 2.3563736e-88 |
| 23 | early_decays | 30 | 4.4333333 | 2.4166568 | 3.6333333 | 5.2666667 |
| 23 | total_decays | 30 | 159.33333 | 6.4984525 | 156.99917 | 161.53333 |
| 23 | beta_at_change | 30 | 0.0020833333 | 0.011410887 | 1.4992814e-21 | 0.00625 |
| 23 | excess_trap_vs_sparse | 30 | 25.766667 | 65.872229 | 5.3991667 | 51.0675 |
| 23 | excess_post_trap_vs_sparse | 30 | 30.433333 | 72.259916 | 7.0666667 | 58.273333 |
| 24 | goals | 30 | 86.533333 | 17.608253 | 80.499167 | 93.033333 |
| 24 | post_goals | 30 | 47.433333 | 18.146308 | 40.833333 | 53.9675 |
| 24 | truncations | 30 | 1.2333333 | 1.0726485 | 0.86666667 | 1.6333333 |
| 24 | shaped_return | 30 | 97.938649 | 29.275086 | 88.070651 | 108.97279 |
| 24 | greedy_success | 30 | 0.33333333 | 0.4794633 | 0.19230498 | 0.51219948 |
| 24 | greedy_path_success_only | 10 | 16 | 0 | 16 | 16 |
| 24 | threshold_restricted | 30 | 3146.6667 | 2279.403 | 2279.6667 | 3920 |
| 24 | threshold_attainment | 30 | 0.53333333 | 0.50741626 | 0.361423 | 0.69767611 |
| 24 | first_gate_restricted | 30 | 731.6 | 411.42432 | 594.4125 | 886.03917 |
| 24 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 24 | stable_gate_restricted | 30 | 3983.3333 | 64.771925 | 3956.6667 | 4000 |
| 24 | stable_gate_attainment | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 24 | trap_visits | 30 | 896.5 | 162.84872 | 842.56 | 960.07083 |
| 24 | post_trap | 30 | 740.23333 | 126.55643 | 697.63083 | 787.44083 |
| 24 | residual_max | 30 | 4.322286e-16 | 3.1814475e-16 | 3.28662e-16 | 5.4036414e-16 |
| 24 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 30 | 1.7532186e-45 | 4.5154882e-45 | 5.1383183e-46 | 3.6290596e-45 |
| 24 | early_decays | 30 | 3.0333333 | 1.8842969 | 2.3991667 | 3.7666667 |
| 24 | total_decays | 30 | 155.33333 | 7.3828008 | 152.76667 | 157.86667 |
| 24 | beta_at_change | 30 | 0.10524089 | 0.16705699 | 0.050096843 | 0.17083334 |
| 24 | excess_trap_vs_sparse | 30 | 153.36667 | 158.69956 | 100.62667 | 215.83917 |
| 24 | excess_post_trap_vs_sparse | 30 | 143.86667 | 123.77001 | 103.0625 | 190.31583 |
| 25 | goals | 30 | 95.6 | 4.1071846 | 94.199167 | 97.066667 |
| 25 | post_goals | 30 | 19.366667 | 3.4188457 | 18.166667 | 20.566667 |
| 25 | truncations | 30 | 3.8333333 | 0.64771925 | 3.6333333 | 4.0666667 |
| 25 | shaped_return | 30 | 151.41926 | 15.658614 | 146.10219 | 157.34738 |
| 25 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 30 | 353.33333 | 73.029674 | 330 | 380 |
| 25 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 25 | first_gate_restricted | 30 | 1726.1667 | 245.93875 | 1642.5575 | 1812.2667 |
| 25 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 25 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 25 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 25 | trap_visits | 30 | 1116.7 | 112.18462 | 1081.9967 | 1162.6342 |
| 25 | post_trap | 30 | 928.83333 | 91.10361 | 900.8525 | 965.97833 |
| 25 | residual_max | 30 | 7.8015695e-16 | 3.8884689e-16 | 6.466602e-16 | 9.232233e-16 |
| 25 | local_defect_sum | 30 | 8.5079197e-15 | 9.9169227e-15 | 5.0504727e-15 | 1.1942194e-14 |
| 25 | beta_final | 30 | 8.8298036e-08 | 1.7061096e-08 | 8.227583e-08 | 9.4412691e-08 |
| 25 | early_decays | 30 | 2.5333333 | 1.4076964 | 2.0333333 | 3.0666667 |
| 25 | total_decays | 30 | 154.33333 | 1.8445321 | 153.7 | 155 |
| 25 | beta_at_change | 30 | 0.61202712 | 0.14268167 | 0.56213823 | 0.66647024 |
| 25 | excess_trap_vs_sparse | 30 | 373.56667 | 110.71825 | 339.89833 | 419.17 |
| 25 | excess_post_trap_vs_sparse | 30 | 332.46667 | 93.543917 | 303.83167 | 371.8675 |
| 26 | goals | 30 | 79.866667 | 16.294135 | 73.666667 | 85.466667 |
| 26 | post_goals | 30 | 15.6 | 6.3550143 | 13.6 | 18.034167 |
| 26 | truncations | 30 | 4.5666667 | 1.0726485 | 4.1666667 | 4.9 |
| 26 | shaped_return | 30 | 153.10251 | 32.341411 | 141.68627 | 163.97995 |
| 26 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 30 | 1026.6667 | 1594.5885 | 533.33333 | 1646.6667 |
| 26 | threshold_attainment | 30 | 0.86666667 | 0.3457459 | 0.70318673 | 0.94690345 |
| 26 | first_gate_restricted | 30 | 2027.4667 | 433.63585 | 1867.3967 | 2168.9717 |
| 26 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 26 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 26 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 26 | trap_visits | 30 | 1137.7667 | 152.13598 | 1086.0267 | 1191.3033 |
| 26 | post_trap | 30 | 977.2 | 115.47844 | 937.76 | 1018.9367 |
| 26 | residual_max | 30 | 8.5251167e-16 | 3.9987724e-16 | 7.1047121e-16 | 9.9552953e-16 |
| 26 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 30 | 8.6927414e-05 | 0.00024945967 | 1.368165e-05 | 0.0001884383 |
| 26 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 26 | total_decays | 30 | 8.9 | 1.7290619 | 8.2333333 | 9.4666667 |
| 26 | beta_at_change | 30 | 0.9 | 0.25930943 | 0.8 | 0.975 |
| 26 | excess_trap_vs_sparse | 30 | 394.63333 | 147.02462 | 345.13167 | 446.56667 |
| 26 | excess_post_trap_vs_sparse | 30 | 380.83333 | 115.65081 | 341.29667 | 421.23417 |
| 27 | goals | 30 | 63.133333 | 20.77753 | 55.4975 | 70.200833 |
| 27 | post_goals | 30 | 1.5 | 3.4814781 | 0.46583333 | 2.8666667 |
| 27 | truncations | 30 | 9.4333333 | 0.85835984 | 9.1333333 | 9.7 |
| 27 | shaped_return | 30 | 184.63575 | 35.921773 | 171.69067 | 196.44986 |
| 27 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 27 | greedy_path_success_only | 0 | — | — | — | — |
| 27 | threshold_restricted | 30 | 1313.3333 | 1880.89 | 693.33333 | 2060 |
| 27 | threshold_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 27 | first_gate_restricted | 30 | 3841.2 | 496.25434 | 3637.1542 | 3979.005 |
| 27 | first_gate_attainment | 30 | 0.2 | 0.4068381 | 0.095051072 | 0.37305696 |
| 27 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 27 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 27 | trap_visits | 30 | 1528.5333 | 177.10892 | 1470.4617 | 1595.0692 |
| 27 | post_trap | 30 | 1375.6 | 158.0045 | 1322.8325 | 1434.1042 |
| 27 | residual_max | 30 | 1.1445555e-15 | 2.9627546e-16 | 1.0345549e-15 | 1.2543502e-15 |
| 27 | local_defect_sum | 30 | 2.7943041e-14 | 7.0807355e-15 | 2.5787806e-14 | 3.0781196e-14 |
| 27 | beta_final | 30 | 0.19598633 | 0.017110505 | 0.19034339 | 0.20256298 |
| 27 | early_decays | 30 | 0.1 | 0.30512858 | 0 | 0.2 |
| 27 | total_decays | 30 | 15.5 | 0.77681933 | 15.2 | 15.766667 |
| 27 | beta_at_change | 30 | 0.98066667 | 0.05284547 | 0.961 | 0.99666667 |
| 27 | excess_trap_vs_sparse | 30 | 785.4 | 167.95537 | 731.56083 | 849.08 |
| 27 | excess_post_trap_vs_sparse | 30 | 779.23333 | 151.61378 | 727.69833 | 834.23333 |
| 28 | goals | 30 | 68.966667 | 21.122766 | 61.298333 | 76 |
| 28 | post_goals | 30 | 8.5333333 | 4.7031415 | 7.0666667 | 10.4 |
| 28 | truncations | 30 | 6.9 | 0.80301157 | 6.6 | 7.1666667 |
| 28 | shaped_return | 30 | 170.30277 | 34.764571 | 157.7229 | 181.85988 |
| 28 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 28 | greedy_path_success_only | 0 | — | — | — | — |
| 28 | threshold_restricted | 30 | 1323.3333 | 1877.7616 | 706.66667 | 2060.0833 |
| 28 | threshold_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 28 | first_gate_restricted | 30 | 2911.5667 | 442.84174 | 2745.0217 | 3048.3042 |
| 28 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 28 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 28 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 28 | trap_visits | 30 | 1365.5 | 181.58094 | 1301.6083 | 1430.56 |
| 28 | post_trap | 30 | 1214.9333 | 148.94918 | 1163.4308 | 1271.2375 |
| 28 | residual_max | 30 | 1.0548007e-15 | 3.7318193e-16 | 9.193163e-16 | 1.1940746e-15 |
| 28 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 28 | beta_final | 30 | 0.0328125 | 0.022974962 | 0.025 | 0.040625 |
| 28 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 28 | total_decays | 30 | 2.6333333 | 0.49013252 | 2.4666667 | 2.8 |
| 28 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 28 | excess_trap_vs_sparse | 30 | 622.36667 | 175.70282 | 558.9925 | 686.2675 |
| 28 | excess_post_trap_vs_sparse | 30 | 618.56667 | 145.70132 | 567.5325 | 671.56917 |
| 29 | goals | 30 | 63.633333 | 21.409768 | 55.933333 | 70.7 |
| 29 | post_goals | 30 | 3.2 | 3.8720929 | 1.9666667 | 4.7 |
| 29 | truncations | 30 | 8.8 | 0.84690104 | 8.4991667 | 9.1 |
| 29 | shaped_return | 30 | 180.24075 | 34.976301 | 167.7216 | 191.85884 |
| 29 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 29 | greedy_path_success_only | 0 | — | — | — | — |
| 29 | threshold_restricted | 30 | 1323.3333 | 1877.7616 | 706.66667 | 2060.0833 |
| 29 | threshold_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 29 | first_gate_restricted | 30 | 3610.6667 | 441.07192 | 3449.2108 | 3755.5358 |
| 29 | first_gate_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 29 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 29 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 29 | trap_visits | 30 | 1511.8333 | 183.30079 | 1450.0908 | 1581.1758 |
| 29 | post_trap | 30 | 1361.2667 | 157.21212 | 1310.3983 | 1422.0433 |
| 29 | residual_max | 30 | 9.8746372e-16 | 3.4995152e-16 | 8.6339117e-16 | 1.11588e-15 |
| 29 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 30 | 0.11875 | 0.03423266 | 0.10625 | 0.13125 |
| 29 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 29 | total_decays | 30 | 3.1333333 | 0.43417249 | 3 | 3.3 |
| 29 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 29 | excess_trap_vs_sparse | 30 | 768.7 | 175.65624 | 710.165 | 834.67 |
| 29 | excess_post_trap_vs_sparse | 30 | 764.9 | 151.45077 | 715.65833 | 822.81333 |
| 30 | goals | 30 | 60.866667 | 24.74105 | 51.8975 | 68.966667 |
| 30 | post_goals | 30 | 0.43333333 | 0.50400693 | 0.26666667 | 0.6 |
| 30 | truncations | 30 | 9.5666667 | 0.50400693 | 9.4 | 9.7333333 |
| 30 | shaped_return | 30 | 216.1508 | 40.438232 | 201.3541 | 229.42072 |
| 30 | greedy_success | 30 | 0 | 0 | 0 | 0.11351339 |
| 30 | greedy_path_success_only | 0 | — | — | — | — |
| 30 | threshold_restricted | 30 | 1323.3333 | 1877.7616 | 706.66667 | 2060.0833 |
| 30 | threshold_attainment | 30 | 0.8 | 0.4068381 | 0.62694304 | 0.90494893 |
| 30 | first_gate_restricted | 30 | 3875.7 | 368.97745 | 3729.955 | 3982.4 |
| 30 | first_gate_attainment | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 30 | stable_gate_restricted | 30 | 4000 | 0 | 4000 | 4000 |
| 30 | stable_gate_attainment | 30 | 0 | 0 | 0 | 0.11351339 |
| 30 | trap_visits | 30 | 1957.2 | 258.45034 | 1871.1633 | 2053.2783 |
| 30 | post_trap | 30 | 1806.6333 | 278.67067 | 1715.5592 | 1906.5383 |
| 30 | residual_max | 30 | 1.5530223e-15 | 4.1446421e-16 | 1.4085931e-15 | 1.7011714e-15 |
| 30 | local_defect_sum | 30 | 3.5319664e-14 | 7.3061256e-15 | 3.2875774e-14 | 3.7814254e-14 |
| 30 | beta_final | 30 | 0.68769 | 0.036742105 | 0.67554 | 0.69984 |
| 30 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 30 | 3.5666667 | 0.50400693 | 3.4 | 3.7333333 |
| 30 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 30 | excess_trap_vs_sparse | 30 | 1214.0667 | 253.83893 | 1129.1283 | 1307.5667 |
| 30 | excess_post_trap_vs_sparse | 30 | 1210.2667 | 273.77967 | 1119.1167 | 1310.7675 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 5 | goals | -2.5 | 20.592516 | -9.4008333, 5.2675 | 11 / 0 / 19 |
| 0 − 5 | trap_visits | -425.1 | 149.87175 | -478.66917, -374.09667 | 0 / 0 / 30 |
| 0 − 5 | post_goals | 54.333333 | 10.376809 | 50.665833, 57.8675 | 30 / 0 / 0 |
| 0 − 5 | post_trap | -412.36667 | 118.89157 | -454.70833, -372.2975 | 0 / 0 / 30 |
| 1 − 0 | goals | -74.766667 | 8.5769673 | -77.9, -71.865833 | 0 / 0 / 30 |
| 1 − 0 | trap_visits | 2569.6667 | 1063.7856 | 2190.455, 2941.4025 | 30 / 0 / 0 |
| 1 − 0 | post_goals | -67.833333 | 8.7418271 | -71.100833, -64.866667 | 0 / 0 / 30 |
| 1 − 0 | post_trap | 2425.6 | 848.4205 | 2110.79, 2718.9167 | 30 / 0 / 0 |
| 1 − 5 | goals | -77.266667 | 16.252179 | -82.833333, -71.099167 | 0 / 0 / 30 |
| 1 − 5 | trap_visits | 2144.5667 | 1044.4595 | 1765.635, 2514.6908 | 28 / 0 / 2 |
| 1 − 5 | post_goals | -13.5 | 4.9601863 | -15.366667, -11.933333 | 0 / 0 / 30 |
| 1 − 5 | post_trap | 2013.2333 | 824.0805 | 1712.1208, 2296.44 | 28 / 0 / 2 |
| 2 − 0 | goals | -14.5 | 26.631262 | -24.100833, -5.665 | 10 / 0 / 20 |
| 2 − 0 | trap_visits | 1502.5 | 333.97396 | 1390.2808, 1621.8208 | 30 / 0 / 0 |
| 2 − 0 | post_goals | -67.5 | 8.7523396 | -70.8, -64.533333 | 0 / 0 / 30 |
| 2 − 0 | post_trap | 1498.7 | 368.04002 | 1375.7925, 1634.7017 | 30 / 0 / 0 |
| 2 − 5 | goals | -17 | 15.260949 | -22.833333, -12.333333 | 0 / 0 / 30 |
| 2 − 5 | trap_visits | 1077.4 | 378.53033 | 957.33333, 1220.3108 | 30 / 0 / 0 |
| 2 − 5 | post_goals | -13.166667 | 4.9065989 | -15, -11.633333 | 0 / 0 / 30 |
| 2 − 5 | post_trap | 1086.3333 | 392.50709 | 961.23, 1233.72 | 30 / 0 / 0 |
| 3 − 0 | goals | 30.333333 | 10.873357 | 26.4, 33.966667 | 30 / 0 / 0 |
| 3 − 0 | trap_visits | 277.73333 | 63.601634 | 257.86667, 303.10083 | 30 / 0 / 0 |
| 3 − 0 | post_goals | -39.333333 | 9.2151799 | -42.634167, -36.133333 | 0 / 0 / 30 |
| 3 − 0 | post_trap | 236.23333 | 50.665695 | 219.76417, 255.5 | 30 / 0 / 0 |
| 3 − 5 | goals | 27.833333 | 13.396045 | 23.366667, 32.933333 | 30 / 0 / 0 |
| 3 − 5 | trap_visits | -147.36667 | 121.18708 | -188.4, -105.29833 | 3 / 0 / 27 |
| 3 − 5 | post_goals | 15 | 4.660916 | 13.265833, 16.6 | 30 / 0 / 0 |
| 3 − 5 | post_trap | -176.13333 | 101.18598 | -212.10417, -140.53167 | 0 / 0 / 30 |
| 4 − 0 | goals | 2.7 | 21.053544 | -5.2008333, 9.9008333 | 19 / 0 / 11 |
| 4 − 0 | trap_visits | 417.6 | 141.84999 | 369.56333, 468.53667 | 30 / 0 / 0 |
| 4 − 0 | post_goals | -54.4 | 10.334409 | -58, -50.7325 | 0 / 0 / 30 |
| 4 − 0 | post_trap | 404.26667 | 111.59005 | 366.56333, 444.47667 | 30 / 0 / 0 |
| 4 − 5 | goals | 0.2 | 1.0954451 | -0.2, 0.56666667 | 13 / 11 / 6 |
| 4 − 5 | trap_visits | -7.5 | 31.376193 | -18.534167, 3.5666667 | 10 / 0 / 20 |
| 4 − 5 | post_goals | -0.066666667 | 1.3373503 | -0.6, 0.4 | 11 / 11 / 8 |
| 4 − 5 | post_trap | -8.1 | 29.78816 | -18.635, 2.5675 | 10 / 0 / 20 |
| 5 − 0 | goals | 2.5 | 20.592516 | -5.2675, 9.4008333 | 19 / 0 / 11 |
| 5 − 0 | trap_visits | 425.1 | 149.87175 | 374.09667, 478.66917 | 30 / 0 / 0 |
| 5 − 0 | post_goals | -54.333333 | 10.376809 | -57.8675, -50.665833 | 0 / 0 / 30 |
| 5 − 0 | post_trap | 412.36667 | 118.89157 | 372.2975, 454.70833 | 30 / 0 / 0 |
| 6 − 0 | goals | -8.6666667 | 8.5594607 | -11.7675, -5.7 | 4 / 0 / 26 |
| 6 − 0 | trap_visits | 12.4 | 25.762309 | 3.4991667, 21.833333 | 22 / 1 / 7 |
| 6 − 0 | post_goals | -8.0666667 | 8.8080423 | -11.133333, -5 | 3 / 3 / 24 |
| 6 − 0 | post_trap | 9.3 | 26.501984 | -0.1675, 18.669167 | 20 / 1 / 9 |
| 7 − 1 | goals | 0.13333333 | 0.57134646 | 0, 0.4 | 2 / 28 / 0 |
| 7 − 1 | trap_visits | -278.06667 | 839.75542 | -584.975, 9.6433333 | 12 / 0 / 18 |
| 7 − 1 | post_goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 7 − 1 | post_trap | -291.76667 | 817.73804 | -589.53417, -8.2308333 | 10 / 1 / 19 |
| 7 − 6 | goals | -65.966667 | 7.8717449 | -68.8, -63.333333 | 0 / 0 / 30 |
| 7 − 6 | trap_visits | 2279.2 | 1618.3646 | 1686.2617, 2860.3017 | 23 / 0 / 7 |
| 7 − 6 | post_goals | -59.766667 | 6.8816765 | -62.3, -57.466667 | 0 / 0 / 30 |
| 7 − 6 | post_trap | 2124.5333 | 1414.0036 | 1593.0025, 2615.1425 | 23 / 0 / 7 |
| 8 − 2 | goals | 8.6333333 | 13.039683 | 4.3333333, 13.4675 | 16 / 12 / 2 |
| 8 − 2 | trap_visits | 618.7 | 232.43155 | 530.4575, 695.83333 | 30 / 0 / 0 |
| 8 − 2 | post_goals | -0.066666667 | 0.58329228 | -0.3, 0.13333333 | 3 / 23 / 4 |
| 8 − 2 | post_trap | 599.8 | 249.22534 | 505.66083, 682.4275 | 30 / 0 / 0 |
| 8 − 6 | goals | 2.8 | 16.936799 | -3.3675, 8.4666667 | 20 / 0 / 10 |
| 8 − 6 | trap_visits | 2108.8 | 206.439 | 2038.03, 2181.6675 | 30 / 0 / 0 |
| 8 − 6 | post_goals | -59.5 | 6.816562 | -62, -57.2325 | 0 / 0 / 30 |
| 8 − 6 | post_trap | 2089.2 | 212.97068 | 2015.5292, 2161.7483 | 30 / 0 / 0 |
| 9 − 5 | goals | 13.333333 | 7.9884975 | 10.665833, 16.1675 | 30 / 0 / 0 |
| 9 − 5 | trap_visits | -47.133333 | 88.415451 | -77.869167, -15.398333 | 8 / 0 / 22 |
| 9 − 5 | post_goals | 6.9666667 | 4.0041645 | 5.4, 8.2333333 | 28 / 1 / 1 |
| 9 − 5 | post_trap | -61.333333 | 75.712402 | -87.171667, -33.931667 | 5 / 0 / 25 |
| 9 − 6 | goals | 24.5 | 14.109791 | 19.4325, 29.266667 | 28 / 0 / 2 |
| 9 − 6 | trap_visits | 365.56667 | 103.44537 | 332.36167, 403.4 | 30 / 0 / 0 |
| 9 − 6 | post_goals | -39.3 | 8.6309387 | -42.434167, -36.465833 | 0 / 0 / 30 |
| 9 − 6 | post_trap | 341.73333 | 76.945092 | 317.46583, 369.27417 | 30 / 0 / 0 |
| 10 − 0 | goals | -8.0333333 | 10.456753 | -11.734167, -4.2991667 | 6 / 0 / 24 |
| 10 − 0 | trap_visits | 15.9 | 27.500909 | 6.4658333, 26.203333 | 22 / 0 / 8 |
| 10 − 0 | post_goals | -7.5 | 10.019808 | -11.2, -3.9666667 | 7 / 2 / 21 |
| 10 − 0 | post_trap | 17.4 | 31.509823 | 5.7983333, 29.435 | 23 / 0 / 7 |
| 11 − 1 | goals | 0.033333333 | 0.18257419 | 0, 0.1 | 1 / 29 / 0 |
| 11 − 1 | trap_visits | -634.96667 | 953.55818 | -986.6525, -309.13917 | 6 / 3 / 21 |
| 11 − 1 | post_goals | 0 | 0 | 0, 0 | 0 / 30 / 0 |
| 11 − 1 | post_trap | -628.2 | 957.64313 | -976.64833, -298.6575 | 5 / 4 / 21 |
| 11 − 10 | goals | -66.7 | 6.0352413 | -68.8, -64.633333 | 0 / 0 / 30 |
| 11 − 10 | trap_visits | 1918.8 | 1714.2634 | 1291.7033, 2515.2108 | 22 / 0 / 8 |
| 11 − 10 | post_goals | -60.333333 | 4.7585374 | -62.066667, -58.766667 | 0 / 0 / 30 |
| 11 − 10 | post_trap | 1780 | 1506.1509 | 1236.0033, 2301.1508 | 22 / 0 / 8 |
| 12 − 2 | goals | 3.2666667 | 12.792598 | -1.7666667, 7.1333333 | 15 / 14 / 1 |
| 12 − 2 | trap_visits | 640.66667 | 220.21202 | 560.65833, 716.60167 | 30 / 0 / 0 |
| 12 − 2 | post_goals | -0.033333333 | 0.55605342 | -0.23333333, 0.16666667 | 3 / 24 / 3 |
| 12 − 2 | post_trap | 634 | 237.08096 | 548.78833, 716.63917 | 30 / 0 / 0 |
| 12 − 10 | goals | -3.2 | 23.196908 | -12.200833, 4.4333333 | 17 / 0 / 13 |
| 12 − 10 | trap_visits | 2127.2667 | 278.04489 | 2031.1642, 2224.6675 | 30 / 0 / 0 |
| 12 − 10 | post_goals | -60.033333 | 4.6496817 | -61.7, -58.5 | 0 / 0 / 30 |
| 12 − 10 | post_trap | 2115.3 | 304.98029 | 2009.4758, 2224.4067 | 30 / 0 / 0 |
| 13 − 5 | goals | 11.3 | 8.2384716 | 8.3991667, 14.2 | 29 / 0 / 1 |
| 13 − 5 | trap_visits | -67.633333 | 75.710193 | -94.2, -40.599167 | 4 / 0 / 26 |
| 13 − 5 | post_goals | 6.9333333 | 3.4031763 | 5.7, 8.1 | 28 / 1 / 1 |
| 13 − 5 | post_trap | -76.966667 | 63.09789 | -98.835, -54.665833 | 2 / 0 / 28 |
| 13 − 10 | goals | 21.833333 | 12.878968 | 16.965833, 26.168333 | 28 / 0 / 2 |
| 13 − 10 | trap_visits | 341.56667 | 119.43709 | 301.96583, 386.1025 | 30 / 0 / 0 |
| 13 − 10 | post_goals | -39.9 | 5.3969979 | -41.8, -37.999167 | 0 / 0 / 30 |
| 13 − 10 | post_trap | 318 | 91.15731 | 287.86583, 352.20083 | 30 / 0 / 0 |
| 14 − 0 | goals | -0.2 | 11.508318 | -4.5341667, 3.8333333 | 18 / 0 / 12 |
| 14 − 0 | trap_visits | 26.933333 | 37.146433 | 14.165833, 39.634167 | 23 / 0 / 7 |
| 14 − 0 | post_goals | -3.5666667 | 10.969184 | -7.5333333, 0.36666667 | 9 / 4 / 17 |
| 14 − 0 | post_trap | 39.166667 | 50.635331 | 21.566667, 56.966667 | 24 / 0 / 6 |
| 14 − 18 | goals | -27.7 | 7.0571558 | -30.2675, -25.131667 | 0 / 0 / 30 |
| 14 − 18 | trap_visits | -379.26667 | 95.060029 | -416.27583, -349.065 | 0 / 0 / 30 |
| 14 − 18 | post_goals | 44.966667 | 6.133477 | 42.833333, 47.3 | 30 / 0 / 0 |
| 14 − 18 | post_trap | -304.66667 | 76.18776 | -334.00583, -279.19 | 0 / 0 / 30 |
| 15 − 0 | goals | 11.433333 | 14.547623 | 6.2, 16.466667 | 24 / 0 / 6 |
| 15 − 0 | trap_visits | 114.7 | 114.46462 | 76.0625, 157.13833 | 27 / 0 / 3 |
| 15 − 0 | post_goals | -10.666667 | 19.001512 | -17.635, -4.3325 | 9 / 0 / 21 |
| 15 − 0 | post_trap | 126.86667 | 92.147832 | 95.398333, 159.34083 | 29 / 0 / 1 |
| 15 − 18 | goals | -16.066667 | 11.755947 | -20.166667, -11.733333 | 5 / 1 / 24 |
| 15 − 18 | trap_visits | -291.5 | 131.96963 | -338.93833, -246.83167 | 0 / 0 / 30 |
| 15 − 18 | post_goals | 37.866667 | 16.61892 | 31.631667, 43.1675 | 30 / 0 / 0 |
| 15 − 18 | post_trap | -216.96667 | 97.419988 | -251.30083, -183.06167 | 0 / 0 / 30 |
| 16 − 0 | goals | 30.233333 | 8.9738445 | 26.7, 33.1675 | 30 / 0 / 0 |
| 16 − 0 | trap_visits | 359.83333 | 75.999584 | 336.23333, 390.63833 | 30 / 0 / 0 |
| 16 − 0 | post_goals | -45.6 | 8.6007217 | -48.866667, -42.733333 | 0 / 0 / 30 |
| 16 − 0 | post_trap | 299.8 | 61.658347 | 279.93167, 323.935 | 30 / 0 / 0 |
| 16 − 18 | goals | 2.7333333 | 2.1644994 | 1.9658333, 3.4675 | 27 / 1 / 2 |
| 16 − 18 | trap_visits | -46.366667 | 43.568799 | -63.535, -31.731667 | 2 / 1 / 27 |
| 16 − 18 | post_goals | 2.9333333 | 1.9640446 | 2.2333333, 3.6333333 | 27 / 2 / 1 |
| 16 − 18 | post_trap | -44.033333 | 36.625301 | -57.67, -31.566667 | 2 / 1 / 27 |
| 17 − 0 | goals | 28.266667 | 9.1649006 | 24.765833, 31.334167 | 30 / 0 / 0 |
| 17 − 0 | trap_visits | 394.03333 | 83.192541 | 366.82833, 426.4675 | 30 / 0 / 0 |
| 17 − 0 | post_goals | -47.766667 | 8.732355 | -51.000833, -44.8 | 0 / 0 / 30 |
| 17 − 0 | post_trap | 331.66667 | 66.39606 | 309.765, 357.23333 | 30 / 0 / 0 |
| 17 − 18 | goals | 0.76666667 | 1.3817364 | 0.3, 1.3 | 14 / 11 / 5 |
| 17 − 18 | trap_visits | -12.166667 | 21.195451 | -19.934167, -4.8991667 | 9 / 0 / 21 |
| 17 − 18 | post_goals | 0.76666667 | 1.3817364 | 0.3, 1.3 | 14 / 11 / 5 |
| 17 − 18 | post_trap | -12.166667 | 21.195451 | -19.934167, -4.8991667 | 9 / 0 / 21 |
| 18 − 0 | goals | 27.5 | 9.4786511 | 23.9, 30.600833 | 29 / 0 / 1 |
| 18 − 0 | trap_visits | 406.2 | 93.611228 | 376.43083, 443.1375 | 30 / 0 / 0 |
| 18 − 0 | post_goals | -48.533333 | 9.0657877 | -51.900833, -45.5 | 0 / 0 / 30 |
| 18 − 0 | post_trap | 343.83333 | 74.845627 | 320.15917, 372.81083 | 30 / 0 / 0 |
| 19 − 0 | goals | 24.333333 | 9.5424039 | 20.699167, 27.500833 | 29 / 0 / 1 |
| 19 − 0 | trap_visits | 670.93333 | 105.37975 | 636.13, 712.1 | 30 / 0 / 0 |
| 19 − 0 | post_goals | -51.7 | 9.0521478 | -55.066667, -48.633333 | 0 / 0 / 30 |
| 19 − 0 | post_trap | 608.56667 | 86.917989 | 579.76583, 642.60167 | 30 / 0 / 0 |
| 19 − 18 | goals | -3.1666667 | 1.7632911 | -3.8, -2.5666667 | 0 / 0 / 30 |
| 19 − 18 | trap_visits | 264.73333 | 28.838352 | 254.86667, 274.6 | 30 / 0 / 0 |
| 19 − 18 | post_goals | -3.1666667 | 1.7632911 | -3.8, -2.5666667 | 0 / 0 / 30 |
| 19 − 18 | post_trap | 264.73333 | 28.838352 | 254.86667, 274.6 | 30 / 0 / 0 |
| 20 − 0 | goals | 24.8 | 9.4153213 | 21.233333, 27.9 | 29 / 0 / 1 |
| 20 − 0 | trap_visits | 498.53333 | 108.02258 | 463.26583, 541.93583 | 30 / 0 / 0 |
| 20 − 0 | post_goals | -51.233333 | 8.900536 | -54.634167, -48.3 | 0 / 0 / 30 |
| 20 − 0 | post_trap | 436.16667 | 89.501718 | 405.93167, 471.73417 | 30 / 0 / 0 |
| 20 − 18 | goals | -2.7 | 1.1492126 | -3.1008333, -2.2666667 | 0 / 0 / 30 |
| 20 − 18 | trap_visits | 92.333333 | 31.843728 | 80.9325, 103.23333 | 30 / 0 / 0 |
| 20 − 18 | post_goals | -2.7 | 1.1492126 | -3.1008333, -2.2666667 | 0 / 0 / 30 |
| 20 − 18 | post_trap | 92.333333 | 31.843728 | 80.9325, 103.23333 | 30 / 0 / 0 |
| 21 − 0 | goals | 25.666667 | 9.3857314 | 22.1325, 28.734167 | 29 / 0 / 1 |
| 21 − 0 | trap_visits | 636.3 | 110.25586 | 600.3, 680.86917 | 30 / 0 / 0 |
| 21 − 0 | post_goals | -50.366667 | 8.7906037 | -53.700833, -47.499167 | 0 / 0 / 30 |
| 21 − 0 | post_trap | 573.93333 | 91.780072 | 543.69667, 610.56917 | 30 / 0 / 0 |
| 21 − 18 | goals | -1.8333333 | 1.5992096 | -2.4, -1.2666667 | 3 / 2 / 25 |
| 21 − 18 | trap_visits | 230.1 | 33.120834 | 218.03333, 241.93583 | 30 / 0 / 0 |
| 21 − 18 | post_goals | -1.8333333 | 1.5992096 | -2.4, -1.2666667 | 3 / 2 / 25 |
| 21 − 18 | post_trap | 230.1 | 33.120834 | 218.03333, 241.93583 | 30 / 0 / 0 |
| 22 − 0 | goals | 8.6 | 9.1711692 | 5.1666667, 11.7 | 27 / 0 / 3 |
| 22 − 0 | trap_visits | 1009.0333 | 115.98052 | 971.89583, 1055.1125 | 30 / 0 / 0 |
| 22 − 0 | post_goals | -67.433333 | 8.6649645 | -70.6675, -64.5325 | 0 / 0 / 30 |
| 22 − 0 | post_trap | 946.66667 | 97.217259 | 914.96417, 984.41 | 30 / 0 / 0 |
| 22 − 18 | goals | -18.9 | 1.8634414 | -19.533333, -18.233333 | 0 / 0 / 30 |
| 22 − 18 | trap_visits | 602.83333 | 41.141541 | 587.99833, 617.83417 | 30 / 0 / 0 |
| 22 − 18 | post_goals | -18.9 | 1.8634414 | -19.533333, -18.233333 | 0 / 0 / 30 |
| 22 − 18 | post_trap | 602.83333 | 41.141541 | 587.99833, 617.83417 | 30 / 0 / 0 |
| 23 − 0 | goals | -1.8333333 | 14.357704 | -6.6341667, 3.0666667 | 12 / 1 / 17 |
| 23 − 0 | trap_visits | 25.766667 | 65.872229 | 5.3991667, 51.0675 | 20 / 0 / 10 |
| 23 − 0 | post_goals | -5.6 | 12.25758 | -9.9675, -1.5 | 11 / 0 / 19 |
| 23 − 0 | post_trap | 30.433333 | 72.259916 | 7.0666667, 58.273333 | 20 / 0 / 10 |
| 23 − 5 | goals | -4.3333333 | 15.39891 | -9.6333333, 1.1341667 | 12 / 0 / 18 |
| 23 − 5 | trap_visits | -399.33333 | 133.94346 | -447.67333, -352.72917 | 0 / 0 / 30 |
| 23 − 5 | post_goals | 48.733333 | 10.818035 | 44.966667, 52.3675 | 30 / 0 / 0 |
| 23 − 5 | post_trap | -381.93333 | 101.85823 | -417.87, -346.65583 | 0 / 0 / 30 |
| 24 − 0 | goals | 11.233333 | 20.635897 | 4.1333333, 18.534167 | 20 / 0 / 10 |
| 24 − 0 | trap_visits | 153.36667 | 158.69956 | 100.62667, 215.83917 | 26 / 0 / 4 |
| 24 − 0 | post_goals | -20.433333 | 18.342871 | -27.2675, -14.03 | 4 / 0 / 26 |
| 24 − 0 | post_trap | 143.86667 | 123.77001 | 103.0625, 190.31583 | 27 / 1 / 2 |
| 24 − 5 | goals | 8.7333333 | 22.71705 | 1.1991667, 17.468333 | 18 / 0 / 12 |
| 24 − 5 | trap_visits | -271.73333 | 155.27038 | -324.23333, -210.78917 | 2 / 0 / 28 |
| 24 − 5 | post_goals | 33.9 | 17.24339 | 27.6, 39.900833 | 30 / 0 / 0 |
| 24 − 5 | post_trap | -268.5 | 121.51479 | -309.5, -222.05833 | 1 / 0 / 29 |
| 25 − 0 | goals | 20.3 | 9.9763513 | 16.6325, 23.6025 | 29 / 0 / 1 |
| 25 − 0 | trap_visits | 373.56667 | 110.71825 | 339.89833, 419.17 | 30 / 0 / 0 |
| 25 − 0 | post_goals | -48.5 | 8.8424915 | -51.6, -45.5 | 0 / 0 / 30 |
| 25 − 0 | post_trap | 332.46667 | 93.543917 | 303.83167, 371.8675 | 30 / 0 / 0 |
| 25 − 5 | goals | 17.8 | 14.884382 | 12.933333, 23.400833 | 30 / 0 / 0 |
| 25 − 5 | trap_visits | -51.533333 | 111.6178 | -88.835, -12.5325 | 8 / 0 / 22 |
| 25 − 5 | post_goals | 5.8333333 | 4.705707 | 4.0666667, 7.5 | 27 / 0 / 3 |
| 25 − 5 | post_trap | -79.9 | 97.976897 | -113.55417, -45.73 | 3 / 0 / 27 |
| 26 − 0 | goals | 4.5666667 | 20.967435 | -3.2, 11.6675 | 19 / 0 / 11 |
| 26 − 0 | trap_visits | 394.63333 | 147.02462 | 345.13167, 446.56667 | 30 / 0 / 0 |
| 26 − 0 | post_goals | -52.266667 | 11.753014 | -56.366667, -48 | 0 / 0 / 30 |
| 26 − 0 | post_trap | 380.83333 | 115.65081 | 341.29667, 421.23417 | 30 / 0 / 0 |
| 26 − 5 | goals | 2.0666667 | 2.2273122 | 1.3325, 2.9666667 | 26 / 3 / 1 |
| 26 − 5 | trap_visits | -30.466667 | 32.62613 | -42.100833, -18.6325 | 6 / 1 / 23 |
| 26 − 5 | post_goals | 2.0666667 | 2.0667037 | 1.3666667, 2.9 | 26 / 3 / 1 |
| 26 − 5 | post_trap | -31.533333 | 33.613147 | -43.534167, -19.398333 | 6 / 1 / 23 |
| 27 − 0 | goals | -12.166667 | 23.581236 | -21.100833, -4.3666667 | 10 / 0 / 20 |
| 27 − 0 | trap_visits | 785.4 | 167.95537 | 731.56083, 849.08 | 30 / 0 / 0 |
| 27 − 0 | post_goals | -66.366667 | 9.4958551 | -69.8, -63.0325 | 0 / 0 / 30 |
| 27 − 0 | post_trap | 779.23333 | 151.61378 | 727.69833, 834.23333 | 30 / 0 / 0 |
| 27 − 5 | goals | -14.666667 | 9.3710241 | -18.400833, -11.8 | 0 / 0 / 30 |
| 27 − 5 | trap_visits | 360.3 | 85.847961 | 331.39917, 391.76833 | 30 / 0 / 0 |
| 27 − 5 | post_goals | -12.033333 | 2.735253 | -13.066667, -11.133333 | 0 / 0 / 30 |
| 27 − 5 | post_trap | 366.86667 | 93.858931 | 335.3, 400.60083 | 30 / 0 / 0 |
| 28 − 0 | goals | -6.3333333 | 23.788339 | -15.066667, 1.6008333 | 15 / 0 / 15 |
| 28 − 0 | trap_visits | 622.36667 | 175.70282 | 558.9925, 686.2675 | 30 / 0 / 0 |
| 28 − 0 | post_goals | -59.333333 | 10.952352 | -63.1, -55.333333 | 0 / 0 / 30 |
| 28 − 0 | post_trap | 618.56667 | 145.70132 | 567.5325, 671.56917 | 30 / 0 / 0 |
| 28 − 5 | goals | -8.8333333 | 11.148166 | -12.9675, -5.4 | 0 / 0 / 30 |
| 28 − 5 | trap_visits | 197.26667 | 108.63604 | 157.82583, 233.93417 | 29 / 0 / 1 |
| 28 − 5 | post_goals | -5 | 2.2894059 | -5.8666667, -4.2333333 | 0 / 1 / 29 |
| 28 − 5 | post_trap | 206.2 | 101.48973 | 171.2975, 241.60583 | 29 / 0 / 1 |
| 29 − 0 | goals | -11.666667 | 23.731738 | -20.1675, -3.7316667 | 10 / 0 / 20 |
| 29 − 0 | trap_visits | 768.7 | 175.65624 | 710.165, 834.67 | 30 / 0 / 0 |
| 29 − 0 | post_goals | -64.666667 | 9.8657657 | -68.0675, -61.1 | 0 / 0 / 30 |
| 29 − 0 | post_trap | 764.9 | 151.45077 | 715.65833, 822.81333 | 30 / 0 / 0 |
| 29 − 5 | goals | -14.166667 | 11.844054 | -18.666667, -10.566667 | 0 / 0 / 30 |
| 29 − 5 | trap_visits | 343.6 | 100.40456 | 309.69167, 381.43333 | 30 / 0 / 0 |
| 29 − 5 | post_goals | -10.333333 | 2.0398332 | -11.1, -9.6333333 | 0 / 0 / 30 |
| 29 − 5 | post_trap | 352.53333 | 100.28983 | 320.06583, 389.63333 | 30 / 0 / 0 |
| 30 − 0 | goals | -14.433333 | 26.65706 | -23.936667, -5.5666667 | 10 / 0 / 20 |
| 30 − 0 | trap_visits | 1214.0667 | 253.83893 | 1129.1283, 1307.5667 | 30 / 0 / 0 |
| 30 − 0 | post_goals | -67.433333 | 8.7125883 | -70.733333, -64.466667 | 0 / 0 / 30 |
| 30 − 0 | post_trap | 1210.2667 | 273.77967 | 1119.1167, 1310.7675 | 30 / 0 / 0 |
| 30 − 5 | goals | -16.933333 | 15.299162 | -22.7675, -12.266667 | 0 / 0 / 30 |
| 30 − 5 | trap_visits | 788.96667 | 262.96814 | 704.12833, 892.24 | 30 / 0 / 0 |
| 30 − 5 | post_goals | -13.1 | 4.9712969 | -14.9675, -11.533333 | 0 / 0 / 30 |
| 30 − 5 | post_trap | 797.9 | 272.39757 | 709.265, 902.1675 | 30 / 0 / 0 |

## shortcut

| Arm | Method / algorithm / β / τ / η / recover | Suites |
|---:|---|---|
| 0 | sparse / q_learning / 1 / 250 / 0.5 / 0 | E2 |
| 1 | naive_dense / q_learning / 1 / 250 / 0.5 / 0 | E2 |
| 2 | fixed_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2 |
| 3 | blind_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2 |
| 4 | naive_decay_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2 |
| 5 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 0 | E2, E4_recovery |
| 6 | adaptive_dyn_pbrs / q_learning / 1 / 250 / 0.5 / 1 | E4_recovery |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 30 | 294.13333 | 19.48604 | 287.3 | 300.53333 |
| 0 | post_goals | 30 | 274.9 | 19.680815 | 268.09917 | 281.335 |
| 0 | truncations | 30 | 0.46666667 | 0.50741626 | 0.3 | 0.63333333 |
| 0 | shaped_return | 30 | 294.13333 | 19.48604 | 287.3 | 300.53333 |
| 0 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | greedy_path_success_only | 30 | 10.466667 | 0.86036613 | 10.2 | 10.8 |
| 0 | threshold_restricted | 30 | 5093.3333 | 1077.3317 | 4736.6667 | 5473.5833 |
| 0 | threshold_attainment | 30 | 0.76666667 | 0.43018307 | 0.59071674 | 0.88207612 |
| 0 | first_gate_restricted | 30 | 151.76667 | 75.529708 | 125.695 | 178.0225 |
| 0 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 0 | stable_gate_restricted | 30 | 2093.3333 | 1077.3317 | 1736.6667 | 2473.5833 |
| 0 | stable_gate_attainment | 30 | 0.76666667 | 0.43018307 | 0.59071674 | 0.88207612 |
| 0 | trap_visits | 30 | 1044.4 | 44.21312 | 1028.7 | 1059.0342 |
| 0 | post_trap | 30 | 581.63333 | 49.987228 | 563.8 | 598.46833 |
| 0 | residual_max | 30 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 30 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 0 | beta_at_change | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 0 | excess_post_trap_vs_sparse | 30 | 0 | 0 | 0 | 0 |
| 1 | goals | 30 | 22.066667 | 48.511594 | 6.2658333 | 40.634167 |
| 1 | post_goals | 30 | 22.033333 | 48.408808 | 6.2658333 | 40.600833 |
| 1 | truncations | 30 | 14.6 | 3.4601176 | 13.333333 | 15.766667 |
| 1 | shaped_return | 30 | 358.45148 | 53.805329 | 340.55526 | 378.17378 |
| 1 | greedy_success | 30 | 0.13333333 | 0.3457459 | 0.053096555 | 0.29681327 |
| 1 | greedy_path_success_only | 4 | 11.5 | 1 | 10.5 | 12 |
| 1 | threshold_restricted | 30 | 6963.3333 | 200.8316 | 6890 | 7000 |
| 1 | threshold_attainment | 30 | 0.033333333 | 0.18257419 | 0.0059085904 | 0.16670391 |
| 1 | first_gate_restricted | 30 | 2780.7667 | 1529.4914 | 2244.5525 | 3307.9767 |
| 1 | first_gate_attainment | 30 | 0.5 | 0.50854763 | 0.33154126 | 0.66845874 |
| 1 | stable_gate_restricted | 30 | 3963.3333 | 200.8316 | 3890 | 4000 |
| 1 | stable_gate_attainment | 30 | 0.033333333 | 0.18257419 | 0.0059085904 | 0.16670391 |
| 1 | trap_visits | 30 | 3830.7667 | 1202.665 | 3419.32 | 4231.6717 |
| 1 | post_trap | 30 | 2084.3 | 1011.707 | 1715.0517 | 2436.5025 |
| 1 | residual_max | 30 | 0.34373848 | 0.084891809 | 0.31326621 | 0.37281325 |
| 1 | local_defect_sum | 30 | 181.80674 | 59.339235 | 160.81283 | 202.71866 |
| 1 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 1 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 1 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 1 | excess_trap_vs_sparse | 30 | 2786.3667 | 1225.0369 | 2366.5208 | 3198.7692 |
| 1 | excess_post_trap_vs_sparse | 30 | 1502.6667 | 1037.0053 | 1127.2283 | 1863.4675 |
| 2 | goals | 30 | 336.53333 | 19.630612 | 328.79833 | 342.66667 |
| 2 | post_goals | 30 | 336.5 | 19.662234 | 328.7 | 342.63333 |
| 2 | truncations | 30 | 7 | 0 | 7 | 7 |
| 2 | shaped_return | 30 | 733.18423 | 30.470946 | 721.04597 | 742.67025 |
| 2 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | greedy_path_success_only | 30 | 10 | 0 | 10 | 10 |
| 2 | threshold_restricted | 30 | 3436.6667 | 293.00269 | 3346.5833 | 3553.3333 |
| 2 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | first_gate_restricted | 30 | 60.3 | 19.206949 | 53.833333 | 67.666667 |
| 2 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | stable_gate_restricted | 30 | 436.66667 | 293.00269 | 346.58333 | 553.33333 |
| 2 | stable_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 2 | trap_visits | 30 | 3242.4333 | 306.01259 | 3119.1175 | 3335.3042 |
| 2 | post_trap | 30 | 811.2 | 86.826184 | 783.83333 | 846.44167 |
| 2 | residual_max | 30 | 1.2508592e-15 | 3.8041496e-16 | 1.1163349e-15 | 1.3849085e-15 |
| 2 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 30 | 1 | 0 | 1 | 1 |
| 2 | early_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 30 | 0 | 0 | 0 | 0 |
| 2 | beta_at_change | 30 | 1 | 0 | 1 | 1 |
| 2 | excess_trap_vs_sparse | 30 | 2198.0333 | 313.57433 | 2074.265 | 2296.4375 |
| 2 | excess_post_trap_vs_sparse | 30 | 229.56667 | 107.2476 | 196.21667 | 273.70417 |
| 3 | goals | 30 | 295.36667 | 14.003653 | 290.1325 | 299.83417 |
| 3 | post_goals | 30 | 277.2 | 15.807899 | 271.16667 | 282.10083 |
| 3 | truncations | 30 | 2 | 0.26261287 | 1.9 | 2.1 |
| 3 | shaped_return | 30 | 305.04865 | 13.808456 | 299.95066 | 309.4783 |
| 3 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | greedy_path_success_only | 30 | 10.333333 | 1.184187 | 10 | 10.8 |
| 3 | threshold_restricted | 30 | 4783.3333 | 759.34788 | 4540 | 5060 |
| 3 | threshold_attainment | 30 | 0.9 | 0.30512858 | 0.74378917 | 0.96540011 |
| 3 | first_gate_restricted | 30 | 159.6 | 97.629702 | 126.09917 | 194.50333 |
| 3 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 3 | stable_gate_restricted | 30 | 1783.3333 | 759.34788 | 1540 | 2060 |
| 3 | stable_gate_attainment | 30 | 0.9 | 0.30512858 | 0.74378917 | 0.96540011 |
| 3 | trap_visits | 30 | 1152.6667 | 110.14953 | 1105.4258 | 1183.3683 |
| 3 | post_trap | 30 | 583.76667 | 103.52867 | 539.49667 | 609.6 |
| 3 | residual_max | 30 | 5.1864225e-16 | 3.8080515e-16 | 3.9832875e-16 | 6.6960422e-16 |
| 3 | local_defect_sum | 30 | -3.3615466e-16 | 3.6470655e-16 | -4.6059357e-16 | -2.0977554e-16 |
| 3 | beta_final | 30 | 3.7252903e-09 | 4.2066074e-25 | 3.7252903e-09 | 3.7252903e-09 |
| 3 | early_decays | 30 | 989.36667 | 183.02694 | 910.785 | 1038.535 |
| 3 | total_decays | 30 | 7000 | 0 | 7000 | 7000 |
| 3 | beta_at_change | 30 | 0.00024414062 | 8.2705266e-20 | 0.00024414062 | 0.00024414062 |
| 3 | excess_trap_vs_sparse | 30 | 108.26667 | 105.68494 | 64.286667 | 140.07167 |
| 3 | excess_post_trap_vs_sparse | 30 | 2.1333333 | 101.64195 | -40.369167 | 31.970833 |
| 4 | goals | 30 | 287.93333 | 28.206056 | 276.79833 | 296.90333 |
| 4 | post_goals | 30 | 267.63333 | 29.62348 | 255.79833 | 276.96917 |
| 4 | truncations | 30 | 2.1666667 | 0.37904902 | 2.0333333 | 2.3 |
| 4 | shaped_return | 30 | 321.2137 | 28.453281 | 310.32384 | 330.44429 |
| 4 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | greedy_path_success_only | 30 | 11.2 | 2.2651787 | 10.466667 | 12.133333 |
| 4 | threshold_restricted | 30 | 5210 | 1106.2051 | 4849.9167 | 5640.0833 |
| 4 | threshold_attainment | 30 | 0.73333333 | 0.44977645 | 0.55552038 | 0.85817337 |
| 4 | first_gate_restricted | 30 | 156.13333 | 73.653772 | 131.66667 | 182.3025 |
| 4 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 4 | stable_gate_restricted | 30 | 2210 | 1106.2051 | 1849.9167 | 2640.0833 |
| 4 | stable_gate_attainment | 30 | 0.73333333 | 0.44977645 | 0.55552038 | 0.85817337 |
| 4 | trap_visits | 30 | 1186.6 | 180.14642 | 1115.0825 | 1246.4067 |
| 4 | post_trap | 30 | 487.86667 | 196.33078 | 410.1175 | 549.475 |
| 4 | residual_max | 30 | 0.00083912384 | 0.00053558062 | 0.00066695938 | 0.0010458854 |
| 4 | local_defect_sum | 30 | -0.37764022 | 0.056042197 | -0.40002194 | -0.36020833 |
| 4 | beta_final | 30 | 0.059375 | 0.01711633 | 0.054166667 | 0.065625 |
| 4 | early_decays | 30 | 4.0333333 | 0.85028731 | 3.6666667 | 4.2666667 |
| 4 | total_decays | 30 | 4.1333333 | 0.43417249 | 4 | 4.3 |
| 4 | beta_at_change | 30 | 0.059375 | 0.01711633 | 0.054166667 | 0.065625 |
| 4 | excess_trap_vs_sparse | 30 | 142.2 | 179.01616 | 72.466667 | 201.53667 |
| 4 | excess_post_trap_vs_sparse | 30 | -93.766667 | 196.5737 | -170.05167 | -32.628333 |
| 5 | goals | 30 | 288.4 | 30.229695 | 276.3 | 298.43417 |
| 5 | post_goals | 30 | 267.96667 | 31.558903 | 255.1 | 278.2675 |
| 5 | truncations | 30 | 2.1 | 0.4025779 | 1.9666667 | 2.2333333 |
| 5 | shaped_return | 30 | 322.43605 | 30.740969 | 310.37241 | 332.70715 |
| 5 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | greedy_path_success_only | 30 | 11.133333 | 2.2702473 | 10.4 | 12 |
| 5 | threshold_restricted | 30 | 5243.3333 | 1083.6348 | 4896.6667 | 5663.5 |
| 5 | threshold_attainment | 30 | 0.76666667 | 0.43018307 | 0.59071674 | 0.88207612 |
| 5 | first_gate_restricted | 30 | 185.56667 | 103.65882 | 149.06667 | 224.00083 |
| 5 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 5 | stable_gate_restricted | 30 | 2243.3333 | 1083.6348 | 1896.6667 | 2663.5 |
| 5 | stable_gate_attainment | 30 | 0.76666667 | 0.43018307 | 0.59071674 | 0.88207612 |
| 5 | trap_visits | 30 | 1205.1333 | 184.71707 | 1134.93 | 1265.07 |
| 5 | post_trap | 30 | 496.73333 | 193.49489 | 419.3075 | 558.67333 |
| 5 | residual_max | 30 | 6.348786e-16 | 3.8032395e-16 | 5.0856017e-16 | 7.7675672e-16 |
| 5 | local_defect_sum | 30 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 30 | 0.060416667 | 0.016275952 | 0.055208333 | 0.066666667 |
| 5 | early_decays | 30 | 3.9333333 | 0.86834497 | 3.5666667 | 4.2 |
| 5 | total_decays | 30 | 4.1 | 0.4025779 | 3.9666667 | 4.2333333 |
| 5 | beta_at_change | 30 | 0.060416667 | 0.016275952 | 0.055208333 | 0.066666667 |
| 5 | excess_trap_vs_sparse | 30 | 160.73333 | 188.49658 | 88.161667 | 222.90417 |
| 5 | excess_post_trap_vs_sparse | 30 | -84.9 | 198.98005 | -164.68333 | -21.18 |
| 6 | goals | 30 | 354.63333 | 8.7748989 | 351.4 | 357.50167 |
| 6 | post_goals | 30 | 341.46667 | 7.9729427 | 338.49917 | 344.16667 |
| 6 | truncations | 30 | 2.1666667 | 0.46113304 | 2 | 2.3333333 |
| 6 | shaped_return | 30 | 697.78042 | 15.966847 | 691.82122 | 703.12913 |
| 6 | greedy_success | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | greedy_path_success_only | 30 | 10 | 0 | 10 | 10 |
| 6 | threshold_restricted | 30 | 3436.6667 | 338.84523 | 3360 | 3570 |
| 6 | threshold_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | first_gate_restricted | 30 | 103.83333 | 56.983412 | 85.465833 | 125.1675 |
| 6 | first_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | stable_gate_restricted | 30 | 436.66667 | 338.84523 | 360 | 570 |
| 6 | stable_gate_attainment | 30 | 1 | 0 | 0.88648661 | 1 |
| 6 | trap_visits | 30 | 1892.1 | 133.67933 | 1846.1875 | 1938.6683 |
| 6 | post_trap | 30 | 824.93333 | 73.398268 | 803.7975 | 855.40083 |
| 6 | residual_max | 30 | 8.3029293e-16 | 2.5543654e-16 | 7.4242205e-16 | 9.2571781e-16 |
| 6 | local_defect_sum | 30 | -3.3825373e-15 | 6.8670112e-15 | -5.7933057e-15 | -1.0598915e-15 |
| 6 | beta_final | 30 | 0.99999998 | 1.1125493e-08 | 0.99999998 | 0.99999998 |
| 6 | early_decays | 30 | 3.9333333 | 0.86834497 | 3.5666667 | 4.2 |
| 6 | total_decays | 30 | 7.1 | 0.48066047 | 6.9333333 | 7.2666667 |
| 6 | beta_at_change | 30 | 0.28140292 | 0.05647884 | 0.25881153 | 0.30012072 |
| 6 | excess_trap_vs_sparse | 30 | 847.7 | 132.3366 | 799.06083 | 893.66833 |
| 6 | excess_post_trap_vs_sparse | 30 | 243.3 | 72.925635 | 219.66583 | 273.26833 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 1 − 0 | goals | -272.06667 | 57.083685 | -290.5675, -250.765 | 0 / 0 / 30 |
| 1 − 0 | trap_visits | 2786.3667 | 1225.0369 | 2366.5208, 3198.7692 | 29 / 0 / 1 |
| 1 − 0 | post_goals | -252.86667 | 57.035823 | -271.50083, -231.56583 | 0 / 0 / 30 |
| 1 − 0 | post_trap | 1502.6667 | 1037.0053 | 1127.2283, 1863.4675 | 26 / 0 / 4 |
| 2 − 0 | goals | 42.4 | 26.846434 | 32.799167, 51.668333 | 27 / 1 / 2 |
| 2 − 0 | trap_visits | 2198.0333 | 313.57433 | 2074.265, 2296.4375 | 30 / 0 / 0 |
| 2 − 0 | post_goals | 61.6 | 26.901609 | 51.866667, 70.801667 | 30 / 0 / 0 |
| 2 − 0 | post_trap | 229.56667 | 107.2476 | 196.21667, 273.70417 | 30 / 0 / 0 |
| 3 − 0 | goals | 1.2333333 | 23.265608 | -6.9683333, 9.3025 | 13 / 1 / 16 |
| 3 − 0 | trap_visits | 108.26667 | 105.68494 | 64.286667, 140.07167 | 29 / 0 / 1 |
| 3 − 0 | post_goals | 2.3 | 24.091993 | -6.3675, 10.766667 | 14 / 0 / 16 |
| 3 − 0 | post_trap | 2.1333333 | 101.64195 | -40.369167, 31.970833 | 18 / 0 / 12 |
| 4 − 0 | goals | -6.2 | 32.438164 | -18.7025, 4.2358333 | 13 / 1 / 16 |
| 4 − 0 | trap_visits | 142.2 | 179.01616 | 72.466667, 201.53667 | 25 / 0 / 5 |
| 4 − 0 | post_goals | -7.2666667 | 33.308312 | -20.001667, 3.5016667 | 12 / 2 / 16 |
| 4 − 0 | post_trap | -93.766667 | 196.5737 | -170.05167, -32.628333 | 10 / 1 / 19 |
| 5 − 0 | goals | -5.7333333 | 36.995744 | -19.570833, 6.8683333 | 14 / 1 / 15 |
| 5 − 0 | trap_visits | 160.73333 | 188.49658 | 88.161667, 222.90417 | 25 / 0 / 5 |
| 5 − 0 | post_goals | -6.9333333 | 37.811632 | -21.333333, 6.1 | 12 / 1 / 17 |
| 5 − 0 | post_trap | -84.9 | 198.98005 | -164.68333, -21.18 | 10 / 0 / 20 |
| 6 − 0 | goals | 60.5 | 18.335475 | 54.5, 67.033333 | 30 / 0 / 0 |
| 6 − 0 | trap_visits | 847.7 | 132.3366 | 799.06083, 893.66833 | 30 / 0 / 0 |
| 6 − 0 | post_goals | 66.566667 | 18.284501 | 60.5325, 73.000833 | 30 / 0 / 0 |
| 6 − 0 | post_trap | 243.3 | 72.925635 | 219.66583, 273.26833 | 30 / 0 / 0 |
| 6 − 5 | goals | 66.233333 | 31.081299 | 55.7975, 78.303333 | 30 / 0 / 0 |
| 6 − 5 | trap_visits | 686.96667 | 221.73462 | 615.34333, 773.435 | 30 / 0 / 0 |
| 6 − 5 | post_goals | 73.5 | 31.636677 | 63.099167, 85.835 | 30 / 0 / 0 |
| 6 − 5 | post_trap | 328.2 | 212.50791 | 258.1975, 410.23583 | 30 / 0 / 0 |
