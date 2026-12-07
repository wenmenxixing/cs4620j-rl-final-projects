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

- E1 at β=0.25: fixed minus sparse original goals for d=0,2,4,6,8 were +106.20, +93.60, +83.60, +60.60, +40.20.
- E1 at β=0.5: fixed minus sparse original goals for d=0,2,4,6,8 were +108.20, +88.80, +75.60, +46.00, +17.80.
- E1 at β=0.75: fixed minus sparse original goals for d=0,2,4,6,8 were -300.60, -304.00, -299.00, -295.80, -121.60.
- E1 at β=1.0: fixed minus sparse original goals for d=0,2,4,6,8 were -299.40, -304.80, -300.40, -305.20, -303.40.
- E1 at β=2.0: fixed minus sparse original goals for d=0,2,4,6,8 were -304.80, -304.80, -300.40, -305.20, -304.00.
- E1: no tested fixed weight switched the sign of its mean goal advantage across depths. The observed transition was across shaping weights. A continuous critical depth is unidentified.
- E2 blocking: post-change original goals for sparse, fixed, strict were 73.00, 0.20, 14.40.
- E2 shortcut: post-change original goals for sparse, fixed, strict were 275.60, 344.40, 259.00.
- E3 d8: strict / naive-decay / blind trap visits 733.80 / 737.20 / 705.80; mean per-seed peak telescoping residuals 1.196e-16 / 2.293e-07 / 7.757e-17.
- E3 blocking: strict / naive-decay / blind trap visits 1104.80 / 1090.00 / 868.20; mean per-seed peak telescoping residuals 7.752e-16 / 0.001054 / 3.553e-16.
- E3 deep detour at β=1: strict / naive-decay original goals were 319.80 / 319.60. The common-path test isolates the mathematical difference. With τ equal to the 250-step static episode cap, every reduction lands on the last step of a timeout. Its contribution to that episode's residual carries the factor γ^249.
- E3 deep detour: dense shaping at β=2 produced 0.00 original goals and 854.43 shaped return. From the cell beside G, the discounted return for indefinite wall bumps is 1.90 and for immediate goal entry is 1.10 under this weight.
- E3 d0: strict Q-learning / SARSA / Expected SARSA goals 340.80 / 367.80 / 359.40.
- E3 d8: strict Q-learning / SARSA / Expected SARSA goals 319.80 / 315.00 / 316.80.
- E3 blocking: strict Q-learning / SARSA / Expected SARSA goals 75.20 / 91.00 / 87.00.
- E4 d0 (η=0.5): goals at τ=25 / 250 / 1000 were 297.40 / 340.80 / 282.80.
- E4 d8 (η=0.5): goals at τ=25 / 250 / 1000 were 304.20 / 319.80 / 316.20.
- E4 blocking (η=0.5): goals at τ=25 / 250 / 1000 were 93.80 / 75.20 / 59.80.
- E4 shortcut, irreversible / recovery: post goals 259.00 / 347.60; stable new-route attainment 60.0% / 100.0%.
- E4 aligned maze with a helpful initial weight (β=η=0.5): τ=25 / 250 produced 302.20 / 413.40 original goals and 8.00 / 0.60 reductions before the first goal.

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
| 54 | naive_dense / q_learning / 0.01 / 250 / 0.5 / 0 | pilot_dense_scale |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 0 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 0 | shaped_return | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 0 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | trap_visits | 5 | 673.8 | 7.5630682 | 668.19 | 679.8 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 336.6 | 1.1401754 | 335.8 | 337.4 |
| 1 | truncations | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 1 | shaped_return | 5 | 392.648 | 1.0931985 | 391.84513 | 393.41688 |
| 1 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 5 | 3880 | 130.38405 | 3780 | 3980 |
| 1 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | trap_visits | 5 | 530.6 | 5.5946403 | 527 | 535.6 |
| 1 | residual_max | 5 | 0.23452513 | 0.0010840854 | 0.23356629 | 0.23519966 |
| 1 | local_defect_sum | 5 | -97.264 | 0.30503125 | -97.51275 | -97.0405 |
| 1 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 5 | -143.2 | 8.9554453 | -149.8 | -136.6 |
| 2 | goals | 5 | 411 | 1.4142136 | 409.8 | 412 |
| 2 | truncations | 5 | 0 | 0 | 0 | 0 |
| 2 | shaped_return | 5 | 576.87025 | 1.704648 | 575.46788 | 578.11225 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 5 | 2260 | 151.65751 | 2140 | 2380 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 223.6 | 6.0663004 | 218.8 | 229 |
| 2 | residual_max | 5 | 2.0539126e-16 | 5.7555187e-17 | 1.6098234e-16 | 2.4980018e-16 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 5 | -450.2 | 7.4296702 | -456.2 | -445 |
| 3 | goals | 5 | 310.8 | 2.4899799 | 308.6 | 312.8 |
| 3 | truncations | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 3 | shaped_return | 5 | 314.56423 | 2.5086528 | 312.36236 | 316.58453 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 5 | 4580 | 44.72136 | 4540 | 4600 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 678.2 | 15.658863 | 665.8 | 690 |
| 3 | residual_max | 5 | 9.5756736e-17 | 3.040471e-17 | 6.9388939e-17 | 1.1657342e-16 |
| 3 | local_defect_sum | 5 | -5.4614237e-17 | 8.5278161e-17 | -1.1494749e-16 | 2.1917868e-17 |
| 3 | beta_final | 5 | 2.2737368e-13 | 0 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 5 | 142.6 | 17.41551 | 128 | 155.4 |
| 3 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 5 | 4.4 | 20.911719 | -12.6 | 19.2 |
| 4 | goals | 5 | 411 | 1.4142136 | 409.8 | 412 |
| 4 | truncations | 5 | 0 | 0 | 0 | 0 |
| 4 | shaped_return | 5 | 576.87025 | 1.704648 | 575.46788 | 578.11225 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 5 | 2260 | 151.65751 | 2140 | 2380 |
| 4 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | trap_visits | 5 | 223.6 | 6.0663004 | 218.8 | 229 |
| 4 | residual_max | 5 | 2.0539126e-16 | 5.7555187e-17 | 1.6098234e-16 | 2.4980018e-16 |
| 4 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 4 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 4 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 4 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 4 | excess_trap_vs_sparse | 5 | -450.2 | 7.4296702 | -456.2 | -445 |
| 5 | goals | 5 | 411 | 1.4142136 | 409.8 | 412 |
| 5 | truncations | 5 | 0 | 0 | 0 | 0 |
| 5 | shaped_return | 5 | 576.87025 | 1.704648 | 575.46788 | 578.11225 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 5 | 2260 | 151.65751 | 2140 | 2380 |
| 5 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | trap_visits | 5 | 223.6 | 6.0663004 | 218.8 | 229 |
| 5 | residual_max | 5 | 2.0539126e-16 | 5.7555187e-17 | 1.6098234e-16 | 2.4980018e-16 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 5 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 5 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 5 | excess_trap_vs_sparse | 5 | -450.2 | 7.4296702 | -456.2 | -445 |
| 6 | goals | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 6 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 6 | shaped_return | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 673.8 | 7.5630682 | 668.19 | 679.8 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 373.4 | 1.5165751 | 372.2 | 374.4 |
| 7 | truncations | 5 | 0 | 0 | 0 | 0 |
| 7 | shaped_return | 5 | 490.74725 | 1.5238978 | 489.47525 | 491.80325 |
| 7 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 5 | 3040 | 114.01754 | 2960 | 3120 |
| 7 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | trap_visits | 5 | 399.2 | 6.5345237 | 394.2 | 404.4 |
| 7 | residual_max | 5 | 0.46460247 | 0.001792834 | 0.46322508 | 0.4659816 |
| 7 | local_defect_sum | 5 | -202.2305 | 0.95678237 | -202.9695 | -201.4545 |
| 7 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 5 | -274.6 | 9.0719347 | -282.8 | -268.8 |
| 8 | goals | 5 | 413 | 18.801596 | 398.4 | 427.6 |
| 8 | truncations | 5 | 2.6 | 1.5165751 | 1.4 | 3.8 |
| 8 | shaped_return | 5 | 748.79875 | 23.226729 | 730.719 | 766.8785 |
| 8 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 5 | 940 | 589.91525 | 500 | 1380 |
| 8 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | trap_visits | 5 | 741.8 | 383.79382 | 447.4 | 1036.2 |
| 8 | residual_max | 5 | 3.1903026e-16 | 1.5799215e-16 | 2.0684672e-16 | 4.5751392e-16 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 5 | 68 | 383.74015 | -226.6 | 362.6 |
| 9 | goals | 5 | 325.6 | 18.541845 | 311 | 340.2 |
| 9 | truncations | 5 | 0.4 | 0.54772256 | 0 | 0.8 |
| 9 | shaped_return | 5 | 334.3295 | 19.16942 | 319.22876 | 349.43023 |
| 9 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 5 | 4320 | 426.61458 | 3980 | 4660 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | trap_visits | 5 | 667.4 | 120.70957 | 574.2 | 760.6 |
| 9 | residual_max | 5 | 1.6360748e-16 | 6.3829947e-17 | 1.2124605e-16 | 2.1590213e-16 |
| 9 | local_defect_sum | 5 | 1.3363993e-16 | 2.475567e-16 | -6.3924855e-17 | 3.0969248e-16 |
| 9 | beta_final | 5 | 4.5474735e-13 | 0 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 5 | 189 | 128.78665 | 90.8 | 287.2 |
| 9 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 5 | -6.4 | 120.70957 | -99.4 | 86.6 |
| 10 | goals | 5 | 414.2 | 19.485892 | 399.6 | 428.8 |
| 10 | truncations | 5 | 1 | 0 | 1 | 1 |
| 10 | shaped_return | 5 | 587.96888 | 28.38638 | 566.78275 | 609.1785 |
| 10 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 5 | 1680 | 1259.7619 | 760 | 2600 |
| 10 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | trap_visits | 5 | 373.2 | 96.17796 | 301.6 | 444.6 |
| 10 | residual_max | 5 | 6.1359629e-07 | 1.5077396e-08 | 6.0685347e-07 | 6.2708192e-07 |
| 10 | local_defect_sum | 5 | -0.216125 | 0.0053106614 | -0.220875 | -0.21375 |
| 10 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 10 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 10 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 10 | excess_trap_vs_sparse | 5 | -300.6 | 95.923407 | -372.4 | -229.4 |
| 11 | goals | 5 | 413.4 | 18.822858 | 399.6 | 427.6 |
| 11 | truncations | 5 | 1 | 0 | 1 | 1 |
| 11 | shaped_return | 5 | 587.30638 | 27.524768 | 567.10513 | 607.8875 |
| 11 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 5 | 1720 | 1296.9194 | 760 | 2680 |
| 11 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | trap_visits | 5 | 389.6 | 98.900455 | 314.6 | 462.8 |
| 11 | residual_max | 5 | 1.7763568e-16 | 5.7555187e-17 | 1.3322676e-16 | 2.220446e-16 |
| 11 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 11 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 11 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 11 | excess_trap_vs_sparse | 5 | -284.2 | 99.215422 | -362.8 | -211.2 |
| 12 | goals | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 12 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 12 | shaped_return | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 12 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 12 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | trap_visits | 5 | 673.8 | 7.5630682 | 668.19 | 679.8 |
| 12 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 13 | goals | 5 | 264.2 | 89.438247 | 188.4 | 331 |
| 13 | truncations | 5 | 13 | 9.0553851 | 6 | 20.6 |
| 13 | shaped_return | 5 | 474.677 | 70.649666 | 414.6855 | 527.227 |
| 13 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 5 | 4920 | 1661.9266 | 3660 | 6320 |
| 13 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | trap_visits | 5 | 297.6 | 8.2643814 | 291.2 | 304 |
| 13 | residual_max | 5 | 0.69382366 | 0.0061393494 | 0.68917013 | 0.69843974 |
| 13 | local_defect_sum | 5 | -160.1235 | 99.162484 | -234.456 | -76.2165 |
| 13 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 5 | -376.2 | 10.18332 | -385.2 | -370.4 |
| 14 | goals | 5 | 4.2 | 9.3914855 | 0 | 12.6 |
| 14 | truncations | 5 | 38.2 | 4.0249224 | 34.6 | 40 |
| 14 | shaped_return | 5 | 351.46762 | 22.639273 | 331.77037 | 367.72425 |
| 14 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | greedy_path_success_only | 0 | — | — | — | — |
| 14 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 14 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | trap_visits | 5 | 5186.8 | 4535.8461 | 1632.2 | 8741.4 |
| 14 | residual_max | 5 | 1.5487964e-15 | 3.1981755e-16 | 1.3562609e-15 | 1.8342612e-15 |
| 14 | local_defect_sum | 5 | 1.9405033e-13 | 3.7954692e-13 | 1.1324275e-15 | 5.4056204e-13 |
| 14 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 5 | 4513 | 4535.5117 | 958.6 | 8067.4 |
| 15 | goals | 5 | 311.6 | 15.757538 | 302.4 | 325.8 |
| 15 | truncations | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 15 | shaped_return | 5 | 324.6992 | 16.368703 | 315.14879 | 339.59237 |
| 15 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 5 | 4640 | 350.71356 | 4360 | 4880 |
| 15 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | trap_visits | 5 | 757 | 195.24472 | 606.6 | 907.4 |
| 15 | residual_max | 5 | 1.9705917e-16 | 7.1028402e-17 | 1.4432899e-16 | 2.5257032e-16 |
| 15 | local_defect_sum | 5 | -6.8015303e-16 | 8.967883e-16 | -1.4843418e-15 | -1.0545921e-16 |
| 15 | beta_final | 5 | 6.8212103e-13 | 0 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 5 | 345 | 101.78409 | 256 | 408.6 |
| 15 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 5 | 83.2 | 195.87675 | -69.2 | 235.6 |
| 16 | goals | 5 | 371 | 33.105891 | 354.6 | 400.8 |
| 16 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 16 | shaped_return | 5 | 527.27066 | 90.548617 | 485.05391 | 608.54662 |
| 16 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 5 | 2980 | 1223.5195 | 1880 | 3600 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | trap_visits | 5 | 581 | 369.68703 | 257.6 | 844.2 |
| 16 | residual_max | 5 | 9.1028021e-07 | 6.1936723e-08 | 8.5970908e-07 | 9.5073711e-07 |
| 16 | local_defect_sum | 5 | -0.43996875 | 0.088973393 | -0.491625 | -0.35803125 |
| 16 | beta_final | 5 | 0.225 | 0.083852549 | 0.1875 | 0.3 |
| 16 | early_decays | 5 | 1.4 | 0.89442719 | 0.6 | 2 |
| 16 | total_decays | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 16 | excess_trap_vs_sparse | 5 | -92.8 | 372.18638 | -419.8 | 170.2 |
| 17 | goals | 5 | 368.8 | 32.05776 | 353.2 | 397.8 |
| 17 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 17 | shaped_return | 5 | 525.22009 | 89.154379 | 483.42941 | 605.21156 |
| 17 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 5 | 3120 | 1243.7845 | 2000 | 3720 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | trap_visits | 5 | 606.6 | 358.1952 | 297.6 | 866.6 |
| 17 | residual_max | 5 | 9.2061421e-16 | 5.8869854e-16 | 4.5241004e-16 | 1.3888184e-15 |
| 17 | local_defect_sum | 5 | 6.8773112e-14 | 2.8620745e-14 | 5.0992197e-14 | 9.5025376e-14 |
| 17 | beta_final | 5 | 0.225 | 0.083852549 | 0.1875 | 0.3 |
| 17 | early_decays | 5 | 1.4 | 0.89442719 | 0.6 | 2 |
| 17 | total_decays | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 17 | excess_trap_vs_sparse | 5 | -67.2 | 360.32166 | -379.8 | 192.6 |
| 18 | goals | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 18 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 18 | shaped_return | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 18 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | trap_visits | 5 | 673.8 | 7.5630682 | 668.19 | 679.8 |
| 18 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 19 | goals | 5 | 58.4 | 99.309113 | 0.6 | 150 |
| 19 | truncations | 5 | 33 | 10.173495 | 23.8 | 39.4 |
| 19 | shaped_return | 5 | 386.1155 | 85.438176 | 331.1885 | 460.7515 |
| 19 | greedy_success | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 19 | greedy_path_success_only | 2 | 20 | 0 | 20 | 20 |
| 19 | threshold_restricted | 5 | 8860 | 2036.6639 | 6980 | 10000 |
| 19 | threshold_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 19 | trap_visits | 5 | 217 | 18.138357 | 202.8 | 231.2 |
| 19 | residual_max | 5 | 0.92202229 | 0.003727724 | 0.91907909 | 0.92488122 |
| 19 | local_defect_sum | 5 | 72.151 | 124.49817 | -40.432 | 143.304 |
| 19 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 5 | -456.8 | 16.392071 | -470.4 | -444.6 |
| 20 | goals | 5 | 5.4 | 12.074767 | 0 | 16.2 |
| 20 | truncations | 5 | 36.2 | 8.4970583 | 28.6 | 40 |
| 20 | shaped_return | 5 | 468.2935 | 29.842174 | 442.3785 | 489.505 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 3946.2 | 4939.1533 | 341.2 | 7750 |
| 20 | residual_max | 5 | 1.137041e-15 | 4.6092368e-16 | 7.7709344e-16 | 1.4969886e-15 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 5 | 3272.4 | 4938.9004 | -334.6 | 7077.4 |
| 21 | goals | 5 | 297.6 | 19.781304 | 283 | 314.2 |
| 21 | truncations | 5 | 1.8 | 1.3038405 | 0.8 | 2.8 |
| 21 | shaped_return | 5 | 315.30901 | 20.245054 | 300.30801 | 332.27046 |
| 21 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 5 | 4920 | 356.37059 | 4640 | 5200 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | trap_visits | 5 | 871 | 300.46547 | 640.2 | 1105.6 |
| 21 | residual_max | 5 | 3.2313371e-16 | 2.1872961e-16 | 1.6654031e-16 | 5.0309374e-16 |
| 21 | local_defect_sum | 5 | 3.7035521e-17 | 4.9734652e-16 | -4.0110756e-16 | 3.4876541e-16 |
| 21 | beta_final | 5 | 9.094947e-13 | 0 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 5 | 504.6 | 247.96633 | 308.8 | 692.6 |
| 21 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 5 | 197.2 | 301.12904 | -35.6 | 430 |
| 22 | goals | 5 | 356.2 | 51.514076 | 318.2 | 395.4 |
| 22 | truncations | 5 | 2.2 | 1.0954451 | 1.4 | 3 |
| 22 | shaped_return | 5 | 548.94294 | 188.59609 | 410.70981 | 688.076 |
| 22 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 5 | 3160 | 1792.4843 | 1800 | 4480 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | trap_visits | 5 | 594 | 582.32508 | 130.965 | 1058.4 |
| 22 | residual_max | 5 | 1.1597644e-06 | 1.4618077e-07 | 1.0383937e-06 | 1.2676495e-06 |
| 22 | local_defect_sum | 5 | -0.6139375 | 0.23696502 | -0.7920625 | -0.43578281 |
| 22 | beta_final | 5 | 0.275 | 0.20539596 | 0.125 | 0.425 |
| 22 | early_decays | 5 | 2 | 1.4142136 | 0.8 | 3 |
| 22 | total_decays | 5 | 2.2 | 1.0954451 | 1.4 | 3 |
| 22 | excess_trap_vs_sparse | 5 | -79.8 | 584.56796 | -542.885 | 386.6 |
| 23 | goals | 5 | 340.8 | 48.669292 | 305.2 | 376.8 |
| 23 | truncations | 5 | 2.6 | 1.1401754 | 1.8 | 3.4 |
| 23 | shaped_return | 5 | 492.66747 | 161.9208 | 384.01431 | 628.74191 |
| 23 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 5 | 3700 | 1511.6216 | 2440 | 4740 |
| 23 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | trap_visits | 5 | 666.2 | 584.11403 | 204.8 | 1127.6 |
| 23 | residual_max | 5 | 4.7445363e-16 | 2.8006959e-16 | 2.5300531e-16 | 6.9590194e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 0.2125 | 0.174553 | 0.1 | 0.3625 |
| 23 | early_decays | 5 | 2.4 | 1.5165751 | 1.2 | 3.4 |
| 23 | total_decays | 5 | 2.6 | 1.1401754 | 1.8 | 3.4 |
| 23 | excess_trap_vs_sparse | 5 | -7.6 | 585.54957 | -471 | 455.8 |
| 24 | goals | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 24 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 24 | shaped_return | 5 | 304.8 | 2.4899799 | 302.8 | 306.6 |
| 24 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 24 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | trap_visits | 5 | 673.8 | 7.5630682 | 668.19 | 679.8 |
| 24 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 25 | goals | 5 | 6.2 | 13.863621 | 0 | 18.6 |
| 25 | truncations | 5 | 37.6 | 5.3665631 | 32.8 | 40 |
| 25 | shaped_return | 5 | 501.521 | 98.064841 | 445.465 | 588.891 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 111.2 | 8.7005747 | 105.2 | 118.6 |
| 25 | residual_max | 5 | 1.8177422 | 0.023215092 | 1.7975832 | 1.8345788 |
| 25 | local_defect_sum | 5 | -61.018 | 141.92185 | -146.83 | 63.962 |
| 25 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 5 | -562.6 | 13.885244 | -573.6 | -551.6 |
| 26 | goals | 5 | 0 | 0 | 0 | 0 |
| 26 | truncations | 5 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 5 | 929.67 | 55.260364 | 884.566 | 967.978 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 4787.4 | 4374.1295 | 1328 | 8246.8 |
| 26 | residual_max | 5 | 2.1244727e-15 | 1.0380146e-15 | 1.3554923e-15 | 2.9331856e-15 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 5 | 4113.6 | 4374.1998 | 654.4 | 7572.8 |
| 27 | goals | 5 | 257.4 | 13.427584 | 247.6 | 268.8 |
| 27 | truncations | 5 | 5.6 | 1.1401754 | 4.6 | 6.4 |
| 27 | shaped_return | 5 | 292.85449 | 13.473867 | 283.10978 | 304.36271 |
| 27 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 5 | 5780 | 178.88544 | 5620 | 5900 |
| 27 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | trap_visits | 5 | 1153.6 | 434.2733 | 834.4 | 1519.6 |
| 27 | residual_max | 5 | 8.2969948e-16 | 3.3408795e-16 | 5.9131514e-16 | 1.1218447e-15 |
| 27 | local_defect_sum | 5 | -9.8414257e-16 | 1.6280569e-15 | -2.370967e-15 | 1.7014188e-16 |
| 27 | beta_final | 5 | 1.8189894e-12 | 0 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 5 | 1132 | 449.37234 | 791.4 | 1483 |
| 27 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 5 | 479.8 | 435.50224 | 160.8 | 847 |
| 28 | goals | 5 | 253.2 | 29.414282 | 234 | 278 |
| 28 | truncations | 5 | 6.6 | 2.0736441 | 5 | 8.2 |
| 28 | shaped_return | 5 | 322.62253 | 60.542323 | 284.0977 | 372.50939 |
| 28 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 5 | 5920 | 661.05976 | 5340 | 6340 |
| 28 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | trap_visits | 5 | 1230.8 | 568.74309 | 814.075 | 1717.8 |
| 28 | residual_max | 5 | 2.2925576e-06 | 4.2645315e-07 | 1.9419311e-06 | 2.5892415e-06 |
| 28 | local_defect_sum | 5 | -1.5956289 | 0.24004637 | -1.7609141 | -1.4103789 |
| 28 | beta_final | 5 | 0.04296875 | 0.051526976 | 0.0078125 | 0.0875 |
| 28 | early_decays | 5 | 5.6 | 2.7018512 | 3.6 | 7.6 |
| 28 | total_decays | 5 | 6.6 | 2.0736441 | 5 | 8.2 |
| 28 | excess_trap_vs_sparse | 5 | 557 | 569.99254 | 140.225 | 1040.2 |
| 29 | goals | 5 | 251 | 19.506409 | 238 | 267.2 |
| 29 | truncations | 5 | 6.2 | 1.4832397 | 5 | 7.2 |
| 29 | shaped_return | 5 | 321.53097 | 51.821474 | 290.18697 | 366.04143 |
| 29 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 5 | 5960 | 409.87803 | 5620 | 6240 |
| 29 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | trap_visits | 5 | 1252.6 | 584.68265 | 826.39 | 1715.6 |
| 29 | residual_max | 5 | 6.9063721e-16 | 5.9127588e-16 | 2.7345228e-16 | 1.2094997e-15 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.0421875 | 0.047392972 | 0.0140625 | 0.084375 |
| 29 | early_decays | 5 | 5.4 | 2.1908902 | 3.6 | 7 |
| 29 | total_decays | 5 | 6.2 | 1.4832397 | 5 | 7.2 |
| 29 | excess_trap_vs_sparse | 5 | 578.8 | 585.76164 | 152.735 | 1040.8 |
| 30 | goals | 5 | 298.6 | 5.9413803 | 293.6 | 302.6 |
| 30 | truncations | 5 | 2 | 1.2247449 | 1.2 | 3 |
| 30 | shaped_return | 5 | 298.6 | 5.9413803 | 293.6 | 302.6 |
| 30 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 30 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 30 | threshold_restricted | 5 | 4980 | 216.79483 | 4819.5 | 5160 |
| 30 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 30 | trap_visits | 5 | 702.8 | 13.718601 | 691.4 | 712.805 |
| 30 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 30 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 30 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 30 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 30 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 31 | goals | 5 | 0 | 0 | 0 | 0 |
| 31 | truncations | 5 | 40 | 0 | 40 | 40 |
| 31 | shaped_return | 5 | 306.1305 | 25.798985 | 286.2185 | 326.0425 |
| 31 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 31 | greedy_path_success_only | 0 | — | — | — | — |
| 31 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 31 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 31 | trap_visits | 5 | 216.2 | 6.4961527 | 210.8 | 220.8 |
| 31 | residual_max | 5 | 0.91826242 | 0.0081166113 | 0.91200072 | 0.92416644 |
| 31 | local_defect_sum | 5 | 85.491 | 49.206023 | 47.527 | 123.455 |
| 31 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 31 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 31 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 31 | excess_trap_vs_sparse | 5 | -486.6 | 14.328294 | -496 | -473.8 |
| 32 | goals | 5 | 48 | 101.29413 | 0 | 139.6 |
| 32 | truncations | 5 | 30.6 | 16.90562 | 15 | 40 |
| 32 | shaped_return | 5 | 539.5455 | 146.93874 | 462.7475 | 671.657 |
| 32 | greedy_success | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 32 | greedy_path_success_only | 1 | 20 | — | 20 | 20 |
| 32 | threshold_restricted | 5 | 9360 | 1431.0835 | 8080 | 10000 |
| 32 | threshold_attainment | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 32 | trap_visits | 5 | 4044.2 | 5247.6525 | 161.4 | 7927 |
| 32 | residual_max | 5 | 1.0844722e-15 | 4.207315e-16 | 7.174945e-16 | 1.3871433e-15 |
| 32 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 32 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 32 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 32 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 32 | excess_trap_vs_sparse | 5 | 3341.4 | 5261.1796 | -551.2 | 7234 |
| 33 | goals | 5 | 367.8 | 51.871958 | 326.4 | 408.81 |
| 33 | truncations | 5 | 2 | 1 | 1.2 | 2.8 |
| 33 | shaped_return | 5 | 577.59838 | 178.81728 | 435.14875 | 720.048 |
| 33 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 33 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 33 | threshold_restricted | 5 | 2940 | 1928.2116 | 1459 | 4460 |
| 33 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 33 | trap_visits | 5 | 565.8 | 531.07975 | 160.2 | 971.4 |
| 33 | residual_max | 5 | 4.928645e-16 | 2.9383027e-16 | 2.6673993e-16 | 7.1869486e-16 |
| 33 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 33 | beta_final | 5 | 0.3 | 0.18957189 | 0.15 | 0.45 |
| 33 | early_decays | 5 | 1.8 | 1.3038405 | 0.8 | 2.8 |
| 33 | total_decays | 5 | 2 | 1 | 1.2 | 2.8 |
| 33 | excess_trap_vs_sparse | 5 | -137 | 544.53512 | -552.8 | 278.8 |
| 34 | goals | 5 | 299 | 2.4494897 | 297 | 300.8 |
| 34 | truncations | 5 | 1.8 | 0.83666003 | 1.2 | 2.4 |
| 34 | shaped_return | 5 | 299 | 2.4494897 | 297 | 300.8 |
| 34 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 34 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 34 | threshold_restricted | 5 | 4900 | 141.42136 | 4800 | 5020 |
| 34 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 34 | trap_visits | 5 | 701.2 | 8.4380092 | 695 | 708.4 |
| 34 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 34 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 34 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 34 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 34 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 34 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 35 | goals | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 35 | truncations | 5 | 39.8 | 0.4472136 | 39.4 | 40 |
| 35 | shaped_return | 5 | 292.6365 | 27.040615 | 272.2395 | 313.4875 |
| 35 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 35 | greedy_path_success_only | 0 | — | — | — | — |
| 35 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 35 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 35 | trap_visits | 5 | 213.8 | 7.0498227 | 208.2 | 219.2 |
| 35 | residual_max | 5 | 0.92185231 | 0.0056191583 | 0.9168579 | 0.92475268 |
| 35 | local_defect_sum | 5 | 59.423 | 50.675867 | 21.159 | 98.025 |
| 35 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 35 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 35 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 35 | excess_trap_vs_sparse | 5 | -487.4 | 12.93445 | -499.2 | -478.4 |
| 36 | goals | 5 | 2.2 | 4.3817805 | 0 | 6.2 |
| 36 | truncations | 5 | 38.2 | 3.4928498 | 35 | 40 |
| 36 | shaped_return | 5 | 466.402 | 31.081314 | 439.9055 | 488.1215 |
| 36 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 36 | greedy_path_success_only | 0 | — | — | — | — |
| 36 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 36 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 36 | trap_visits | 5 | 4207.4 | 5112.1294 | 468.8 | 7977.6 |
| 36 | residual_max | 5 | 9.8394795e-16 | 4.6505669e-16 | 6.485273e-16 | 1.3509099e-15 |
| 36 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 36 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 36 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 36 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 36 | excess_trap_vs_sparse | 5 | 3506.2 | 5108.5823 | -230.4 | 7269 |
| 37 | goals | 5 | 359.4 | 56.756497 | 317.8 | 402.4 |
| 37 | truncations | 5 | 2.2 | 1.0954451 | 1.4 | 3 |
| 37 | shaped_return | 5 | 553.512 | 195.08185 | 410.81756 | 697.11994 |
| 37 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 37 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 37 | threshold_restricted | 5 | 3140 | 2000.7499 | 1660 | 4620 |
| 37 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 37 | trap_visits | 5 | 577.2 | 562.1056 | 130.935 | 1026 |
| 37 | residual_max | 5 | 4.5896152e-16 | 2.9927314e-16 | 2.220211e-16 | 6.9590194e-16 |
| 37 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 37 | beta_final | 5 | 0.275 | 0.20539596 | 0.125 | 0.425 |
| 37 | early_decays | 5 | 2 | 1.4142136 | 0.8 | 3 |
| 37 | total_decays | 5 | 2.2 | 1.0954451 | 1.4 | 3 |
| 37 | excess_trap_vs_sparse | 5 | -124 | 560.03393 | -566.72 | 323.4 |
| 38 | goals | 5 | 300.6 | 2.8809721 | 298 | 302.8 |
| 38 | truncations | 5 | 1.8 | 0.83666003 | 1.2 | 2.4 |
| 38 | shaped_return | 5 | 301.78855 | 2.9295136 | 299.15961 | 304.01309 |
| 38 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 38 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 38 | threshold_restricted | 5 | 4900 | 70.710678 | 4840 | 4960 |
| 38 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 38 | trap_visits | 5 | 702.4 | 24.058263 | 682 | 719.6 |
| 38 | residual_max | 5 | 2.3314684e-16 | 1.1376401e-16 | 1.4432899e-16 | 3.2196468e-16 |
| 38 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 38 | beta_final | 5 | 7.2850491e-103 | 1.5896322e-102 | 3.1611094e-105 | 2.1542742e-102 |
| 38 | early_decays | 5 | 6.8 | 2.1679483 | 5 | 8.4 |
| 38 | total_decays | 5 | 172.2 | 3.0331502 | 169.8 | 174.6 |
| 38 | excess_trap_vs_sparse | 5 | 28.6 | 23.039097 | 11.2 | 46 |
| 39 | goals | 5 | 302.2 | 2.4899799 | 300 | 303.8 |
| 39 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 39 | shaped_return | 5 | 303.72028 | 2.4768567 | 301.56966 | 305.36655 |
| 39 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 39 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 39 | threshold_restricted | 5 | 4840 | 114.01754 | 4760 | 4920 |
| 39 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 39 | trap_visits | 5 | 710.2 | 34.665545 | 683.975 | 736.4 |
| 39 | residual_max | 5 | 1.0678136e-16 | 9.077689e-17 | 3.5927043e-17 | 1.7763568e-16 |
| 39 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 39 | beta_final | 5 | 5.6462155e-51 | 9.0577421e-51 | 3.3409559e-52 | 1.3915081e-50 |
| 39 | early_decays | 5 | 8 | 5.5226805 | 4.2 | 12.6 |
| 39 | total_decays | 5 | 168.4 | 3.5777088 | 165.6 | 171.2 |
| 39 | excess_trap_vs_sparse | 5 | 36.4 | 34.58757 | 8.6 | 62 |
| 40 | goals | 5 | 328.8 | 32.329553 | 304.2 | 353.4 |
| 40 | truncations | 5 | 0.8 | 0.83666003 | 0.2 | 1.4 |
| 40 | shaped_return | 5 | 337.61382 | 36.134145 | 310.19097 | 365.03667 |
| 40 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 40 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 40 | threshold_restricted | 5 | 3660 | 1934.6834 | 1880 | 4780 |
| 40 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 40 | trap_visits | 5 | 666.8 | 146.55784 | 555.4 | 778.2 |
| 40 | residual_max | 5 | 2.6682423e-16 | 7.2807631e-17 | 2.1094237e-16 | 3.2234465e-16 |
| 40 | local_defect_sum | 5 | 1.6167909e-15 | 4.5897011e-16 | 1.2438579e-15 | 1.9597907e-15 |
| 40 | beta_final | 5 | 7.6362145e-07 | 1.0340201e-06 | 9.1563345e-09 | 1.5564864e-06 |
| 40 | early_decays | 5 | 7 | 4.7958315 | 3.2 | 10.8 |
| 40 | total_decays | 5 | 148.6 | 27.636932 | 127.6 | 169.6 |
| 40 | excess_trap_vs_sparse | 5 | -7 | 146.92685 | -120.6 | 104.2 |
| 41 | goals | 5 | 370.2 | 37.705437 | 342.6 | 398 |
| 41 | truncations | 5 | 1 | 0 | 1 | 1 |
| 41 | shaped_return | 5 | 460.88288 | 49.309432 | 424.79569 | 497.04256 |
| 41 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 41 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 41 | threshold_restricted | 5 | 2460 | 1976.8662 | 980 | 3940 |
| 41 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 41 | trap_visits | 5 | 620.6 | 150.74747 | 509.6 | 731.6 |
| 41 | residual_max | 5 | 1.2767565e-16 | 2.2803532e-17 | 1.1379786e-16 | 1.4710455e-16 |
| 41 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 41 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 41 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 41 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 41 | excess_trap_vs_sparse | 5 | -53.2 | 150.60445 | -166.4 | 57.6 |
| 42 | goals | 5 | 427.8 | 7.293833 | 422.2 | 433.6 |
| 42 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 42 | shaped_return | 5 | 728.73297 | 20.322705 | 711.47685 | 742.60318 |
| 42 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 42 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 42 | threshold_restricted | 5 | 640 | 313.04952 | 400 | 880 |
| 42 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 42 | trap_visits | 5 | 428.6 | 132.45301 | 326 | 528.2 |
| 42 | residual_max | 5 | 4.1467464e-16 | 1.7646118e-16 | 2.8865799e-16 | 5.7010586e-16 |
| 42 | local_defect_sum | 5 | 3.874262e-14 | 2.8734537e-14 | 2.5346392e-14 | 6.4558081e-14 |
| 42 | beta_final | 5 | 0.441 | 0.020124612 | 0.423 | 0.45 |
| 42 | early_decays | 5 | 0.8 | 0.83666003 | 0.2 | 1.4 |
| 42 | total_decays | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 42 | excess_trap_vs_sparse | 5 | -245.2 | 133.08907 | -348 | -146.6 |
| 43 | goals | 5 | 396.6 | 50.993137 | 352 | 427.6 |
| 43 | truncations | 5 | 2.6 | 1.5165751 | 1.4 | 3.8 |
| 43 | shaped_return | 5 | 684.84938 | 159.11149 | 542.32788 | 766.8785 |
| 43 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 43 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 43 | threshold_restricted | 5 | 1560 | 1771.4401 | 500 | 3080 |
| 43 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 43 | trap_visits | 5 | 779.2 | 441.25072 | 447.4 | 1111.415 |
| 43 | residual_max | 5 | 3.1903026e-16 | 1.5799215e-16 | 2.0684672e-16 | 4.5751392e-16 |
| 43 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 43 | beta_final | 5 | 0.425 | 0.1677051 | 0.275 | 0.5 |
| 43 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 43 | total_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 43 | excess_trap_vs_sparse | 5 | 105.4 | 441.18284 | -226.6 | 437.835 |
| 44 | goals | 5 | 408.8 | 25.936461 | 388.6 | 427.6 |
| 44 | truncations | 5 | 2.6 | 1.5165751 | 1.4 | 3.8 |
| 44 | shaped_return | 5 | 713.01238 | 96.775729 | 626.81688 | 766.8785 |
| 44 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 44 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 44 | threshold_restricted | 5 | 1260 | 1143.6783 | 500 | 2180 |
| 44 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 44 | trap_visits | 5 | 721.6 | 357.08794 | 447.4 | 995.8 |
| 44 | residual_max | 5 | 3.1903026e-16 | 1.5799215e-16 | 2.0684672e-16 | 4.5751392e-16 |
| 44 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 44 | beta_final | 5 | 0.45 | 0.1118034 | 0.35 | 0.5 |
| 44 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 44 | total_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 44 | excess_trap_vs_sparse | 5 | 47.8 | 357.04439 | -226.6 | 322.2 |
| 45 | goals | 5 | 414.4 | 16.920402 | 401.8 | 427.6 |
| 45 | truncations | 5 | 2.6 | 1.5165751 | 1.4 | 3.8 |
| 45 | shaped_return | 5 | 744.3725 | 30.612032 | 720.8749 | 766.8785 |
| 45 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 45 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 45 | threshold_restricted | 5 | 920 | 567.45044 | 500 | 1340 |
| 45 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 45 | trap_visits | 5 | 712.2 | 345.97066 | 447.4 | 971.2 |
| 45 | residual_max | 5 | 3.1903026e-16 | 1.5799215e-16 | 2.0684672e-16 | 4.5751392e-16 |
| 45 | local_defect_sum | 5 | 5.0293103e-15 | 1.124588e-14 | 0 | 1.5087931e-14 |
| 45 | beta_final | 5 | 0.49 | 0.02236068 | 0.47 | 0.5 |
| 45 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 45 | total_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 45 | excess_trap_vs_sparse | 5 | 38.4 | 345.93251 | -226.6 | 296.4 |
| 46 | goals | 5 | 296.2 | 2.1679483 | 294.4 | 297.8 |
| 46 | truncations | 5 | 2 | 0.70710678 | 1.4 | 2.6 |
| 46 | shaped_return | 5 | 298.75414 | 2.2084722 | 296.93882 | 300.39641 |
| 46 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 46 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 46 | threshold_restricted | 5 | 4900 | 70.710678 | 4840 | 4960 |
| 46 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 46 | trap_visits | 5 | 724 | 56.182738 | 682.6 | 768.8 |
| 46 | residual_max | 5 | 7.4513364e-16 | 4.0568412e-16 | 4.3996039e-16 | 1.07586e-15 |
| 46 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 46 | beta_final | 5 | 6.0388103e-105 | 1.2243311e-104 | 1.3080719e-106 | 1.7091793e-104 |
| 46 | early_decays | 5 | 22.2 | 13.17953 | 12.4 | 32.2 |
| 46 | total_decays | 5 | 176 | 4.1833001 | 173.2 | 179.8 |
| 46 | excess_trap_vs_sparse | 5 | 50.2 | 55.87665 | 9.19 | 94.4 |
| 47 | goals | 5 | 297.4 | 5.4129474 | 292.6 | 300.6 |
| 47 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 47 | shaped_return | 5 | 300.74532 | 5.4365772 | 295.94821 | 303.98009 |
| 47 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 47 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 47 | threshold_restricted | 5 | 4900 | 200 | 4760 | 5080 |
| 47 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 47 | trap_visits | 5 | 726.6 | 61.382408 | 679.4 | 773.8 |
| 47 | residual_max | 5 | 7.8523738e-16 | 2.9343507e-16 | 5.4507405e-16 | 1.0204382e-15 |
| 47 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 47 | beta_final | 5 | 5.5548286e-52 | 1.1840901e-51 | 4.2740744e-54 | 1.6203799e-51 |
| 47 | early_decays | 5 | 24 | 5.1478151 | 20 | 28 |
| 47 | total_decays | 5 | 176.2 | 6.3007936 | 171.4 | 181 |
| 47 | excess_trap_vs_sparse | 5 | 52.8 | 60.70173 | 7.8 | 99 |
| 48 | goals | 5 | 294 | 18.05547 | 283.2 | 310.6 |
| 48 | truncations | 5 | 2.4 | 0.89442719 | 1.6 | 3 |
| 48 | shaped_return | 5 | 307.00827 | 19.137781 | 295.76662 | 324.61183 |
| 48 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 48 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 48 | threshold_restricted | 5 | 4960 | 320.93613 | 4660 | 5140 |
| 48 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 48 | trap_visits | 5 | 822 | 216.86978 | 657 | 995 |
| 48 | residual_max | 5 | 6.8317388e-16 | 3.2341859e-16 | 4.4917335e-16 | 9.6346223e-16 |
| 48 | local_defect_sum | 5 | 7.1722548e-16 | 1.7962698e-15 | -4.5680822e-16 | 2.3509439e-15 |
| 48 | beta_final | 5 | 2.3293217e-08 | 4.2891149e-08 | 2.1828046e-09 | 6.2206023e-08 |
| 48 | early_decays | 5 | 19.2 | 8.2885463 | 11.8 | 24.8 |
| 48 | total_decays | 5 | 179 | 15.811388 | 165 | 189.4 |
| 48 | excess_trap_vs_sparse | 5 | 148.2 | 217.28138 | -18.8 | 318.2 |
| 49 | goals | 5 | 300.6 | 42.741081 | 280.2 | 339 |
| 49 | truncations | 5 | 2.8 | 1.0954451 | 1.8 | 3.6 |
| 49 | shaped_return | 5 | 354.594 | 111.6846 | 301.49313 | 455.28694 |
| 49 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 49 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 49 | threshold_restricted | 5 | 4820 | 1020.784 | 3900 | 5340 |
| 49 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 49 | trap_visits | 5 | 803 | 431.28819 | 484.2 | 1125.4 |
| 49 | residual_max | 5 | 4.8899441e-16 | 2.4692058e-16 | 2.9697095e-16 | 6.8101788e-16 |
| 49 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 49 | beta_final | 5 | 0.06015625 | 0.10624713 | 0.00859375 | 0.15625 |
| 49 | early_decays | 5 | 2.4 | 1.5165751 | 1.2 | 3.4 |
| 49 | total_decays | 5 | 2.8 | 1.0954451 | 1.8 | 3.6 |
| 49 | excess_trap_vs_sparse | 5 | 129.2 | 431.47735 | -191.6 | 450 |
| 50 | goals | 5 | 336.2 | 16.543881 | 323.8 | 349 |
| 50 | truncations | 5 | 8.2 | 2.6832816 | 5.8 | 10 |
| 50 | shaped_return | 5 | 641.53283 | 91.321027 | 579.63808 | 722.2499 |
| 50 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 50 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 50 | threshold_restricted | 5 | 3080 | 268.32816 | 2860 | 3280 |
| 50 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 50 | trap_visits | 5 | 1092.8 | 1139.8453 | 223.545 | 1964.2 |
| 50 | residual_max | 5 | 1.9102457e-15 | 1.0352548e-15 | 1.1741817e-15 | 2.8606734e-15 |
| 50 | local_defect_sum | 5 | 7.2233192e-14 | 9.4800322e-14 | -1.2819606e-14 | 1.389916e-13 |
| 50 | beta_final | 5 | 0.43608644 | 0.13519261 | 0.34867844 | 0.55905507 |
| 50 | early_decays | 5 | 7.4 | 4.3358967 | 3.4 | 10 |
| 50 | total_decays | 5 | 8.2 | 2.6832816 | 5.8 | 10 |
| 50 | excess_trap_vs_sparse | 5 | 419 | 1140.7986 | -452.45 | 1292.4 |
| 51 | goals | 5 | 281.2 | 66.529693 | 224.2 | 329.2 |
| 51 | truncations | 5 | 8 | 1.4142136 | 7 | 9.2 |
| 51 | shaped_return | 5 | 470.23588 | 83.419429 | 400.55125 | 519.74975 |
| 51 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 51 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 51 | threshold_restricted | 5 | 5260 | 1559.8077 | 4140 | 6600 |
| 51 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 51 | trap_visits | 5 | 1115.8 | 679.24716 | 604.8 | 1626.8 |
| 51 | residual_max | 5 | 7.2307688e-16 | 4.6639606e-16 | 3.6635793e-16 | 1.0862296e-15 |
| 51 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 51 | beta_final | 5 | 0.2125 | 0.083852549 | 0.1375 | 0.25 |
| 51 | early_decays | 5 | 1 | 0.70710678 | 0.4 | 1.6 |
| 51 | total_decays | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 51 | excess_trap_vs_sparse | 5 | 442 | 681.82256 | -71 | 955 |
| 52 | goals | 5 | 282.8 | 39.385276 | 246.8 | 304.4 |
| 52 | truncations | 5 | 9.6 | 1.6733201 | 8.4 | 10.8 |
| 52 | shaped_return | 5 | 544.52088 | 64.266173 | 497.06125 | 595.35575 |
| 52 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 52 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 52 | threshold_restricted | 5 | 4880 | 1010.9402 | 4120 | 5780 |
| 52 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 52 | trap_visits | 5 | 1227 | 998.09068 | 480.335 | 1991.8 |
| 52 | residual_max | 5 | 7.7303691e-16 | 4.1413763e-16 | 4.6277861e-16 | 1.0867788e-15 |
| 52 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 52 | beta_final | 5 | 0.35 | 0.13693064 | 0.25 | 0.45 |
| 52 | early_decays | 5 | 1.4 | 0.89442719 | 0.6 | 2 |
| 52 | total_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 52 | excess_trap_vs_sparse | 5 | 553.2 | 999.25732 | -195.66 | 1320 |
| 53 | goals | 5 | 129.2 | 32.151205 | 104.6 | 154.2 |
| 53 | truncations | 5 | 24.2 | 6.7601775 | 18.4 | 28.6 |
| 53 | shaped_return | 5 | 514.35225 | 99.579026 | 451.09695 | 598.07008 |
| 53 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 53 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 53 | threshold_restricted | 5 | 7500 | 717.635 | 6900 | 8020 |
| 53 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 53 | trap_visits | 5 | 2957.4 | 2561.9501 | 995.4 | 4976.2 |
| 53 | residual_max | 5 | 2.2519558e-15 | 6.8943391e-16 | 1.6326162e-15 | 2.6645949e-15 |
| 53 | local_defect_sum | 5 | 5.4130311e-14 | 7.1566106e-14 | 1.1349255e-14 | 1.1924628e-13 |
| 53 | beta_final | 5 | 0.62063676 | 0.17373224 | 0.50073552 | 0.76687938 |
| 53 | early_decays | 5 | 4.4 | 2.9664794 | 2 | 6.6 |
| 53 | total_decays | 5 | 4.8 | 2.4899799 | 2.8 | 6.6 |
| 53 | excess_trap_vs_sparse | 5 | 2283.6 | 2562.4071 | 319.6 | 4300.6 |
| 54 | goals | 5 | 305.8 | 2.7748874 | 303.6 | 308 |
| 54 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 54 | shaped_return | 5 | 307.93228 | 2.7777537 | 305.73143 | 310.13448 |
| 54 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 54 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 54 | threshold_restricted | 5 | 4720 | 83.666003 | 4660 | 4780 |
| 54 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 54 | trap_visits | 5 | 667.2 | 8.4675853 | 660.8 | 674 |
| 54 | residual_max | 5 | 0.0094239546 | 4.3983319e-05 | 0.0093871269 | 0.0094565181 |
| 54 | local_defect_sum | 5 | -3.80424 | 0.0178553 | -3.81774 | -3.79036 |
| 54 | beta_final | 5 | 0.01 | 0 | 0.01 | 0.01 |
| 54 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 54 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 54 | excess_trap_vs_sparse | 5 | -6.6 | 11.588788 | -16.6 | 1.8 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 1 − 18 | goals | 31.8 | 3.1937439 | 29.4, 34.4 | 5 / 0 / 0 |
| 1 − 18 | trap_visits | -143.2 | 8.9554453 | -149.8, -136.6 | 0 / 0 / 5 |
| 2 − 18 | goals | 106.2 | 3.2710854 | 104, 109 | 5 / 0 / 0 |
| 2 − 18 | trap_visits | -450.2 | 7.4296702 | -456.2, -445 | 0 / 0 / 5 |
| 3 − 18 | goals | 6 | 4.7434165 | 2.6, 10 | 4 / 1 / 0 |
| 3 − 18 | trap_visits | 4.4 | 20.911719 | -12.6, 19.2 | 3 / 0 / 2 |
| 4 − 18 | goals | 106.2 | 3.2710854 | 104, 109 | 5 / 0 / 0 |
| 4 − 18 | trap_visits | -450.2 | 7.4296702 | -456.2, -445 | 0 / 0 / 5 |
| 5 − 18 | goals | 106.2 | 3.2710854 | 104, 109 | 5 / 0 / 0 |
| 5 − 18 | trap_visits | -450.2 | 7.4296702 | -456.2, -445 | 0 / 0 / 5 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 18 | goals | 68.6 | 3.5071356 | 66, 71.4 | 5 / 0 / 0 |
| 7 − 18 | trap_visits | -274.6 | 9.0719347 | -282.8, -268.8 | 0 / 0 / 5 |
| 8 − 18 | goals | 108.2 | 19.753481 | 93.2, 123.6 | 5 / 0 / 0 |
| 8 − 18 | trap_visits | 68 | 383.74015 | -226.6, 362.6 | 3 / 0 / 2 |
| 9 − 18 | goals | 20.8 | 19.485892 | 5.6, 36 | 4 / 1 / 0 |
| 9 − 18 | trap_visits | -6.4 | 120.70957 | -99.4, 86.6 | 2 / 0 / 3 |
| 10 − 18 | goals | 109.4 | 20.440157 | 94, 125.4 | 5 / 0 / 0 |
| 10 − 18 | trap_visits | -300.6 | 95.923407 | -372.4, -229.4 | 0 / 0 / 5 |
| 11 − 18 | goals | 108.6 | 19.793938 | 94, 124.6 | 5 / 0 / 0 |
| 11 − 18 | trap_visits | -284.2 | 99.215422 | -362.8, -211.2 | 0 / 0 / 5 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 13 − 18 | goals | -40.6 | 90.679656 | -117.4, 27.4 | 1 / 0 / 4 |
| 13 − 18 | trap_visits | -376.2 | 10.18332 | -385.2, -370.4 | 0 / 0 / 5 |
| 14 − 18 | goals | -300.6 | 9.6072889 | -306.4, -292 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | 4513 | 4535.5117 | 958.6, 8067.4 | 3 / 0 / 2 |
| 15 − 18 | goals | 6.8 | 16.11521 | -3.4, 21.4 | 2 / 0 / 3 |
| 15 − 18 | trap_visits | 83.2 | 195.87675 | -69.2, 235.6 | 3 / 0 / 2 |
| 16 − 18 | goals | 66.2 | 35.266131 | 48.6, 98 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | -92.8 | 372.18638 | -419.8, 170.2 | 3 / 0 / 2 |
| 17 − 18 | goals | 64 | 34.205263 | 47.2, 94.8 | 5 / 0 / 0 |
| 17 − 18 | trap_visits | -67.2 | 360.32166 | -379.8, 192.6 | 3 / 0 / 2 |
| 19 − 18 | goals | -246.4 | 101.483 | -305.6, -153 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | -456.8 | 16.392071 | -470.4, -444.6 | 0 / 0 / 5 |
| 20 − 18 | goals | -299.4 | 12.218838 | -306.4, -288.4 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 3272.4 | 4938.9004 | -334.6, 7077.4 | 2 / 0 / 3 |
| 21 − 18 | goals | -7.2 | 21.01666 | -22.8, 9.6 | 2 / 0 / 3 |
| 21 − 18 | trap_visits | 197.2 | 301.12904 | -35.6, 430 | 3 / 0 / 2 |
| 22 − 18 | goals | 51.4 | 53.261618 | 12.4, 93 | 5 / 0 / 0 |
| 22 − 18 | trap_visits | -79.8 | 584.56796 | -542.885, 386.6 | 2 / 0 / 3 |
| 23 − 18 | goals | 36 | 50.09491 | -1.2, 73.2 | 4 / 0 / 1 |
| 23 − 18 | trap_visits | -7.6 | 585.54957 | -471, 455.8 | 2 / 0 / 3 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 25 − 18 | goals | -298.6 | 16.040574 | -306.6, -284.2 | 0 / 0 / 5 |
| 25 − 18 | trap_visits | -562.6 | 13.885244 | -573.6, -551.6 | 0 / 0 / 5 |
| 26 − 18 | goals | -304.8 | 2.4899799 | -306.6, -302.8 | 0 / 0 / 5 |
| 26 − 18 | trap_visits | 4113.6 | 4374.1998 | 654.4, 7572.8 | 4 / 0 / 1 |
| 27 − 18 | goals | -47.4 | 13.352902 | -57.4, -36.6 | 0 / 0 / 5 |
| 27 − 18 | trap_visits | 479.8 | 435.50224 | 160.8, 847 | 4 / 0 / 1 |
| 28 − 18 | goals | -51.6 | 27.996428 | -70, -27.8 | 0 / 0 / 5 |
| 28 − 18 | trap_visits | 557 | 569.99254 | 140.225, 1040.2 | 4 / 0 / 1 |
| 29 − 18 | goals | -53.8 | 18.019434 | -65.8, -38 | 0 / 0 / 5 |
| 29 − 18 | trap_visits | 578.8 | 585.76164 | 152.735, 1040.8 | 4 / 0 / 1 |
| 30 − 18 | goals | -6.2 | 4.4384682 | -9.6, -2.8 | 0 / 0 / 5 |
| 30 − 18 | trap_visits | 29 | 15.508062 | 17, 40.8 | 5 / 0 / 0 |
| 31 − 19 | goals | -58.4 | 99.309113 | -150, -0.6 | 0 / 1 / 4 |
| 31 − 19 | trap_visits | -0.8 | 18.992104 | -14.8, 13 | 3 / 0 / 2 |
| 31 − 30 | goals | -298.6 | 5.9413803 | -302.6, -293.6 | 0 / 0 / 5 |
| 31 − 30 | trap_visits | -486.6 | 14.328294 | -496, -473.8 | 0 / 0 / 5 |
| 32 − 20 | goals | 42.6 | 104.43084 | -9.6, 137.4 | 1 / 3 / 1 |
| 32 − 20 | trap_visits | 98 | 461.13827 | -214.2, 481.4 | 3 / 0 / 2 |
| 32 − 30 | goals | -250.6 | 106.73706 | -302.4, -154.4 | 0 / 0 / 5 |
| 32 − 30 | trap_visits | 3341.4 | 5261.1796 | -551.2, 7234 | 2 / 0 / 3 |
| 33 − 23 | goals | 27 | 24.698178 | 8, 46 | 4 / 0 / 1 |
| 33 − 23 | trap_visits | -100.4 | 105.44098 | -182.2, -18.6 | 2 / 0 / 3 |
| 33 − 30 | goals | 69.2 | 56.790844 | 24, 112.06 | 5 / 0 / 0 |
| 33 − 30 | trap_visits | -137 | 544.53512 | -552.8, 278.8 | 2 / 0 / 3 |
| 34 − 18 | goals | -5.8 | 1.6431677 | -7.2, -4.6 | 0 / 0 / 5 |
| 34 − 18 | trap_visits | 27.4 | 6.1886994 | 23, 32.8 | 5 / 0 / 0 |
| 35 − 19 | goals | -58.2 | 98.877197 | -149.4, -0.6 | 0 / 1 / 4 |
| 35 − 19 | trap_visits | -3.2 | 14.342245 | -14.2, 7.8 | 3 / 0 / 2 |
| 35 − 34 | goals | -298.8 | 2.6832816 | -300.8, -296.8 | 0 / 0 / 5 |
| 35 − 34 | trap_visits | -487.4 | 12.93445 | -499.2, -478.4 | 0 / 0 / 5 |
| 36 − 20 | goals | -3.2 | 7.7265775 | -10.2, 0.6 | 1 / 3 / 1 |
| 36 − 20 | trap_visits | 261.2 | 352.48149 | 65.6, 572.2 | 5 / 0 / 0 |
| 36 − 34 | goals | -296.8 | 4.6043458 | -300.4, -293.2 | 0 / 0 / 5 |
| 36 − 34 | trap_visits | 3506.2 | 5108.5823 | -230.4, 7269 | 2 / 0 / 3 |
| 37 − 23 | goals | 18.6 | 21.524405 | 2.6, 36.4 | 4 / 1 / 0 |
| 37 − 23 | trap_visits | -89 | 94.461632 | -164, -15 | 2 / 0 / 3 |
| 37 − 34 | goals | 60.4 | 57.317537 | 18, 103.8 | 5 / 0 / 0 |
| 37 − 34 | trap_visits | -124 | 560.03393 | -566.72, 323.4 | 2 / 0 / 3 |
| 38 − 11 | goals | -112.8 | 20.897368 | -129.4, -97.4 | 0 / 0 / 5 |
| 38 − 11 | trap_visits | 312.8 | 76.483332 | 256.4, 374.6 | 5 / 0 / 0 |
| 38 − 18 | goals | -4.2 | 2.4899799 | -5.8, -2 | 0 / 1 / 4 |
| 38 − 18 | trap_visits | 28.6 | 23.039097 | 11.2, 46 | 5 / 0 / 0 |
| 39 − 11 | goals | -111.2 | 18.753666 | -125.6, -96.8 | 0 / 0 / 5 |
| 39 − 11 | trap_visits | 320.6 | 64.909938 | 271.8, 370.8 | 5 / 0 / 0 |
| 39 − 18 | goals | -2.6 | 3.2093613 | -5, -0.2 | 1 / 1 / 3 |
| 39 − 18 | trap_visits | 36.4 | 34.58757 | 8.6, 62 | 4 / 0 / 1 |
| 40 − 11 | goals | -84.6 | 13.740451 | -95.4, -73.8 | 0 / 0 / 5 |
| 40 − 11 | trap_visits | 277.2 | 48.961209 | 239, 315.4 | 5 / 0 / 0 |
| 40 − 18 | goals | 24 | 33.196385 | -1.2, 49.2 | 3 / 0 / 2 |
| 40 − 18 | trap_visits | -7 | 146.92685 | -120.6, 104.2 | 3 / 0 / 2 |
| 41 − 11 | goals | -43.2 | 18.899735 | -57, -29.2 | 0 / 0 / 5 |
| 41 − 11 | trap_visits | 231 | 52.40229 | 190, 269.8 | 5 / 0 / 0 |
| 41 − 18 | goals | 65.4 | 38.53959 | 37, 95 | 5 / 0 / 0 |
| 41 − 18 | trap_visits | -53.2 | 150.60445 | -166.4, 57.6 | 3 / 0 / 2 |
| 42 − 11 | goals | 14.4 | 12.581733 | 4.8, 24 | 5 / 0 / 0 |
| 42 − 11 | trap_visits | 39 | 44.55895 | 7, 75.2 | 4 / 0 / 1 |
| 42 − 18 | goals | 123 | 8.7464278 | 116.4, 129.6 | 5 / 0 / 0 |
| 42 − 18 | trap_visits | -245.2 | 133.08907 | -348, -146.6 | 0 / 0 / 5 |
| 43 − 11 | goals | -16.8 | 41.661733 | -54.6, 4.8 | 2 / 0 / 3 |
| 43 − 11 | trap_visits | 389.6 | 355.25667 | 128.4, 657.695 | 5 / 0 / 0 |
| 43 − 18 | goals | 91.8 | 51.431508 | 46.2, 123.6 | 5 / 0 / 0 |
| 43 − 18 | trap_visits | 105.4 | 441.18284 | -226.6, 437.835 | 3 / 0 / 2 |
| 44 − 11 | goals | -4.6 | 14.72413 | -18, 4.8 | 2 / 0 / 3 |
| 44 − 11 | trap_visits | 332 | 261.87497 | 128.4, 535.6 | 5 / 0 / 0 |
| 44 − 18 | goals | 104 | 26.673957 | 82.79, 123.6 | 5 / 0 / 0 |
| 44 − 18 | trap_visits | 47.8 | 357.04439 | -226.6, 322.2 | 3 / 0 / 2 |
| 45 − 11 | goals | 1 | 4.2426407 | -1.8, 4.8 | 2 / 0 / 3 |
| 45 − 11 | trap_visits | 322.6 | 249.64535 | 128.4, 510 | 5 / 0 / 0 |
| 45 − 18 | goals | 109.6 | 17.952716 | 95.8, 123.6 | 5 / 0 / 0 |
| 45 − 18 | trap_visits | 38.4 | 345.93251 | -226.6, 296.4 | 3 / 0 / 2 |
| 46 − 18 | goals | -8.6 | 1.1401754 | -9.4, -7.8 | 0 / 0 / 5 |
| 46 − 18 | trap_visits | 50.2 | 55.87665 | 9.19, 94.4 | 5 / 0 / 0 |
| 46 − 23 | goals | -44.6 | 48.972441 | -81, -8.2 | 1 / 0 / 4 |
| 46 − 23 | trap_visits | 57.8 | 532.95375 | -364.2, 479.8 | 3 / 0 / 2 |
| 47 − 18 | goals | -7.4 | 3.6469165 | -10.405, -4.8 | 0 / 0 / 5 |
| 47 − 18 | trap_visits | 52.8 | 60.70173 | 7.8, 99 | 4 / 1 / 0 |
| 47 − 23 | goals | -43.4 | 50.182666 | -81, -5.8 | 1 / 0 / 4 |
| 47 − 23 | trap_visits | 60.4 | 527.45739 | -358, 478.8 | 3 / 0 / 2 |
| 48 − 18 | goals | -10.8 | 17.753873 | -21.2, 5.6 | 1 / 0 / 4 |
| 48 − 18 | trap_visits | 148.2 | 217.28138 | -18.8, 318.2 | 4 / 0 / 1 |
| 48 − 23 | goals | -46.8 | 40.406683 | -78.2, -17.2 | 1 / 0 / 4 |
| 48 − 23 | trap_visits | 155.8 | 373.04383 | -140.6, 452.2 | 3 / 0 / 2 |
| 49 − 18 | goals | -4.2 | 42.780837 | -25.8, 34 | 1 / 0 / 4 |
| 49 − 18 | trap_visits | 129.2 | 431.47735 | -191.6, 450 | 3 / 0 / 2 |
| 49 − 23 | goals | -40.2 | 30.882034 | -68.2, -19.4 | 0 / 0 / 5 |
| 49 − 23 | trap_visits | 136.8 | 197.82619 | -5.8, 295.2 | 3 / 0 / 2 |
| 50 − 18 | goals | 31.4 | 18.662797 | 18, 46 | 5 / 0 / 0 |
| 50 − 18 | trap_visits | 419 | 1140.7986 | -452.45, 1292.4 | 2 / 0 / 3 |
| 50 − 23 | goals | -4.6 | 35.146835 | -33, 20.6 | 3 / 0 / 2 |
| 50 − 23 | trap_visits | 426.6 | 596.18395 | -37.8, 891 | 3 / 0 / 2 |
| 51 − 18 | goals | -23.6 | 67.411423 | -81, 25.2 | 3 / 0 / 2 |
| 51 − 18 | trap_visits | 442 | 681.82256 | -71, 955 | 4 / 0 / 1 |
| 51 − 23 | goals | -59.6 | 102.15087 | -144.4, 11.8 | 2 / 0 / 3 |
| 51 − 23 | trap_visits | 449.6 | 283.03233 | 209, 647.8 | 5 / 0 / 0 |
| 52 − 18 | goals | -22 | 39.541118 | -58, -0.2 | 1 / 0 / 4 |
| 52 − 18 | trap_visits | 553.2 | 999.25732 | -195.66, 1320 | 3 / 0 / 2 |
| 52 − 23 | goals | -58 | 83.369659 | -130, -2.6 | 1 / 0 / 4 |
| 52 − 23 | trap_visits | 560.8 | 463.5404 | 194.4, 927.2 | 5 / 0 / 0 |
| 53 − 18 | goals | -175.6 | 33.336167 | -201.2, -150 | 0 / 0 / 5 |
| 53 − 18 | trap_visits | 2283.6 | 2562.4071 | 319.6, 4300.6 | 4 / 0 / 1 |
| 53 − 23 | goals | -211.6 | 18.849403 | -226, -196.8 | 0 / 0 / 5 |
| 53 − 23 | trap_visits | 2291.2 | 1991.3623 | 790.6, 3929.8 | 5 / 0 / 0 |
| 54 − 18 | goals | 1 | 4.8989795 | -2.4, 5.2 | 2 / 0 / 3 |
| 54 − 18 | trap_visits | -6.6 | 11.588788 | -16.6, 1.8 | 2 / 0 / 3 |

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
| 0 | goals | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 0 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 0 | shaped_return | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 5 | 4740 | 54.772256 | 4700 | 4780 |
| 0 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | trap_visits | 5 | 669 | 6.2048368 | 664 | 673.2 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 332.6 | 2.0736441 | 331 | 334.2 |
| 1 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 1 | shaped_return | 5 | 390.91525 | 2.1143414 | 389.22075 | 392.54975 |
| 1 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 5 | 4120 | 83.666003 | 4060 | 4180 |
| 1 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | trap_visits | 5 | 602 | 6.670832 | 596.4 | 607 |
| 1 | residual_max | 5 | 0.15154801 | 0.0017191414 | 0.15020892 | 0.15288711 |
| 1 | local_defect_sum | 5 | -75.032 | 0.35694078 | -75.3545 | -74.848 |
| 1 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 5 | -67 | 7.6811457 | -72.4 | -61.4 |
| 2 | goals | 5 | 398.4 | 0.89442719 | 397.6 | 399 |
| 2 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 2 | shaped_return | 5 | 540.71425 | 1.0654593 | 539.8065 | 541.4785 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 5 | 2520 | 130.38405 | 2420 | 2620 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 366.6 | 7.5696763 | 360.6 | 372.6 |
| 2 | residual_max | 5 | 1.5543122e-16 | 4.2093415e-17 | 1.2767565e-16 | 1.9428903e-16 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 5 | -302.4 | 4.4497191 | -306.2 | -299.2 |
| 3 | goals | 5 | 306.4 | 5.3665631 | 301.6 | 310.6 |
| 3 | truncations | 5 | 0.4 | 0.89442719 | 0 | 1.2 |
| 3 | shaped_return | 5 | 309.77033 | 5.3891316 | 304.94873 | 313.98685 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 5 | 4720 | 83.666003 | 4660 | 4780 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 693.2 | 13.198485 | 683.4 | 704 |
| 3 | residual_max | 5 | 1.110223e-16 | 3.3993499e-17 | 8.3266727e-17 | 1.3322676e-16 |
| 3 | local_defect_sum | 5 | -4.9465007e-17 | 1.1413069e-16 | -1.3771886e-16 | 3.5889572e-17 |
| 3 | beta_final | 5 | 2.2737368e-13 | 0 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 5 | 266.2 | 73.781434 | 226.2 | 333 |
| 3 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 5 | 24.2 | 8.3486526 | 18.2 | 31.4 |
| 4 | goals | 5 | 367.6 | 28.271894 | 346.6 | 388.6 |
| 4 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 4 | shaped_return | 5 | 465.83906 | 68.353374 | 415.53387 | 516.14425 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 5 | 3220 | 664.83081 | 2720 | 3720 |
| 4 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | trap_visits | 5 | 485.6 | 106.74174 | 405.4 | 565.8 |
| 4 | residual_max | 5 | 5.0571123e-08 | 6.950336e-08 | 6.7428165e-09 | 1.1125647e-07 |
| 4 | local_defect_sum | 5 | -0.0178125 | 0.02448094 | -0.0391875 | -0.002375 |
| 4 | beta_final | 5 | 0.175 | 0.06846532 | 0.125 | 0.225 |
| 4 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 4 | total_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 4 | excess_trap_vs_sparse | 5 | -183.4 | 109.76247 | -266 | -100.8 |
| 5 | goals | 5 | 367.8 | 28.065994 | 347 | 388.6 |
| 5 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 5 | shaped_return | 5 | 466.03575 | 68.163581 | 415.92487 | 516.14662 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 5 | 3220 | 664.83081 | 2720 | 3720 |
| 5 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | trap_visits | 5 | 483.8 | 104.38726 | 405.6 | 562.2 |
| 5 | residual_max | 5 | 1.250472e-16 | 1.9887239e-17 | 1.110223e-16 | 1.4199478e-16 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.175 | 0.06846532 | 0.125 | 0.225 |
| 5 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 5 | total_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 5 | excess_trap_vs_sparse | 5 | -185.2 | 107.39507 | -265 | -105.4 |
| 6 | goals | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 6 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 6 | shaped_return | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 5 | 4740 | 54.772256 | 4700 | 4780 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 669 | 6.2048368 | 664 | 673.2 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 364 | 0.70710678 | 363.4 | 364.6 |
| 7 | truncations | 5 | 0.4 | 0.54772256 | 0 | 0.8 |
| 7 | shaped_return | 5 | 484.1775 | 0.68636042 | 483.62448 | 484.7465 |
| 7 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 5 | 3300 | 187.08287 | 3160 | 3440 |
| 7 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | trap_visits | 5 | 531.2 | 7.7265775 | 525 | 537 |
| 7 | residual_max | 5 | 0.30005236 | 0.0039666908 | 0.2969331 | 0.3028886 |
| 7 | local_defect_sum | 5 | -155.465 | 0.52525589 | -155.861 | -155.0735 |
| 7 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 5 | -137.8 | 12.00833 | -146.8 | -127.8 |
| 8 | goals | 5 | 393.6 | 11.886968 | 384.6 | 402.6 |
| 8 | truncations | 5 | 4 | 1.4142136 | 2.8 | 5 |
| 8 | shaped_return | 5 | 678.61025 | 14.828462 | 667.38725 | 689.84975 |
| 8 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 5 | 1560 | 194.93589 | 1400 | 1700 |
| 8 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | trap_visits | 5 | 812.6 | 106.10042 | 732.2 | 892.2 |
| 8 | residual_max | 5 | 4.3124516e-16 | 1.13532e-16 | 3.3771974e-16 | 5.1949808e-16 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 5 | 143.6 | 100.93216 | 67.6 | 219 |
| 9 | goals | 5 | 311 | 6.670832 | 305.8 | 316.2 |
| 9 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 9 | shaped_return | 5 | 318.07552 | 6.8107659 | 312.76674 | 323.38431 |
| 9 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 5 | 4520 | 83.666003 | 4460 | 4580 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | trap_visits | 5 | 742.2 | 32.244379 | 717.8 | 766.6 |
| 9 | residual_max | 5 | 1.9428903e-16 | 9.6184202e-17 | 1.1978992e-16 | 2.6967003e-16 |
| 9 | local_defect_sum | 5 | -3.0393303e-16 | 4.1226642e-16 | -6.4709077e-16 | 8.7723793e-18 |
| 9 | beta_final | 5 | 4.5474735e-13 | 0 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 5 | 245.6 | 173.09188 | 115.2 | 373.8 |
| 9 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 5 | 73.2 | 27.553584 | 52 | 94.4 |
| 10 | goals | 5 | 394.6 | 3.2093613 | 392.2 | 397.2 |
| 10 | truncations | 5 | 1 | 0 | 1 | 1 |
| 10 | shaped_return | 5 | 538.98262 | 4.0338032 | 535.99237 | 542.265 |
| 10 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 5 | 2640 | 194.93589 | 2480 | 2780 |
| 10 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | trap_visits | 5 | 503 | 4.6368092 | 499.4 | 506.6 |
| 10 | residual_max | 5 | 5.0571123e-07 | 1.1775693e-16 | 5.0571123e-07 | 5.0571123e-07 |
| 10 | local_defect_sum | 5 | -0.178125 | 0 | -0.178125 | -0.178125 |
| 10 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 10 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 10 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 10 | excess_trap_vs_sparse | 5 | -166 | 3.8078866 | -168.8 | -163.2 |
| 11 | goals | 5 | 394 | 3.391165 | 391.6 | 397 |
| 11 | truncations | 5 | 1 | 0 | 1 | 1 |
| 11 | shaped_return | 5 | 538.57812 | 4.2493542 | 535.513 | 542.2595 |
| 11 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 5 | 2740 | 89.442719 | 2660 | 2800 |
| 11 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | trap_visits | 5 | 513.6 | 11.081516 | 505.2 | 522.2 |
| 11 | residual_max | 5 | 2.0949086e-16 | 9.0261803e-17 | 1.4432899e-16 | 2.8253805e-16 |
| 11 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 11 | early_decays | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 11 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 11 | excess_trap_vs_sparse | 5 | -155.4 | 9.3166518 | -163.4 | -148.8 |
| 12 | goals | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 12 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 12 | shaped_return | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 12 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 5 | 4740 | 54.772256 | 4700 | 4780 |
| 12 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | trap_visits | 5 | 669 | 6.2048368 | 664 | 673.2 |
| 12 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 13 | goals | 5 | 160.6 | 123.79742 | 68.6 | 266.6 |
| 13 | truncations | 5 | 23.2 | 12.988456 | 12 | 32.4 |
| 13 | shaped_return | 5 | 399.62538 | 92.526931 | 332.21338 | 480.19138 |
| 13 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 5 | 7020 | 2543.0297 | 4820 | 8840 |
| 13 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | trap_visits | 5 | 452.6 | 14.397917 | 441.4 | 463.4 |
| 13 | residual_max | 5 | 0.45240961 | 0.015485177 | 0.44079779 | 0.46392817 |
| 13 | local_defect_sum | 5 | -4.47675 | 130.60327 | -113.54475 | 95.08425 |
| 13 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 5 | -216.4 | 8.9610267 | -223.4 | -209.4 |
| 14 | goals | 5 | 0.8 | 1.7888544 | 0 | 2.4 |
| 14 | truncations | 5 | 39.8 | 0.4472136 | 39.4 | 40 |
| 14 | shaped_return | 5 | 286.265 | 15.079722 | 274.34526 | 297.6705 |
| 14 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | greedy_path_success_only | 0 | — | — | — | — |
| 14 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 14 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | trap_visits | 5 | 5230.6 | 4403.2747 | 1734.4 | 8726.8 |
| 14 | residual_max | 5 | 1.8780424e-15 | 3.9066642e-16 | 1.5878859e-15 | 2.168199e-15 |
| 14 | local_defect_sum | 5 | 5.2400168e-13 | 4.913966e-13 | 1.3355705e-13 | 9.144463e-13 |
| 14 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 5 | 4561.6 | 4406.0184 | 1063.2 | 8060 |
| 15 | goals | 5 | 302 | 9.9749687 | 296 | 311.2 |
| 15 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 15 | shaped_return | 5 | 312.75066 | 9.993932 | 306.80732 | 321.96081 |
| 15 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 5 | 4820 | 216.79483 | 4640 | 4980 |
| 15 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | trap_visits | 5 | 808.2 | 53.335729 | 772.8 | 854.4 |
| 15 | residual_max | 5 | 6.0788783e-16 | 3.6778514e-16 | 3.2377784e-16 | 8.9199782e-16 |
| 15 | local_defect_sum | 5 | -3.0204125e-16 | 5.1156412e-16 | -6.8223858e-16 | 9.3636846e-17 |
| 15 | beta_final | 5 | 6.8212103e-13 | 0 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 5 | 465.2 | 210.50463 | 274.8 | 579.8 |
| 15 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 5 | 139.2 | 50.583594 | 105.6 | 183.6 |
| 16 | goals | 5 | 356.8 | 4.4384682 | 353.8 | 360.6 |
| 16 | truncations | 5 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 5 | 467.26769 | 5.2416413 | 464.05797 | 471.91716 |
| 16 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 5 | 3540 | 151.65751 | 3420 | 3640 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | trap_visits | 5 | 627 | 158.27824 | 509.2 | 745.2 |
| 16 | residual_max | 5 | 7.7879529e-07 | 6.7848281e-08 | 7.2822417e-07 | 8.2936641e-07 |
| 16 | local_defect_sum | 5 | -0.40434375 | 0.027880973 | -0.42571875 | -0.38296875 |
| 16 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 5 | 1.6 | 0.89442719 | 0.8 | 2 |
| 16 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 5 | -42 | 160.88816 | -161 | 77 |
| 17 | goals | 5 | 357 | 4.6368092 | 354.2 | 361.2 |
| 17 | truncations | 5 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 5 | 467.92594 | 5.5498672 | 464.70566 | 472.75503 |
| 17 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 5 | 3560 | 114.01754 | 3460 | 3640 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | trap_visits | 5 | 625 | 162.2837 | 504 | 746.4 |
| 17 | residual_max | 5 | 9.3157137e-16 | 1.7591111e-16 | 8.0416144e-16 | 1.072248e-15 |
| 17 | local_defect_sum | 5 | 9.410632e-14 | 1.8450976e-14 | 8.0421086e-14 | 1.0773465e-13 |
| 17 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 5 | 1.6 | 0.89442719 | 0.8 | 2 |
| 17 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 5 | -44 | 164.99697 | -167.6 | 79.6 |
| 18 | goals | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 18 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 18 | shaped_return | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 18 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 5 | 4740 | 54.772256 | 4700 | 4780 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | trap_visits | 5 | 669 | 6.2048368 | 664 | 673.2 |
| 18 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 19 | goals | 5 | 95.4 | 103.91727 | 13.4 | 177.4 |
| 19 | truncations | 5 | 28.8 | 11.861703 | 19.4 | 38.2 |
| 19 | shaped_return | 5 | 401.0955 | 82.755046 | 336.656 | 465.97 |
| 19 | greedy_success | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 19 | greedy_path_success_only | 3 | 20 | 0 | 20 | 20 |
| 19 | threshold_restricted | 5 | 8220 | 2030.2709 | 6640 | 9800 |
| 19 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 19 | trap_visits | 5 | 431.2 | 14.411801 | 419.8 | 441.4 |
| 19 | residual_max | 5 | 0.59061685 | 0.0142501 | 0.57952688 | 0.60170682 |
| 19 | local_defect_sum | 5 | 20.681 | 126.67215 | -82.145 | 115.412 |
| 19 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 5 | -237.8 | 10.473777 | -245.8 | -229.6 |
| 20 | goals | 5 | 0 | 0 | 0 | 0 |
| 20 | truncations | 5 | 40 | 0 | 40 | 40 |
| 20 | shaped_return | 5 | 384.951 | 22.621865 | 366.1785 | 401.7295 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 4474.6 | 4713.0316 | 944 | 8101 |
| 20 | residual_max | 5 | 1.5029047e-15 | 4.9800858e-16 | 1.0436725e-15 | 1.7611511e-15 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 5 | 3805.6 | 4715.4466 | 272.4 | 7430.4 |
| 21 | goals | 5 | 295.8 | 9.0111043 | 289.4 | 303.8 |
| 21 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 21 | shaped_return | 5 | 310.4161 | 8.8745751 | 303.98133 | 318.08717 |
| 21 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 5 | 4920 | 178.88544 | 4780 | 5060 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | trap_visits | 5 | 781 | 152.09701 | 699.8 | 921.4 |
| 21 | residual_max | 5 | 5.3815015e-16 | 2.197631e-16 | 3.7279903e-16 | 7.1986753e-16 |
| 21 | local_defect_sum | 5 | -9.5499426e-16 | 6.2038725e-16 | -1.4450907e-15 | -4.6489778e-16 |
| 21 | beta_final | 5 | 9.094947e-13 | 0 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 5 | 546.6 | 195.48222 | 386.8 | 690.2 |
| 21 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 5 | 112 | 149.55601 | 32.8 | 248.6 |
| 22 | goals | 5 | 320.2 | 3.6331804 | 317.4 | 322.8 |
| 22 | truncations | 5 | 3 | 0 | 3 | 3 |
| 22 | shaped_return | 5 | 399.62837 | 3.0916372 | 397.20812 | 401.85962 |
| 22 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 5 | 4300 | 70.710678 | 4240 | 4360 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | trap_visits | 5 | 724.8 | 224.69468 | 602.8 | 931.2 |
| 22 | residual_max | 5 | 1.0383937e-06 | 9.0464375e-08 | 9.7096555e-07 | 1.1058219e-06 |
| 22 | local_defect_sum | 5 | -0.63175 | 0.061504017 | -0.676875 | -0.5795 |
| 22 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 22 | early_decays | 5 | 3 | 0 | 3 | 3 |
| 22 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 22 | excess_trap_vs_sparse | 5 | 55.8 | 223.40143 | -67.4 | 261.6 |
| 23 | goals | 5 | 319.4 | 2.0736441 | 317.8 | 321 |
| 23 | truncations | 5 | 3 | 0 | 3 | 3 |
| 23 | shaped_return | 5 | 399.79556 | 1.8036818 | 398.398 | 401.19312 |
| 23 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 5 | 4440 | 114.01754 | 4360 | 4540 |
| 23 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | trap_visits | 5 | 727.2 | 234.71195 | 592.4 | 946.6 |
| 23 | residual_max | 5 | 6.6932327e-16 | 4.1941364e-16 | 3.4649162e-16 | 9.9215493e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 23 | early_decays | 5 | 2.6 | 0.54772256 | 2.2 | 3 |
| 23 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 23 | excess_trap_vs_sparse | 5 | 58.2 | 233.62513 | -78.8 | 276.4 |
| 24 | goals | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 24 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 24 | shaped_return | 5 | 304.8 | 2.2803509 | 303 | 306.6 |
| 24 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 5 | 4740 | 54.772256 | 4700 | 4780 |
| 24 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | trap_visits | 5 | 669 | 6.2048368 | 664 | 673.2 |
| 24 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 25 | goals | 5 | 0 | 0 | 0 | 0 |
| 25 | truncations | 5 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 5 | 297.099 | 1.5964233 | 295.79 | 298.266 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 9970 | 10 | 9961 | 9977 |
| 25 | residual_max | 5 | 1.1467483 | 0.034121365 | 1.1202578 | 1.1732387 |
| 25 | local_defect_sum | 5 | -413.662 | 3.0484373 | -416.16 | -411.428 |
| 25 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 5 | 9301 | 7.6485293 | 9294.6 | 9306.6 |
| 26 | goals | 5 | 0 | 0 | 0 | 0 |
| 26 | truncations | 5 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 5 | 770.008 | 45.052623 | 732.4 | 803.324 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 4475 | 4714.1467 | 948.8 | 8108.6 |
| 26 | residual_max | 5 | 2.8070831e-15 | 9.4670826e-16 | 1.982113e-15 | 3.428808e-15 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 5 | 3806 | 4716.5505 | 277.2 | 7438 |
| 27 | goals | 5 | 259.6 | 6.0663004 | 255 | 264.4 |
| 27 | truncations | 5 | 4.8 | 0.83666003 | 4.2 | 5.4 |
| 27 | shaped_return | 5 | 289.10851 | 5.753751 | 284.92346 | 293.47831 |
| 27 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 5 | 5720 | 83.666003 | 5660 | 5780 |
| 27 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | trap_visits | 5 | 908 | 360.39353 | 725.2 | 1234.8 |
| 27 | residual_max | 5 | 6.7779765e-16 | 4.6853132e-16 | 3.3451747e-16 | 1.0783289e-15 |
| 27 | local_defect_sum | 5 | -1.2398503e-15 | 1.1508102e-15 | -2.140164e-15 | -3.636511e-16 |
| 27 | beta_final | 5 | 1.8189894e-12 | 0 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 5 | 1259 | 147.54152 | 1148.4 | 1376 |
| 27 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 5 | 239 | 358.44386 | 57.8 | 564.2 |
| 28 | goals | 5 | 257.4 | 9.2897793 | 250.8 | 264.8 |
| 28 | truncations | 5 | 6 | 0.70710678 | 5.4 | 6.6 |
| 28 | shaped_return | 5 | 310.92864 | 16.884514 | 299.9107 | 325.85484 |
| 28 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 5 | 5780 | 238.74673 | 5580 | 5940 |
| 28 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | trap_visits | 5 | 966.4 | 451.23143 | 733.8 | 1377.2 |
| 28 | residual_max | 5 | 2.0767874e-06 | 1.8092875e-07 | 1.9419311e-06 | 2.2116438e-06 |
| 28 | local_defect_sum | 5 | -1.4395469 | 0.11194687 | -1.5241563 | -1.3549375 |
| 28 | beta_final | 5 | 0.034375 | 0.01711633 | 0.021875 | 0.05 |
| 28 | early_decays | 5 | 5.6 | 0.54772256 | 5.2 | 6 |
| 28 | total_decays | 5 | 6 | 0.70710678 | 5.4 | 6.6 |
| 28 | excess_trap_vs_sparse | 5 | 297.4 | 449.35098 | 66.4 | 706.6 |
| 29 | goals | 5 | 257.4 | 11.567195 | 249.4 | 267.4 |
| 29 | truncations | 5 | 6 | 0.70710678 | 5.4 | 6.6 |
| 29 | shaped_return | 5 | 312.35417 | 17.337317 | 300.58756 | 328.37478 |
| 29 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 5 | 5860 | 296.64794 | 5600 | 6080 |
| 29 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | trap_visits | 5 | 986 | 416.42706 | 757.4 | 1368.2 |
| 29 | residual_max | 5 | 1.6162336e-15 | 6.1712717e-16 | 1.0646528e-15 | 2.0147212e-15 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.034375 | 0.01711633 | 0.021875 | 0.05 |
| 29 | early_decays | 5 | 5.6 | 0.54772256 | 5.2 | 6 |
| 29 | total_decays | 5 | 6 | 0.70710678 | 5.4 | 6.6 |
| 29 | excess_trap_vs_sparse | 5 | 317 | 414.60101 | 86.8 | 695.8 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 1 − 18 | goals | 27.8 | 2.8635642 | 25.4, 30.2 | 5 / 0 / 0 |
| 1 − 18 | trap_visits | -67 | 7.6811457 | -72.4, -61.4 | 0 / 0 / 5 |
| 2 − 18 | goals | 93.6 | 2.8809721 | 91.395, 95.8 | 5 / 0 / 0 |
| 2 − 18 | trap_visits | -302.4 | 4.4497191 | -306.2, -299.2 | 0 / 0 / 5 |
| 3 − 18 | goals | 1.6 | 6.1073726 | -3.8, 5.2 | 4 / 0 / 1 |
| 3 − 18 | trap_visits | 24.2 | 8.3486526 | 18.2, 31.4 | 5 / 0 / 0 |
| 4 − 18 | goals | 62.8 | 29.431276 | 41.2, 85 | 5 / 0 / 0 |
| 4 − 18 | trap_visits | -183.4 | 109.76247 | -266, -100.8 | 0 / 0 / 5 |
| 5 − 18 | goals | 63 | 29.248932 | 41.6, 85.2 | 5 / 0 / 0 |
| 5 − 18 | trap_visits | -185.2 | 107.39507 | -265, -105.4 | 0 / 0 / 5 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 18 | goals | 59.2 | 2.8635642 | 57, 61.4 | 5 / 0 / 0 |
| 7 − 18 | trap_visits | -137.8 | 12.00833 | -146.8, -127.8 | 0 / 0 / 5 |
| 8 − 18 | goals | 88.8 | 11.649034 | 80, 97.6 | 5 / 0 / 0 |
| 8 − 18 | trap_visits | 143.6 | 100.93216 | 67.6, 219 | 5 / 0 / 0 |
| 9 − 18 | goals | 6.2 | 6.4961527 | 1.2, 11.2 | 4 / 0 / 1 |
| 9 − 18 | trap_visits | 73.2 | 27.553584 | 52, 94.4 | 5 / 0 / 0 |
| 10 − 18 | goals | 89.8 | 3.4928498 | 87, 92.4 | 5 / 0 / 0 |
| 10 − 18 | trap_visits | -166 | 3.8078866 | -168.8, -163.2 | 0 / 0 / 5 |
| 11 − 18 | goals | 89.2 | 3.5637059 | 86.4, 92 | 5 / 0 / 0 |
| 11 − 18 | trap_visits | -155.4 | 9.3166518 | -163.4, -148.8 | 0 / 0 / 5 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 13 − 18 | goals | -144.2 | 123.26273 | -237.2, -39.2 | 1 / 0 / 4 |
| 13 − 18 | trap_visits | -216.4 | 8.9610267 | -223.4, -209.4 | 0 / 0 / 5 |
| 14 − 18 | goals | -304 | 2 | -305.8, -302.6 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | 4561.6 | 4406.0184 | 1063.2, 8060 | 5 / 0 / 0 |
| 15 − 18 | goals | -2.8 | 8.4675853 | -7.6, 4.6 | 1 / 0 / 4 |
| 15 − 18 | trap_visits | 139.2 | 50.583594 | 105.6, 183.6 | 5 / 0 / 0 |
| 16 − 18 | goals | 52 | 2.8284271 | 50.4, 54.6 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | -42 | 160.88816 | -161, 77 | 2 / 0 / 3 |
| 17 − 18 | goals | 52.2 | 3.5637059 | 49.8, 55 | 5 / 0 / 0 |
| 17 − 18 | trap_visits | -44 | 164.99697 | -167.6, 79.6 | 2 / 0 / 3 |
| 19 − 18 | goals | -209.4 | 104.41887 | -290.6, -127.2 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | -237.8 | 10.473777 | -245.8, -229.6 | 0 / 0 / 5 |
| 20 − 18 | goals | -304.8 | 2.2803509 | -306.6, -303 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 3805.6 | 4715.4466 | 272.4, 7430.4 | 4 / 0 / 1 |
| 21 − 18 | goals | -9 | 8.3666003 | -15.2, -2.195 | 1 / 0 / 4 |
| 21 − 18 | trap_visits | 112 | 149.55601 | 32.8, 248.6 | 5 / 0 / 0 |
| 22 − 18 | goals | 15.4 | 1.6733201 | 14.2, 16.6 | 5 / 0 / 0 |
| 22 − 18 | trap_visits | 55.8 | 223.40143 | -67.4, 261.6 | 2 / 0 / 3 |
| 23 − 18 | goals | 14.6 | 1.6733201 | 13.2, 15.8 | 5 / 0 / 0 |
| 23 − 18 | trap_visits | 58.2 | 233.62513 | -78.8, 276.4 | 2 / 0 / 3 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 25 − 18 | goals | -304.8 | 2.2803509 | -306.6, -303 | 0 / 0 / 5 |
| 25 − 18 | trap_visits | 9301 | 7.6485293 | 9294.6, 9306.6 | 5 / 0 / 0 |
| 26 − 18 | goals | -304.8 | 2.2803509 | -306.6, -303 | 0 / 0 / 5 |
| 26 − 18 | trap_visits | 3806 | 4716.5505 | 277.2, 7438 | 4 / 0 / 1 |
| 27 − 18 | goals | -45.2 | 5.7619441 | -49.6, -41.2 | 0 / 0 / 5 |
| 27 − 18 | trap_visits | 239 | 358.44386 | 57.8, 564.2 | 5 / 0 / 0 |
| 28 − 18 | goals | -47.4 | 9.0443352 | -53.6, -40.2 | 0 / 0 / 5 |
| 28 − 18 | trap_visits | 297.4 | 449.35098 | 66.4, 706.6 | 5 / 0 / 0 |
| 29 − 18 | goals | -47.4 | 9.9649385 | -53.8, -38.2 | 0 / 0 / 5 |
| 29 − 18 | trap_visits | 317 | 414.60101 | 86.8, 695.8 | 5 / 0 / 0 |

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
| 0 | goals | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 0 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 0 | shaped_return | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4940 |
| 0 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | trap_visits | 5 | 683.8 | 5.7183914 | 679.2 | 688 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 325.4 | 1.5165751 | 324.2 | 326.4 |
| 1 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 1 | shaped_return | 5 | 389.10038 | 1.5294756 | 387.85325 | 390.10975 |
| 1 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 5 | 4280 | 109.54451 | 4200 | 4360 |
| 1 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | trap_visits | 5 | 687 | 6.2849025 | 682 | 691.8 |
| 1 | residual_max | 5 | 0.075927094 | 0.0007051885 | 0.075325258 | 0.076405046 |
| 1 | local_defect_sum | 5 | -46.45925 | 0.19993671 | -46.624287 | -46.313 |
| 1 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 5 | 3.2 | 1.0954451 | 2.4 | 4.2 |
| 2 | goals | 5 | 384 | 1.2247449 | 383 | 384.8 |
| 2 | truncations | 5 | 1 | 0 | 1 | 1 |
| 2 | shaped_return | 5 | 500.25188 | 1.386776 | 499.09 | 501.17863 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 5 | 2880 | 83.666003 | 2820 | 2940 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 491 | 2.9154759 | 488.6 | 493.2 |
| 2 | residual_max | 5 | 1.7471692e-16 | 3.5886967e-17 | 1.4988011e-16 | 2.0773721e-16 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 5 | -192.8 | 5.5407581 | -197.2 | -188.4 |
| 3 | goals | 5 | 304.4 | 2.1908902 | 302.8 | 306.4 |
| 3 | truncations | 5 | 1 | 0 | 1 | 1 |
| 3 | shaped_return | 5 | 307.23853 | 2.2125406 | 305.62965 | 309.25217 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 5 | 4660 | 89.442719 | 4600 | 4740 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 698.8 | 8.228001 | 692.4 | 705.2 |
| 3 | residual_max | 5 | 1.1730149e-16 | 8.4567623e-17 | 5.7115982e-17 | 1.9180573e-16 |
| 3 | local_defect_sum | 5 | -5.4012442e-17 | 9.1800253e-17 | -1.2817912e-16 | 1.4869954e-17 |
| 3 | beta_final | 5 | 2.2737368e-13 | 0 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 5 | 417.6 | 48.690862 | 381.2 | 453.4 |
| 3 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 5 | 15 | 11.445523 | 6.2 | 23.8 |
| 4 | goals | 5 | 342.2 | 1.4832397 | 341 | 343.2 |
| 4 | truncations | 5 | 1 | 0 | 1 | 1 |
| 4 | shaped_return | 5 | 399.10544 | 1.5501035 | 397.846 | 400.17119 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 5 | 3900 | 100 | 3820 | 3980 |
| 4 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | trap_visits | 5 | 602.8 | 7.8549348 | 597.2 | 609.2 |
| 4 | residual_max | 5 | 2.0902731e-07 | 3.4955504e-08 | 1.8205604e-07 | 2.3599857e-07 |
| 4 | local_defect_sum | 5 | -0.073625 | 0.012312262 | -0.083125 | -0.064125 |
| 4 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 4 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | excess_trap_vs_sparse | 5 | -81 | 9.8742088 | -88.2 | -73.8 |
| 5 | goals | 5 | 343.2 | 2.1679483 | 341.4 | 344.8 |
| 5 | truncations | 5 | 1 | 0 | 1 | 1 |
| 5 | shaped_return | 5 | 400.238 | 2.282451 | 398.34106 | 401.9569 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 5 | 3880 | 83.666003 | 3820 | 3940 |
| 5 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | trap_visits | 5 | 603.2 | 8.3486526 | 598.8 | 610.8 |
| 5 | residual_max | 5 | 1.4009406e-16 | 4.951567e-17 | 1.0547119e-16 | 1.8158422e-16 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 5 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 5 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 5 | excess_trap_vs_sparse | 5 | -80.6 | 9.7108187 | -87.8 | -73.4 |
| 6 | goals | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 6 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 6 | shaped_return | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4940 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 683.8 | 5.7183914 | 679.2 | 688 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 346 | 2.8284271 | 343.6 | 348 |
| 7 | truncations | 5 | 0.4 | 0.54772256 | 0 | 0.8 |
| 7 | shaped_return | 5 | 475.533 | 2.9092693 | 473.1125 | 477.6645 |
| 7 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 5 | 3740 | 114.01754 | 3660 | 3840 |
| 7 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | trap_visits | 5 | 744.6 | 7.7006493 | 738.6 | 750.6 |
| 7 | residual_max | 5 | 0.15038695 | 0.001799135 | 0.14898147 | 0.15169827 |
| 7 | local_defect_sum | 5 | -94.879 | 0.77091991 | -95.449 | -94.255 |
| 7 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 5 | 60.8 | 13.103435 | 50.6 | 71 |
| 8 | goals | 5 | 376 | 8.6890736 | 369.6 | 382.405 |
| 8 | truncations | 5 | 4.8 | 1.6431677 | 3.6 | 6 |
| 8 | shaped_return | 5 | 606.8205 | 10.548932 | 599.015 | 614.63093 |
| 8 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 5 | 2040 | 114.01754 | 1960 | 2120.5 |
| 8 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | trap_visits | 5 | 810.2 | 51.82374 | 771 | 848.2 |
| 8 | residual_max | 5 | 4.8325695e-16 | 1.4704483e-16 | 3.6871958e-16 | 6.0480086e-16 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 5 | 126.4 | 53.059401 | 87 | 165.8 |
| 9 | goals | 5 | 306.4 | 2.0736441 | 304.8 | 308 |
| 9 | truncations | 5 | 1 | 0 | 1 | 1 |
| 9 | shaped_return | 5 | 311.98842 | 2.0526139 | 310.4075 | 313.56947 |
| 9 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 5 | 4780 | 83.666003 | 4720 | 4840 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | trap_visits | 5 | 735 | 2.3452079 | 733.6 | 737.2 |
| 9 | residual_max | 5 | 2.6732515e-16 | 1.5120867e-16 | 1.5542438e-16 | 3.7922593e-16 |
| 9 | local_defect_sum | 5 | -9.0001061e-17 | 1.2413393e-16 | -1.8918523e-16 | 4.9023035e-18 |
| 9 | beta_final | 5 | 4.5474735e-13 | 0 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 5 | 421.8 | 15.205262 | 410.2 | 433.4 |
| 9 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 5 | 51.2 | 7.0142712 | 46.4 | 57.2 |
| 10 | goals | 5 | 380.8 | 1.3038405 | 379.8 | 381.8 |
| 10 | truncations | 5 | 1 | 0 | 1 | 1 |
| 10 | shaped_return | 5 | 498.372 | 1.4530811 | 497.21525 | 499.48688 |
| 10 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 5 | 3020 | 83.666003 | 2960 | 3080 |
| 10 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | trap_visits | 5 | 567.8 | 5.8906706 | 563.4 | 572.6 |
| 10 | residual_max | 5 | 3.7759772e-07 | 2.8207224e-08 | 3.5736927e-07 | 3.9782616e-07 |
| 10 | local_defect_sum | 5 | -0.133 | 0.0099353378 | -0.140125 | -0.125875 |
| 10 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 10 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 10 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 10 | excess_trap_vs_sparse | 5 | -116 | 10.392305 | -124 | -107.4 |
| 11 | goals | 5 | 352.6 | 25.035974 | 334 | 371.2 |
| 11 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 11 | shaped_return | 5 | 435.13531 | 56.944692 | 393.20238 | 477.02875 |
| 11 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 5 | 3640 | 634.82281 | 3160 | 4120 |
| 11 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | trap_visits | 5 | 649.8 | 62.894356 | 601.2 | 697 |
| 11 | residual_max | 5 | 2.6134767e-16 | 1.1442453e-16 | 1.8202556e-16 | 3.5790766e-16 |
| 11 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 5 | 0.175 | 0.06846532 | 0.125 | 0.225 |
| 11 | early_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 11 | total_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 11 | excess_trap_vs_sparse | 5 | -34 | 61.870833 | -80.4 | 13.6 |
| 12 | goals | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 12 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 12 | shaped_return | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 12 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4940 |
| 12 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | trap_visits | 5 | 683.8 | 5.7183914 | 679.2 | 688 |
| 12 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 13 | goals | 5 | 252.4 | 75.035325 | 197.8 | 311.4 |
| 13 | truncations | 5 | 11.4 | 9.1815031 | 4.2 | 18.2 |
| 13 | shaped_return | 5 | 467.19475 | 59.719337 | 423.727 | 514.63312 |
| 13 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 13 | threshold_restricted | 5 | 5320 | 1520.5262 | 4140 | 6480 |
| 13 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | trap_visits | 5 | 1107.2 | 21.856349 | 1090.4 | 1124 |
| 13 | residual_max | 5 | 0.22572393 | 0.0027007104 | 0.2234722 | 0.22765965 |
| 13 | local_defect_sum | 5 | -62.418 | 62.534586 | -109.90875 | -14.92725 |
| 13 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 5 | 423.4 | 23.147354 | 405.2 | 441.6 |
| 14 | goals | 5 | 1.4 | 2.1908902 | 0 | 3.4 |
| 14 | truncations | 5 | 38.8 | 1.7888544 | 37.2 | 40 |
| 14 | shaped_return | 5 | 218.21825 | 4.12463 | 215.74463 | 221.96238 |
| 14 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | greedy_path_success_only | 0 | — | — | — | — |
| 14 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 14 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 14 | trap_visits | 5 | 5303.2 | 130.79641 | 5182.8 | 5375.805 |
| 14 | residual_max | 5 | 1.0766496e-15 | 3.5095985e-17 | 1.0497767e-15 | 1.1023613e-15 |
| 14 | local_defect_sum | 5 | 2.4413943e-13 | 5.1773133e-15 | 2.3956677e-13 | 2.4714675e-13 |
| 14 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 5 | 4619.4 | 131.42032 | 4499.8 | 4691.8 |
| 15 | goals | 5 | 299.2 | 1.3038405 | 298 | 300 |
| 15 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 15 | shaped_return | 5 | 307.52979 | 1.2779412 | 306.35614 | 308.25447 |
| 15 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4920 |
| 15 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | trap_visits | 5 | 807.6 | 24.079037 | 786.6 | 822.8 |
| 15 | residual_max | 5 | 3.3262046e-16 | 1.9863115e-16 | 2.094686e-16 | 5.1244521e-16 |
| 15 | local_defect_sum | 5 | -6.845328e-16 | 2.2397256e-16 | -8.4746144e-16 | -5.0067234e-16 |
| 15 | beta_final | 5 | 6.8212103e-13 | 0 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 5 | 604.8 | 8.871302 | 598.8 | 612 |
| 15 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 5 | 123.8 | 28.331961 | 97.6 | 141.6 |
| 16 | goals | 5 | 352.4 | 1.5165751 | 351.2 | 353.4 |
| 16 | truncations | 5 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 5 | 442.19281 | 1.5750611 | 440.95795 | 443.32812 |
| 16 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 5 | 3680 | 109.54451 | 3580 | 3760 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | trap_visits | 5 | 739.6 | 28.023205 | 717.8 | 761.4 |
| 16 | residual_max | 5 | 5.360539e-07 | 2.7698944e-08 | 5.1582545e-07 | 5.5628235e-07 |
| 16 | local_defect_sum | 5 | -0.29390625 | 0.018893009 | -0.30815625 | -0.277875 |
| 16 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 5 | 55.8 | 32.13565 | 31.2 | 80.4 |
| 17 | goals | 5 | 351.4 | 0.54772256 | 351 | 351.8 |
| 17 | truncations | 5 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 5 | 441.41481 | 0.79741431 | 440.79853 | 442.03109 |
| 17 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 5 | 3700 | 70.710678 | 3640 | 3760 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | trap_visits | 5 | 752 | 28.390139 | 730.8 | 773.2 |
| 17 | residual_max | 5 | 5.5818328e-16 | 1.6091708e-16 | 4.4817703e-16 | 6.9344216e-16 |
| 17 | local_defect_sum | 5 | 5.3688651e-14 | 1.0162294e-15 | 5.2898311e-14 | 5.443597e-14 |
| 17 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 17 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 5 | 68.2 | 32.934784 | 43.2 | 93.2 |
| 18 | goals | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 18 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 18 | shaped_return | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 18 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4940 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | trap_visits | 5 | 683.8 | 5.7183914 | 679.2 | 688 |
| 18 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 19 | goals | 5 | 0 | 0 | 0 | 0 |
| 19 | truncations | 5 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 5 | 248.9935 | 0.09931956 | 248.9154 | 249.062 |
| 19 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | trap_visits | 5 | 9962.8 | 7.5630682 | 9956 | 9967.6 |
| 19 | residual_max | 5 | 0.19215529 | 0.033380828 | 0.16283114 | 0.2192246 |
| 19 | local_defect_sum | 5 | -5.983 | 0.18009026 | -6.127 | -5.861 |
| 19 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 5 | 9279 | 7.5166482 | 9273.6 | 9285 |
| 20 | goals | 5 | 0 | 0 | 0 | 0 |
| 20 | truncations | 5 | 40 | 0 | 40 | 40 |
| 20 | shaped_return | 5 | 273.7935 | 21.887765 | 257.08911 | 290.669 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 6609.6 | 4011.2309 | 3316.4 | 9578 |
| 20 | residual_max | 5 | 8.2857945e-16 | 4.1646656e-16 | 5.0255833e-16 | 1.1429256e-15 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 5 | 5925.8 | 4011.0365 | 2633.6 | 8890.87 |
| 21 | goals | 5 | 296 | 1.5811388 | 294.8 | 297.2 |
| 21 | truncations | 5 | 2 | 0 | 2 | 2 |
| 21 | shaped_return | 5 | 307.13589 | 1.7468101 | 305.76697 | 308.5048 |
| 21 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 5 | 4960 | 151.65751 | 4820 | 5060 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | trap_visits | 5 | 831 | 48.150805 | 800.2 | 873.6 |
| 21 | residual_max | 5 | 4.3708123e-16 | 3.6122986e-16 | 1.6274167e-16 | 7.2369895e-16 |
| 21 | local_defect_sum | 5 | -3.168949e-16 | 1.28583e-16 | -4.2890327e-16 | -2.2704312e-16 |
| 21 | beta_final | 5 | 9.094947e-13 | 0 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 5 | 666.4 | 8.5029407 | 659.2 | 673.4 |
| 21 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 5 | 147.2 | 51.997115 | 112.6 | 194.2 |
| 22 | goals | 5 | 332.2 | 20.583974 | 322.6 | 350.8 |
| 22 | truncations | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 22 | shaped_return | 5 | 408.35381 | 45.531657 | 387.26638 | 449.2365 |
| 22 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 5 | 4120 | 580.51701 | 3580 | 4440 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | trap_visits | 5 | 768.6 | 101.11034 | 685.6 | 843.8 |
| 22 | residual_max | 5 | 7.417098e-07 | 9.5357823e-08 | 6.7428163e-07 | 8.2262359e-07 |
| 22 | local_defect_sum | 5 | -0.4453125 | 0.055381313 | -0.4880625 | -0.40372031 |
| 22 | beta_final | 5 | 0.15 | 0.055901699 | 0.125 | 0.2 |
| 22 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 22 | total_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 22 | excess_trap_vs_sparse | 5 | 84.8 | 98.963124 | 4.6 | 158.4 |
| 23 | goals | 5 | 321.8 | 1.3038405 | 320.8 | 322.8 |
| 23 | truncations | 5 | 3 | 0 | 3 | 3 |
| 23 | shaped_return | 5 | 386.95613 | 1.5217043 | 385.77188 | 388.14038 |
| 23 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 5 | 4380 | 109.54451 | 4280 | 4460 |
| 23 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | trap_visits | 5 | 809 | 142.5798 | 698.4 | 918.04 |
| 23 | residual_max | 5 | 3.6242702e-16 | 2.8246906e-16 | 1.7252003e-16 | 5.9030914e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 23 | early_decays | 5 | 3 | 0 | 3 | 3 |
| 23 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 23 | excess_trap_vs_sparse | 5 | 125.2 | 142.06935 | 15.2 | 235.2 |
| 24 | goals | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 24 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 24 | shaped_return | 5 | 300.4 | 4.0987803 | 297 | 303.4 |
| 24 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 5 | 4820 | 148.32397 | 4700 | 4940 |
| 24 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | trap_visits | 5 | 683.8 | 5.7183914 | 679.2 | 688 |
| 24 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 25 | goals | 5 | 0 | 0 | 0 | 0 |
| 25 | truncations | 5 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 5 | 474.146 | 16.331262 | 462.487 | 487.712 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 8368.6 | 1020.0158 | 7616.2 | 9276.8 |
| 25 | residual_max | 5 | 0.46194638 | 0.1528068 | 0.32367041 | 0.56617931 |
| 25 | local_defect_sum | 5 | -57.928 | 31.559207 | -80.706 | -31.676 |
| 25 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 5 | 7684.8 | 1021.5012 | 6934.4 | 8595.2 |
| 26 | goals | 5 | 0 | 0 | 0 | 0 |
| 26 | truncations | 5 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 5 | 572.737 | 47.802279 | 532.923 | 608.339 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 4403.6 | 4940.3881 | 689.2 | 8118 |
| 26 | residual_max | 5 | 2.4611643e-15 | 1.0205922e-15 | 1.5519898e-15 | 3.0478329e-15 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 5 | 3719.8 | 4940.1142 | 6 | 7433.6 |
| 27 | goals | 5 | 270.2 | 5.0695167 | 266.4 | 274 |
| 27 | truncations | 5 | 4.2 | 0.4472136 | 4 | 4.6 |
| 27 | shaped_return | 5 | 293.00727 | 3.9983486 | 289.70641 | 295.82847 |
| 27 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 5 | 5520 | 109.54451 | 5440 | 5620 |
| 27 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | trap_visits | 5 | 899 | 257.75667 | 724.8 | 1134.4 |
| 27 | residual_max | 5 | 1.0822065e-15 | 4.0881865e-16 | 7.8769545e-16 | 1.4281405e-15 |
| 27 | local_defect_sum | 5 | -6.8574328e-16 | 4.5454248e-16 | -1.0289958e-15 | -2.9476477e-16 |
| 27 | beta_final | 5 | 1.8189894e-12 | 0 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 5 | 1159 | 37.549967 | 1131.78 | 1192.41 |
| 27 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 5 | 215.2 | 259.42475 | 41.6 | 452.8 |
| 28 | goals | 5 | 281.2 | 11.562872 | 273.8 | 291.8 |
| 28 | truncations | 5 | 4.8 | 0.4472136 | 4.4 | 5 |
| 28 | shaped_return | 5 | 338.97506 | 20.448048 | 327.43109 | 357.49641 |
| 28 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 5 | 5260 | 409.87803 | 4920 | 5540 |
| 28 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | trap_visits | 5 | 941 | 327.19719 | 708 | 1228.6 |
| 28 | residual_max | 5 | 1.5373621e-06 | 1.8092875e-07 | 1.4025058e-06 | 1.6722185e-06 |
| 28 | local_defect_sum | 5 | -1.0723125 | 0.07479247 | -1.1204062 | -1.0028437 |
| 28 | beta_final | 5 | 0.075 | 0.02795085 | 0.0625 | 0.1 |
| 28 | early_decays | 5 | 4.6 | 0.54772256 | 4.2 | 5 |
| 28 | total_decays | 5 | 4.8 | 0.4472136 | 4.4 | 5 |
| 28 | excess_trap_vs_sparse | 5 | 257.2 | 328.53797 | 24.8 | 547 |
| 29 | goals | 5 | 277.2 | 15.139353 | 266 | 290.6 |
| 29 | truncations | 5 | 5 | 0.70710678 | 4.4 | 5.6 |
| 29 | shaped_return | 5 | 333.60959 | 26.722302 | 313.37116 | 357.64916 |
| 29 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 5 | 5300 | 324.03703 | 5020 | 5540 |
| 29 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | trap_visits | 5 | 966.4 | 350.49722 | 717.4 | 1275.4 |
| 29 | residual_max | 5 | 1.1309681e-15 | 6.0107641e-16 | 6.6324643e-16 | 1.5986899e-15 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.06875 | 0.03423266 | 0.04375 | 0.1 |
| 29 | early_decays | 5 | 5 | 0.70710678 | 4.4 | 5.6 |
| 29 | total_decays | 5 | 5 | 0.70710678 | 4.4 | 5.6 |
| 29 | excess_trap_vs_sparse | 5 | 282.6 | 351.59181 | 34.2 | 593.8 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 1 − 18 | goals | 25 | 2.8284271 | 22.8, 27.2 | 5 / 0 / 0 |
| 1 − 18 | trap_visits | 3.2 | 1.0954451 | 2.4, 4.2 | 5 / 0 / 0 |
| 2 − 18 | goals | 83.6 | 4.7222876 | 80, 87.2 | 5 / 0 / 0 |
| 2 − 18 | trap_visits | -192.8 | 5.5407581 | -197.2, -188.4 | 0 / 0 / 5 |
| 3 − 18 | goals | 4 | 5.3851648 | 0.6, 8.8 | 4 / 1 / 0 |
| 3 − 18 | trap_visits | 15 | 11.445523 | 6.2, 23.8 | 5 / 0 / 0 |
| 4 − 18 | goals | 41.8 | 3.5637059 | 39, 44.6 | 5 / 0 / 0 |
| 4 − 18 | trap_visits | -81 | 9.8742088 | -88.2, -73.8 | 0 / 0 / 5 |
| 5 − 18 | goals | 42.8 | 4.1472883 | 39.8, 46.4 | 5 / 0 / 0 |
| 5 − 18 | trap_visits | -80.6 | 9.7108187 | -87.8, -73.4 | 0 / 0 / 5 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 18 | goals | 45.6 | 4.9799598 | 41.6, 49.4 | 5 / 0 / 0 |
| 7 − 18 | trap_visits | 60.8 | 13.103435 | 50.6, 71 | 5 / 0 / 0 |
| 8 − 18 | goals | 75.6 | 10.089599 | 67.8, 83.4 | 5 / 0 / 0 |
| 8 − 18 | trap_visits | 126.4 | 53.059401 | 87, 165.8 | 5 / 0 / 0 |
| 9 − 18 | goals | 6 | 2.9154759 | 3.6, 8.4 | 5 / 0 / 0 |
| 9 − 18 | trap_visits | 51.2 | 7.0142712 | 46.4, 57.2 | 5 / 0 / 0 |
| 10 − 18 | goals | 80.4 | 4.4497191 | 77, 83.8 | 5 / 0 / 0 |
| 10 − 18 | trap_visits | -116 | 10.392305 | -124, -107.4 | 0 / 0 / 5 |
| 11 − 18 | goals | 52.2 | 22.906331 | 35, 69.4 | 5 / 0 / 0 |
| 11 − 18 | trap_visits | -34 | 61.870833 | -80.4, 13.6 | 2 / 0 / 3 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 13 − 18 | goals | -48 | 76.730046 | -103.6, 12.4 | 2 / 0 / 3 |
| 13 − 18 | trap_visits | 423.4 | 23.147354 | 405.2, 441.6 | 5 / 0 / 0 |
| 14 − 18 | goals | -299 | 3.391165 | -301.6, -296.4 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | 4619.4 | 131.42032 | 4499.8, 4691.8 | 5 / 0 / 0 |
| 15 − 18 | goals | -1.2 | 4.5497253 | -4.6, 2.6 | 2 / 0 / 3 |
| 15 − 18 | trap_visits | 123.8 | 28.331961 | 97.6, 141.6 | 5 / 0 / 0 |
| 16 − 18 | goals | 52 | 3.3166248 | 49.4, 54.6 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | 55.8 | 32.13565 | 31.2, 80.4 | 5 / 0 / 0 |
| 17 − 18 | goals | 51 | 4.1833001 | 47.8, 54.2 | 5 / 0 / 0 |
| 17 − 18 | trap_visits | 68.2 | 32.934784 | 43.2, 93.2 | 5 / 0 / 0 |
| 19 − 18 | goals | -300.4 | 4.0987803 | -303.4, -297 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | 9279 | 7.5166482 | 9273.6, 9285 | 5 / 0 / 0 |
| 20 − 18 | goals | -300.4 | 4.0987803 | -303.4, -297 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 5925.8 | 4011.0365 | 2633.6, 8890.87 | 5 / 0 / 0 |
| 21 − 18 | goals | -4.4 | 3.8470768 | -7.4, -1.4 | 0 / 1 / 4 |
| 21 − 18 | trap_visits | 147.2 | 51.997115 | 112.6, 194.2 | 5 / 0 / 0 |
| 22 − 18 | goals | 31.8 | 18.806914 | 21.6, 48.6 | 5 / 0 / 0 |
| 22 − 18 | trap_visits | 84.8 | 98.963124 | 4.6, 158.4 | 3 / 0 / 2 |
| 23 − 18 | goals | 21.4 | 3.0495901 | 19.2, 24 | 5 / 0 / 0 |
| 23 − 18 | trap_visits | 125.2 | 142.06935 | 15.2, 235.2 | 3 / 0 / 2 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 25 − 18 | goals | -300.4 | 4.0987803 | -303.4, -297 | 0 / 0 / 5 |
| 25 − 18 | trap_visits | 7684.8 | 1021.5012 | 6934.4, 8595.2 | 5 / 0 / 0 |
| 26 − 18 | goals | -300.4 | 4.0987803 | -303.4, -297 | 0 / 0 / 5 |
| 26 − 18 | trap_visits | 3719.8 | 4940.1142 | 6, 7433.6 | 4 / 0 / 1 |
| 27 − 18 | goals | -30.2 | 5.7183914 | -35.4, -26.6 | 0 / 0 / 5 |
| 27 − 18 | trap_visits | 215.2 | 259.42475 | 41.6, 452.8 | 5 / 0 / 0 |
| 28 − 18 | goals | -19.2 | 9.4445752 | -25, -10.6 | 0 / 0 / 5 |
| 28 − 18 | trap_visits | 257.2 | 328.53797 | 24.8, 547 | 4 / 0 / 1 |
| 29 − 18 | goals | -23.2 | 13.217413 | -32.4, -11.6 | 0 / 0 / 5 |
| 29 − 18 | trap_visits | 282.6 | 351.59181 | 34.2, 593.8 | 4 / 0 / 1 |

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
| 0 | goals | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 0 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 0 | shaped_return | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 5 | 4740 | 114.01754 | 4660 | 4840 |
| 0 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | trap_visits | 5 | 674 | 5.7445626 | 669.8 | 678.2 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 311.6 | 2.0736441 | 310 | 313.2 |
| 1 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 1 | shaped_return | 5 | 384.01737 | 2.1857284 | 382.29675 | 385.68937 |
| 1 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 5 | 4560 | 114.01754 | 4460 | 4640 |
| 1 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | trap_visits | 5 | 789 | 8.4557673 | 782.6 | 795.4 |
| 1 | residual_max | 5 | 0.060529232 | 0.0031790932 | 0.05837192 | 0.063111063 |
| 1 | local_defect_sum | 5 | -11.34775 | 0.17896272 | -11.4875 | -11.21475 |
| 1 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 5 | 115 | 6.670832 | 108.8 | 119.6 |
| 2 | goals | 5 | 365.8 | 1.3038405 | 365 | 367 |
| 2 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 2 | shaped_return | 5 | 453.56537 | 1.3412195 | 452.73675 | 454.80175 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 5 | 3260 | 114.01754 | 3160 | 3340 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 597.6 | 3.6469165 | 595 | 600.6 |
| 2 | residual_max | 5 | 1.1072416e-16 | 3.4221734e-17 | 8.3557037e-17 | 1.3716356e-16 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 5 | -76.4 | 2.4083189 | -78.2 | -74.4 |
| 3 | goals | 5 | 306.2 | 2.5884358 | 304.4 | 308.2 |
| 3 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 3 | shaped_return | 5 | 308.33746 | 2.6022175 | 306.519 | 310.36548 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 5 | 4700 | 70.710678 | 4640 | 4760 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 680.8 | 8.4380092 | 674.2 | 687.4 |
| 3 | residual_max | 5 | 6.6027161e-17 | 1.7090347e-17 | 5.1855413e-17 | 7.859237e-17 |
| 3 | local_defect_sum | 5 | -8.2593044e-17 | 5.140336e-17 | -1.2421543e-16 | -4.955718e-17 |
| 3 | beta_final | 5 | 2.2737368e-13 | 0 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 5 | 416 | 100.26714 | 361.2 | 503.455 |
| 3 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 5 | 6.8 | 9.3648278 | -0.6 | 14.2 |
| 4 | goals | 5 | 334.2 | 2.0493902 | 332.6 | 335.8 |
| 4 | truncations | 5 | 1 | 0 | 1 | 1 |
| 4 | shaped_return | 5 | 377.60806 | 2.1418705 | 375.92944 | 379.28669 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 5 | 4000 | 70.710678 | 3940 | 4060 |
| 4 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | trap_visits | 5 | 647.4 | 9.2357999 | 640.8 | 654.8 |
| 4 | residual_max | 5 | 1.65199e-07 | 2.7698945e-08 | 1.4497055e-07 | 1.8879886e-07 |
| 4 | local_defect_sum | 5 | -0.0581875 | 0.0097563081 | -0.0665 | -0.0510625 |
| 4 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 4 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | excess_trap_vs_sparse | 5 | -26.6 | 5.2249402 | -30.4 | -22.8 |
| 5 | goals | 5 | 334.4 | 0.89442719 | 333.6 | 335 |
| 5 | truncations | 5 | 1 | 0 | 1 | 1 |
| 5 | shaped_return | 5 | 377.90606 | 0.95372365 | 377.06496 | 378.56444 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 5 | 4060 | 89.442719 | 3980 | 4100 |
| 5 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | trap_visits | 5 | 642.6 | 4.5607017 | 639.4 | 645.8 |
| 5 | residual_max | 5 | 1.0320269e-16 | 4.4129379e-17 | 6.7414669e-17 | 1.3614356e-16 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 5 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 5 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 5 | excess_trap_vs_sparse | 5 | -31.4 | 4.2190046 | -34.4 | -28.2 |
| 6 | goals | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 6 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 6 | shaped_return | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 5 | 4740 | 114.01754 | 4660 | 4840 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 674 | 5.7445626 | 669.8 | 678.2 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 292.2 | 2.1679483 | 290.6 | 294 |
| 7 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 7 | shaped_return | 5 | 439.84425 | 2.3558136 | 438.07875 | 441.7715 |
| 7 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 7 | threshold_restricted | 5 | 4960 | 151.65751 | 4820 | 5060 |
| 7 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 7 | trap_visits | 5 | 1463 | 10.77033 | 1453.4 | 1470 |
| 7 | residual_max | 5 | 0.12510478 | 0.0022176352 | 0.12340938 | 0.12680017 |
| 7 | local_defect_sum | 5 | -13.2015 | 0.22206137 | -13.334 | -13.0025 |
| 7 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 5 | 789 | 11.335784 | 779.4 | 796.4 |
| 8 | goals | 5 | 351.2 | 2.9495762 | 349.2 | 353.8 |
| 8 | truncations | 5 | 6.2 | 0.83666003 | 5.6 | 6.8 |
| 8 | shaped_return | 5 | 522.8895 | 3.4043332 | 520.668 | 525.93075 |
| 8 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 5 | 2800 | 100 | 2720 | 2880 |
| 8 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | trap_visits | 5 | 870.2 | 16.558985 | 855.6 | 880.6 |
| 8 | residual_max | 5 | 2.3226414e-16 | 5.5101551e-17 | 1.9078964e-16 | 2.7637101e-16 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 5 | 196.2 | 19.524344 | 178.6 | 209.4 |
| 9 | goals | 5 | 302.4 | 1.8165902 | 301 | 303.8 |
| 9 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 9 | shaped_return | 5 | 306.47591 | 1.8295427 | 305.05415 | 307.8813 |
| 9 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 5 | 4880 | 130.38405 | 4780 | 4980 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | trap_visits | 5 | 713.2 | 4.8682646 | 709.4 | 717 |
| 9 | residual_max | 5 | 1.4505533e-16 | 9.6046588e-17 | 8.5162051e-17 | 2.2949108e-16 |
| 9 | local_defect_sum | 5 | -1.7832903e-16 | 1.0924074e-16 | -2.6854641e-16 | -1.0490877e-16 |
| 9 | beta_final | 5 | 4.5474735e-13 | 0 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 5 | 606.6 | 73.029446 | 540.2 | 645 |
| 9 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 5 | 39.2 | 4.9699095 | 35.6 | 43.4 |
| 10 | goals | 5 | 330.6 | 1.8165902 | 329.2 | 332 |
| 10 | truncations | 5 | 2 | 0 | 2 | 2 |
| 10 | shaped_return | 5 | 375.78869 | 2.1562996 | 374.07081 | 377.52594 |
| 10 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 5 | 4200 | 158.11388 | 4080 | 4320 |
| 10 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | trap_visits | 5 | 689.6 | 2.607681 | 687.6 | 691.6 |
| 10 | residual_max | 5 | 2.5622702e-07 | 3.8439967e-08 | 2.2251294e-07 | 2.8319829e-07 |
| 10 | local_defect_sum | 5 | -0.1555625 | 0.012872193 | -0.1650625 | -0.1460625 |
| 10 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 10 | early_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 10 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 10 | excess_trap_vs_sparse | 5 | 15.6 | 3.5777088 | 12.6 | 18.2 |
| 11 | goals | 5 | 331 | 1.5811388 | 329.8 | 332.2 |
| 11 | truncations | 5 | 2 | 0 | 2 | 2 |
| 11 | shaped_return | 5 | 376.26787 | 1.6452296 | 374.93337 | 377.51012 |
| 11 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 5 | 4120 | 83.666003 | 4060 | 4180 |
| 11 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | trap_visits | 5 | 690.2 | 4.7644517 | 686.8 | 694.4 |
| 11 | residual_max | 5 | 1.1130869e-16 | 1.5163078e-17 | 9.7574103e-17 | 1.2007672e-16 |
| 11 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 11 | early_decays | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 11 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 11 | excess_trap_vs_sparse | 5 | 16.2 | 5.9329588 | 11 | 20.4 |
| 12 | goals | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 12 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 12 | shaped_return | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 12 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 5 | 4740 | 114.01754 | 4660 | 4840 |
| 12 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | trap_visits | 5 | 674 | 5.7445626 | 669.8 | 678.2 |
| 12 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 13 | goals | 5 | 0 | 0 | 0 | 0 |
| 13 | truncations | 5 | 40 | 0 | 40 | 40 |
| 13 | shaped_return | 5 | 261.80213 | 0.009688508 | 261.79463 | 261.80963 |
| 13 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 13 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | trap_visits | 5 | 9972.6 | 4.6151923 | 9969 | 9976.2 |
| 13 | residual_max | 5 | 0.2231222 | 2.9391563e-06 | 0.22311952 | 0.22312404 |
| 13 | local_defect_sum | 5 | 145.62675 | 0.031307447 | 145.60275 | 145.65075 |
| 13 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 5 | 9298.6 | 8.1731267 | 9293.195 | 9305.8 |
| 14 | goals | 5 | 9.4 | 19.907285 | 0.2 | 27.2 |
| 14 | truncations | 5 | 38 | 3.391165 | 35 | 39.8 |
| 14 | shaped_return | 5 | 176.48387 | 24.699123 | 165.125 | 198.65075 |
| 14 | greedy_success | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 14 | greedy_path_success_only | 1 | 20 | — | 20 | 20 |
| 14 | threshold_restricted | 5 | 9900 | 223.6068 | 9700 | 10000 |
| 14 | threshold_attainment | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 14 | trap_visits | 5 | 3183.2 | 96.792045 | 3095.8 | 3235.6 |
| 14 | residual_max | 5 | 9.4342288e-16 | 1.2705977e-16 | 8.4350287e-16 | 1.0361259e-15 |
| 14 | local_defect_sum | 5 | 1.7047058e-13 | 2.0236877e-15 | 1.6870949e-13 | 1.7171542e-13 |
| 14 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 5 | 2509.2 | 100.89945 | 2417.6 | 2564 |
| 15 | goals | 5 | 301.8 | 1.9235384 | 300.6 | 303.4 |
| 15 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 15 | shaped_return | 5 | 307.65819 | 1.930864 | 306.43608 | 309.25229 |
| 15 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 5 | 4900 | 70.710678 | 4840 | 4960 |
| 15 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | trap_visits | 5 | 746.2 | 6.9785385 | 741.8 | 752.2 |
| 15 | residual_max | 5 | 2.2015673e-16 | 2.3873449e-16 | 1.0168454e-16 | 4.3475142e-16 |
| 15 | local_defect_sum | 5 | -3.7815313e-16 | 2.2203222e-16 | -5.4446284e-16 | -2.1184341e-16 |
| 15 | beta_final | 5 | 6.8212103e-13 | 0 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 5 | 601.4 | 77.439008 | 532.2 | 642 |
| 15 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 5 | 72.2 | 9.2574294 | 65.8 | 80 |
| 16 | goals | 5 | 344 | 2.3452079 | 342.6 | 346 |
| 16 | truncations | 5 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 5 | 411.87134 | 2.4544843 | 410.39653 | 413.97034 |
| 16 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 5 | 3840 | 114.01754 | 3760 | 3940 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | trap_visits | 5 | 723.6 | 6.9856997 | 718.6 | 729.6 |
| 16 | residual_max | 5 | 3.4388363e-07 | 4.2310837e-08 | 3.1354096e-07 | 3.7422631e-07 |
| 16 | local_defect_sum | 5 | -0.18525 | 0.0097563081 | -0.192375 | -0.17634375 |
| 16 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 5 | 49.6 | 7.0922493 | 44.2 | 55 |
| 17 | goals | 5 | 343 | 1.5811388 | 341.8 | 344.2 |
| 17 | truncations | 5 | 2 | 0 | 2 | 2 |
| 17 | shaped_return | 5 | 410.95956 | 1.650747 | 409.69403 | 412.22509 |
| 17 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 5 | 3860 | 89.442719 | 3780 | 3900 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | trap_visits | 5 | 731.8 | 13.953494 | 721 | 742.6 |
| 17 | residual_max | 5 | 2.9049004e-16 | 1.2575457e-16 | 1.9356327e-16 | 3.8741682e-16 |
| 17 | local_defect_sum | 5 | 4.3713644e-14 | 6.1532576e-17 | 4.3666112e-14 | 4.3761175e-14 |
| 17 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 17 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 17 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 17 | excess_trap_vs_sparse | 5 | 57.8 | 14.149205 | 46.8 | 68.8 |
| 18 | goals | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 18 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 18 | shaped_return | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 18 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 5 | 4740 | 114.01754 | 4660 | 4840 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | trap_visits | 5 | 674 | 5.7445626 | 669.8 | 678.2 |
| 18 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 19 | goals | 5 | 0 | 0 | 0 | 0 |
| 19 | truncations | 5 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 5 | 340.1455 | 5.6011069 | 336.397 | 345.2195 |
| 19 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | trap_visits | 5 | 8755.4 | 743.21551 | 8259.4 | 9407.2 |
| 19 | residual_max | 5 | 0.29749459 | 5.665248e-06 | 0.29749004 | 0.29749872 |
| 19 | local_defect_sum | 5 | 176.921 | 10.763672 | 169.824 | 186.659 |
| 19 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 5 | 8081.4 | 742.41316 | 7583.4 | 8733.6 |
| 20 | goals | 5 | 0 | 0 | 0 | 0 |
| 20 | truncations | 5 | 40 | 0 | 40 | 40 |
| 20 | shaped_return | 5 | 193.4395 | 1.4179071 | 192.55977 | 194.6525 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 4799 | 85.079375 | 4726.4 | 4851.8 |
| 20 | residual_max | 5 | 7.3564244e-16 | 7.5094876e-17 | 6.8480759e-16 | 7.9290322e-16 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 5 | 4125 | 87.569972 | 4049.2 | 4177.6 |
| 21 | goals | 5 | 304.4 | 8.4734881 | 298.2 | 310.62 |
| 21 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 21 | shaped_return | 5 | 312.19945 | 8.7909201 | 305.80074 | 318.79471 |
| 21 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 5 | 4760 | 260.7681 | 4520 | 4900 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | trap_visits | 5 | 766.2 | 37.231707 | 735 | 788.8 |
| 21 | residual_max | 5 | 2.0202713e-16 | 8.8372288e-17 | 1.326431e-16 | 2.7141115e-16 |
| 21 | local_defect_sum | 5 | -3.7286099e-16 | 3.4419611e-16 | -6.4130844e-16 | -1.0441354e-16 |
| 21 | beta_final | 5 | 9.094947e-13 | 0 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 5 | 546.8 | 266.784 | 345.395 | 718.8 |
| 21 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 5 | 92.2 | 36.622398 | 61 | 116.6 |
| 22 | goals | 5 | 323.8 | 0.83666003 | 323.2 | 324.4 |
| 22 | truncations | 5 | 3 | 0 | 3 | 3 |
| 22 | shaped_return | 5 | 372.23837 | 1.0467854 | 371.52837 | 373.08131 |
| 22 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 5 | 4340 | 89.442719 | 4260 | 4400 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | trap_visits | 5 | 822.4 | 3.3615473 | 819.8 | 825 |
| 22 | residual_max | 5 | 4.4502588e-07 | 3.6931926e-08 | 4.1805461e-07 | 4.7199714e-07 |
| 22 | local_defect_sum | 5 | -0.304 | 0.02352629 | -0.3218125 | -0.2838125 |
| 22 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 22 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 22 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 22 | excess_trap_vs_sparse | 5 | 148.4 | 7.8930349 | 142.4 | 154.6 |
| 23 | goals | 5 | 329.8 | 15.221695 | 322.6 | 343.4 |
| 23 | truncations | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 23 | shaped_return | 5 | 386.91731 | 34.200971 | 371.18306 | 417.51237 |
| 23 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 5 | 4180 | 327.10854 | 3880 | 4360 |
| 23 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | trap_visits | 5 | 821.4 | 19.04731 | 804.39 | 832.2 |
| 23 | residual_max | 5 | 2.8747719e-16 | 1.0680193e-16 | 1.9632121e-16 | 3.6460825e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 0.15 | 0.055901699 | 0.125 | 0.2 |
| 23 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 23 | total_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 23 | excess_trap_vs_sparse | 5 | 147.4 | 20.268202 | 129.8 | 160.2 |
| 24 | goals | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 24 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 24 | shaped_return | 5 | 305.2 | 2.3874673 | 303.4 | 307 |
| 24 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 5 | 4740 | 114.01754 | 4660 | 4840 |
| 24 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | trap_visits | 5 | 674 | 5.7445626 | 669.8 | 678.2 |
| 24 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 25 | goals | 5 | 0 | 0 | 0 | 0 |
| 25 | truncations | 5 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 5 | 660.044 | 21.635604 | 644.846 | 679.778 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 7914.6 | 1315.3451 | 7004.4 | 9054.2 |
| 25 | residual_max | 5 | 0.59498892 | 1.1116846e-05 | 0.59498009 | 0.59499718 |
| 25 | local_defect_sum | 5 | 315.028 | 41.752458 | 285.612 | 353.076 |
| 25 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 5 | 7240.6 | 1314.365 | 6330 | 8380.6 |
| 26 | goals | 5 | 0 | 0 | 0 | 0 |
| 26 | truncations | 5 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 5 | 364.449 | 39.183586 | 332.04125 | 393.246 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 5276.8 | 4371.4254 | 1815.2 | 8738.4 |
| 26 | residual_max | 5 | 1.3240293e-15 | 4.0603048e-17 | 1.2936493e-15 | 1.3544092e-15 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 5 | 4602.8 | 4371.1245 | 1141.4 | 8064.2 |
| 27 | goals | 5 | 286.4 | 2.607681 | 284.4 | 288.4 |
| 27 | truncations | 5 | 3.2 | 0.4472136 | 3 | 3.6 |
| 27 | shaped_return | 5 | 301.63164 | 1.8448622 | 300.25267 | 303.07497 |
| 27 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 5 | 5140 | 134.16408 | 5040 | 5240 |
| 27 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | trap_visits | 5 | 842.6 | 122.30004 | 753.4 | 947 |
| 27 | residual_max | 5 | 5.2120957e-16 | 2.9510662e-16 | 3.3632006e-16 | 7.9000112e-16 |
| 27 | local_defect_sum | 5 | -5.7398953e-16 | 1.025172e-15 | -1.3806053e-15 | 2.0141052e-16 |
| 27 | beta_final | 5 | 1.8189894e-12 | 0 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 5 | 980.2 | 75.084619 | 932 | 1044.4 |
| 27 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 5 | 168.6 | 121.99508 | 78.4 | 273.4 |
| 28 | goals | 5 | 304.4 | 3.6469165 | 301.8 | 307.6 |
| 28 | truncations | 5 | 4 | 0 | 4 | 4 |
| 28 | shaped_return | 5 | 361.36456 | 2.8881801 | 359.09194 | 363.57662 |
| 28 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 5 | 4680 | 148.32397 | 4560 | 4800 |
| 28 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | trap_visits | 5 | 866 | 230.59597 | 696.4 | 1049.6 |
| 28 | residual_max | 5 | 9.9793682e-07 | 1.8092875e-07 | 8.6308049e-07 | 1.1327931e-06 |
| 28 | local_defect_sum | 5 | -0.6566875 | 0.063200218 | -0.7065625 | -0.6068125 |
| 28 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 28 | early_decays | 5 | 4 | 0 | 4 | 4 |
| 28 | total_decays | 5 | 4 | 0 | 4 | 4 |
| 28 | excess_trap_vs_sparse | 5 | 192 | 230.39097 | 22.2 | 376 |
| 29 | goals | 5 | 302.6 | 3.2863353 | 300.2 | 305.6 |
| 29 | truncations | 5 | 4 | 0 | 4 | 4 |
| 29 | shaped_return | 5 | 360.17131 | 1.7526568 | 359.03933 | 361.67481 |
| 29 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 5 | 4820 | 83.666003 | 4760 | 4880 |
| 29 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | trap_visits | 5 | 876.2 | 234.61607 | 705.6 | 1069.2 |
| 29 | residual_max | 5 | 8.4607627e-16 | 3.1799947e-16 | 6.117569e-16 | 1.070459e-15 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 29 | early_decays | 5 | 4 | 0 | 4 | 4 |
| 29 | total_decays | 5 | 4 | 0 | 4 | 4 |
| 29 | excess_trap_vs_sparse | 5 | 202.2 | 234.31005 | 30.8 | 395.6 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 1 − 18 | goals | 6.4 | 3.6469165 | 3.6, 9.2 | 5 / 0 / 0 |
| 1 − 18 | trap_visits | 115 | 6.670832 | 108.8, 119.6 | 5 / 0 / 0 |
| 2 − 18 | goals | 60.6 | 3.0495901 | 58.2, 63 | 5 / 0 / 0 |
| 2 − 18 | trap_visits | -76.4 | 2.4083189 | -78.2, -74.4 | 0 / 0 / 5 |
| 3 − 18 | goals | 1 | 4.8476799 | -2.4, 4.6 | 2 / 1 / 2 |
| 3 − 18 | trap_visits | 6.8 | 9.3648278 | -0.6, 14.2 | 3 / 0 / 2 |
| 4 − 18 | goals | 29 | 3.3166248 | 26.6, 31.6 | 5 / 0 / 0 |
| 4 − 18 | trap_visits | -26.6 | 5.2249402 | -30.4, -22.8 | 0 / 0 / 5 |
| 5 − 18 | goals | 29.2 | 2.8635642 | 27, 31.4 | 5 / 0 / 0 |
| 5 − 18 | trap_visits | -31.4 | 4.2190046 | -34.4, -28.2 | 0 / 0 / 5 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 18 | goals | -13 | 4.0620192 | -16.2, -9.8 | 0 / 0 / 5 |
| 7 − 18 | trap_visits | 789 | 11.335784 | 779.4, 796.4 | 5 / 0 / 0 |
| 8 − 18 | goals | 46 | 3.7416574 | 43, 48.6 | 5 / 0 / 0 |
| 8 − 18 | trap_visits | 196.2 | 19.524344 | 178.6, 209.4 | 5 / 0 / 0 |
| 9 − 18 | goals | -2.8 | 3.9623226 | -5.8, 0.2 | 1 / 1 / 3 |
| 9 − 18 | trap_visits | 39.2 | 4.9699095 | 35.6, 43.4 | 5 / 0 / 0 |
| 10 − 18 | goals | 25.4 | 2.7018512 | 23, 27.2 | 5 / 0 / 0 |
| 10 − 18 | trap_visits | 15.6 | 3.5777088 | 12.6, 18.2 | 5 / 0 / 0 |
| 11 − 18 | goals | 25.8 | 1.7888544 | 24.4, 27.2 | 5 / 0 / 0 |
| 11 − 18 | trap_visits | 16.2 | 5.9329588 | 11, 20.4 | 5 / 0 / 0 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 13 − 18 | goals | -305.2 | 2.3874673 | -307, -303.4 | 0 / 0 / 5 |
| 13 − 18 | trap_visits | 9298.6 | 8.1731267 | 9293.195, 9305.8 | 5 / 0 / 0 |
| 14 − 18 | goals | -295.8 | 20.729206 | -306.6, -277.2 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | 2509.2 | 100.89945 | 2417.6, 2564 | 5 / 0 / 0 |
| 15 − 18 | goals | -3.4 | 4.1593269 | -6.4, 0 | 1 / 0 / 4 |
| 15 − 18 | trap_visits | 72.2 | 9.2574294 | 65.8, 80 | 5 / 0 / 0 |
| 16 − 18 | goals | 38.8 | 3.1144823 | 36.4, 41.2 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | 49.6 | 7.0922493 | 44.2, 55 | 5 / 0 / 0 |
| 17 − 18 | goals | 37.8 | 2.0493902 | 36.2, 39.4 | 5 / 0 / 0 |
| 17 − 18 | trap_visits | 57.8 | 14.149205 | 46.8, 68.8 | 5 / 0 / 0 |
| 19 − 18 | goals | -305.2 | 2.3874673 | -307, -303.4 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | 8081.4 | 742.41316 | 7583.4, 8733.6 | 5 / 0 / 0 |
| 20 − 18 | goals | -305.2 | 2.3874673 | -307, -303.4 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 4125 | 87.569972 | 4049.2, 4177.6 | 5 / 0 / 0 |
| 21 − 18 | goals | -0.8 | 7.3959448 | -6.4, 4.61 | 2 / 0 / 3 |
| 21 − 18 | trap_visits | 92.2 | 36.622398 | 61, 116.6 | 5 / 0 / 0 |
| 22 − 18 | goals | 18.6 | 2.8809721 | 16.4, 20.8 | 5 / 0 / 0 |
| 22 − 18 | trap_visits | 148.4 | 7.8930349 | 142.4, 154.6 | 5 / 0 / 0 |
| 23 − 18 | goals | 24.6 | 15.54992 | 16, 38.8 | 5 / 0 / 0 |
| 23 − 18 | trap_visits | 147.4 | 20.268202 | 129.8, 160.2 | 5 / 0 / 0 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 25 − 18 | goals | -305.2 | 2.3874673 | -307, -303.4 | 0 / 0 / 5 |
| 25 − 18 | trap_visits | 7240.6 | 1314.365 | 6330, 8380.6 | 5 / 0 / 0 |
| 26 − 18 | goals | -305.2 | 2.3874673 | -307, -303.4 | 0 / 0 / 5 |
| 26 − 18 | trap_visits | 4602.8 | 4371.1245 | 1141.4, 8064.2 | 5 / 0 / 0 |
| 27 − 18 | goals | -18.8 | 3.9623226 | -21.6, -15.8 | 0 / 0 / 5 |
| 27 − 18 | trap_visits | 168.6 | 121.99508 | 78.4, 273.4 | 5 / 0 / 0 |
| 28 − 18 | goals | -0.8 | 4.4384682 | -4, 2.6 | 2 / 0 / 3 |
| 28 − 18 | trap_visits | 192 | 230.39097 | 22.2, 376 | 5 / 0 / 0 |
| 29 − 18 | goals | -2.6 | 3.2863353 | -5.2, 0 | 1 / 1 / 3 |
| 29 − 18 | trap_visits | 202.2 | 234.31005 | 30.8, 395.6 | 5 / 0 / 0 |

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
| 54 | naive_dense / q_learning / 0.01 / 250 / 0.5 / 0 | pilot_dense_scale |

| Arm | Metric | n | Mean | SD | 95% lower | 95% upper |
|---:|---|---:|---:|---:|---:|---:|
| 0 | goals | 5 | 304 | 3.8729833 | 301 | 307 |
| 0 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 0 | shaped_return | 5 | 304 | 3.8729833 | 301 | 307 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 0 | threshold_restricted | 5 | 4700 | 234.52079 | 4520 | 4880 |
| 0 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | trap_visits | 5 | 675.4 | 5.4129474 | 671.4 | 679.8 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 294.6 | 1.9493589 | 293.2 | 296.2 |
| 1 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 1 | shaped_return | 5 | 379.04037 | 1.9186999 | 377.65887 | 380.6245 |
| 1 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 1 | threshold_restricted | 5 | 4840 | 134.16408 | 4740 | 4940 |
| 1 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 1 | trap_visits | 5 | 918.6 | 14.673105 | 907.2 | 929.8 |
| 1 | residual_max | 5 | 0.1589563 | 0.0016750438 | 0.1575612 | 0.16004988 |
| 1 | local_defect_sum | 5 | 29.22575 | 0.098021841 | 29.1515 | 29.301 |
| 1 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | excess_trap_vs_sparse | 5 | 243.2 | 11.945711 | 234 | 252.4 |
| 2 | goals | 5 | 344.2 | 0.83666003 | 343.6 | 344.8 |
| 2 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 2 | shaped_return | 5 | 401.72388 | 0.87880016 | 401.06463 | 402.3785 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 2 | threshold_restricted | 5 | 3740 | 151.65751 | 3600 | 3840 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 686.4 | 6.1073726 | 681.8 | 691.2 |
| 2 | residual_max | 5 | 5.1856834e-17 | 1.1388719e-17 | 4.3235944e-17 | 6.0111906e-17 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | excess_trap_vs_sparse | 5 | 11 | 6.670832 | 5.8 | 15.8 |
| 3 | goals | 5 | 306.6 | 3.0495901 | 304.2 | 309 |
| 3 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 3 | shaped_return | 5 | 307.95926 | 3.0658471 | 305.54722 | 310.37129 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 3 | threshold_restricted | 5 | 4760 | 114.01754 | 4660 | 4840 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 666 | 10.124228 | 658 | 674 |
| 3 | residual_max | 5 | 3.0676407e-17 | 2.3566106e-17 | 1.3198642e-17 | 5.0725712e-17 |
| 3 | local_defect_sum | 5 | -7.4670947e-17 | 4.9547166e-17 | -1.0926989e-16 | -3.3686821e-17 |
| 3 | beta_final | 5 | 2.2737368e-13 | 0 | 2.2737368e-13 | 2.2737368e-13 |
| 3 | early_decays | 5 | 520.2 | 141.04148 | 416 | 633.4 |
| 3 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 3 | excess_trap_vs_sparse | 5 | -9.4 | 14.028542 | -19.8 | 1 |
| 4 | goals | 5 | 324.4 | 1.6733201 | 323.2 | 325.6 |
| 4 | truncations | 5 | 1 | 0 | 1 | 1 |
| 4 | shaped_return | 5 | 353.31319 | 1.7021352 | 352.07956 | 354.54681 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 4 | threshold_restricted | 5 | 4300 | 70.710678 | 4240 | 4360 |
| 4 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | trap_visits | 5 | 678.4 | 11.058933 | 668.8 | 686.4 |
| 4 | residual_max | 5 | 8.0913796e-08 | 3.2425166e-08 | 5.3942531e-08 | 1.0451365e-07 |
| 4 | local_defect_sum | 5 | -0.0285 | 0.011421009 | -0.0368125 | -0.019 |
| 4 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 4 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 4 | excess_trap_vs_sparse | 5 | 3 | 9 | -3.605 | 9.6 |
| 5 | goals | 5 | 319.8 | 5.8480766 | 315 | 324 |
| 5 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 5 | shaped_return | 5 | 343.21728 | 13.342792 | 332.94286 | 352.94187 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 5 | threshold_restricted | 5 | 4380 | 192.35384 | 4220 | 4520 |
| 5 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | trap_visits | 5 | 678.2 | 1.9235384 | 676.8 | 679.8 |
| 5 | residual_max | 5 | 2.9362064e-17 | 1.3527467e-17 | 1.9428903e-17 | 4.0207823e-17 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.1 | 0.03423266 | 0.075 | 0.125 |
| 5 | early_decays | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 5 | total_decays | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 5 | excess_trap_vs_sparse | 5 | 2.8 | 3.8340579 | -0.2 | 5.6 |
| 6 | goals | 5 | 304 | 3.8729833 | 301 | 307 |
| 6 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 6 | shaped_return | 5 | 304 | 3.8729833 | 301 | 307 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 6 | threshold_restricted | 5 | 4700 | 234.52079 | 4520 | 4880 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 675.4 | 5.4129474 | 671.4 | 679.8 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 7.2 | 1.0954451 | 6.4 | 8 |
| 7 | truncations | 5 | 35.2 | 0.4472136 | 35 | 35.6 |
| 7 | shaped_return | 5 | 221.9415 | 0.9435552 | 221.208 | 222.675 |
| 7 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | greedy_path_success_only | 0 | — | — | — | — |
| 7 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 7 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | trap_visits | 5 | 8413.8 | 38.499351 | 8381 | 8438.4 |
| 7 | residual_max | 5 | 0.34874647 | 4.507075e-06 | 0.34874243 | 0.34874878 |
| 7 | local_defect_sum | 5 | 177.503 | 0.80316055 | 176.8745 | 178.0995 |
| 7 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | excess_trap_vs_sparse | 5 | 7738.4 | 37.091778 | 7706.2 | 7762.4 |
| 8 | goals | 5 | 321.8 | 2.6832816 | 320 | 324.2 |
| 8 | truncations | 5 | 7.6 | 0.89442719 | 6.8 | 8 |
| 8 | shaped_return | 5 | 431.96925 | 2.9588565 | 429.95725 | 434.6425 |
| 8 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 8 | threshold_restricted | 5 | 3680 | 44.72136 | 3640 | 3700 |
| 8 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 8 | trap_visits | 5 | 943.4 | 6.8044103 | 937.4 | 947.8 |
| 8 | residual_max | 5 | 1.2386638e-16 | 2.8127055e-17 | 1.0488273e-16 | 1.4723209e-16 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | excess_trap_vs_sparse | 5 | 268 | 7.0356236 | 262.8 | 273.8 |
| 9 | goals | 5 | 305.8 | 2.0493902 | 304.4 | 307.4 |
| 9 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 9 | shaped_return | 5 | 308.26208 | 2.0593079 | 306.85029 | 309.86529 |
| 9 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 9 | threshold_restricted | 5 | 4740 | 134.16408 | 4640 | 4840 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | trap_visits | 5 | 678 | 9.0829511 | 671.395 | 685 |
| 9 | residual_max | 5 | 5.7592894e-17 | 4.5115379e-17 | 2.4323726e-17 | 9.1518278e-17 |
| 9 | local_defect_sum | 5 | -1.6075749e-16 | 8.3514881e-17 | -2.2439352e-16 | -9.5977678e-17 |
| 9 | beta_final | 5 | 4.5474735e-13 | 0 | 4.5474735e-13 | 4.5474735e-13 |
| 9 | early_decays | 5 | 644.2 | 92.044554 | 561 | 689.405 |
| 9 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 9 | excess_trap_vs_sparse | 5 | 2.6 | 10.334409 | -4 | 11.4 |
| 10 | goals | 5 | 324.6 | 2.5099801 | 322.4 | 326.4 |
| 10 | truncations | 5 | 2 | 0 | 2 | 2 |
| 10 | shaped_return | 5 | 354.37825 | 2.6015205 | 352.08987 | 356.2395 |
| 10 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 10 | threshold_restricted | 5 | 4340 | 89.442719 | 4300 | 4420 |
| 10 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | trap_visits | 5 | 688.2 | 7.5960516 | 683.4 | 694.8 |
| 10 | residual_max | 5 | 1.2137069e-07 | 4.5232187e-08 | 1.0114225e-07 | 1.6182759e-07 |
| 10 | local_defect_sum | 5 | -0.0676875 | 0.022056834 | -0.087875 | -0.0558125 |
| 10 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 10 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 10 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 10 | excess_trap_vs_sparse | 5 | 12.8 | 10.68644 | 4.795 | 22 |
| 11 | goals | 5 | 325.2 | 2.2803509 | 323.4 | 327 |
| 11 | truncations | 5 | 2 | 0 | 2 | 2 |
| 11 | shaped_return | 5 | 355.13719 | 2.436573 | 353.20006 | 357.07431 |
| 11 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 11 | threshold_restricted | 5 | 4300 | 122.47449 | 4200 | 4380 |
| 11 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 11 | trap_visits | 5 | 691.6 | 10.261579 | 682.4 | 697.8 |
| 11 | residual_max | 5 | 6.946054e-17 | 3.2500836e-17 | 4.6596269e-17 | 9.5462514e-17 |
| 11 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 11 | early_decays | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 11 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 11 | excess_trap_vs_sparse | 5 | 16.2 | 9.5760117 | 8 | 23 |
| 12 | goals | 5 | 304 | 3.8729833 | 301 | 307 |
| 12 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 12 | shaped_return | 5 | 304 | 3.8729833 | 301 | 307 |
| 12 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 12 | threshold_restricted | 5 | 4700 | 234.52079 | 4520 | 4880 |
| 12 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 12 | trap_visits | 5 | 675.4 | 5.4129474 | 671.4 | 679.8 |
| 12 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 13 | goals | 5 | 0 | 0 | 0 | 0 |
| 13 | truncations | 5 | 40 | 0 | 40 | 40 |
| 13 | shaped_return | 5 | 327.5805 | 5.9638811 | 323.15062 | 332.85337 |
| 13 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 13 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | trap_visits | 5 | 8513.6 | 997.2995 | 7771.8 | 9354 |
| 13 | residual_max | 5 | 0.52312013 | 4.248936e-06 | 0.52311672 | 0.52312323 |
| 13 | local_defect_sum | 5 | 277.836 | 11.54902 | 269.20875 | 288.02175 |
| 13 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 13 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 13 | excess_trap_vs_sparse | 5 | 7838.2 | 1000.6252 | 7095.6 | 8679.6 |
| 14 | goals | 5 | 182.4 | 27.844209 | 161.6 | 203.2 |
| 14 | truncations | 5 | 20 | 3.2403703 | 17.6 | 22.4 |
| 14 | shaped_return | 5 | 319.39425 | 32.355932 | 295.27287 | 343.51562 |
| 14 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 14 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 14 | threshold_restricted | 5 | 6600 | 509.90195 | 6220 | 7000 |
| 14 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 14 | trap_visits | 5 | 1778.2 | 112.58197 | 1694.4 | 1863.6 |
| 14 | residual_max | 5 | 5.1072614e-16 | 8.596714e-17 | 4.3651775e-16 | 5.7207868e-16 |
| 14 | local_defect_sum | 5 | 1.2552737e-13 | 1.1544097e-15 | 1.2468637e-13 | 1.2651269e-13 |
| 14 | beta_final | 5 | 0.75 | 0 | 0.75 | 0.75 |
| 14 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 14 | excess_trap_vs_sparse | 5 | 1102.8 | 114.91823 | 1018.2 | 1189.6 |
| 15 | goals | 5 | 307 | 2.5495098 | 304.8 | 308.8 |
| 15 | truncations | 5 | 2 | 0 | 2 | 2 |
| 15 | shaped_return | 5 | 310.44462 | 2.5577688 | 308.23392 | 312.26096 |
| 15 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 15 | threshold_restricted | 5 | 4720 | 83.666003 | 4660 | 4780 |
| 15 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | trap_visits | 5 | 683.8 | 7.9183332 | 678.395 | 690.6 |
| 15 | residual_max | 5 | 9.3855409e-17 | 4.7583962e-17 | 6.5301057e-17 | 1.3767802e-16 |
| 15 | local_defect_sum | 5 | -6.4285585e-17 | 8.4681104e-17 | -1.2803032e-16 | 5.6706285e-18 |
| 15 | beta_final | 5 | 6.8212103e-13 | 0 | 6.8212103e-13 | 6.8212103e-13 |
| 15 | early_decays | 5 | 655.2 | 21.158922 | 639 | 671.4 |
| 15 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 15 | excess_trap_vs_sparse | 5 | 8.4 | 6.8044103 | 3.2 | 13.6 |
| 16 | goals | 5 | 333.4 | 2.3021729 | 331.6 | 335.2 |
| 16 | truncations | 5 | 2 | 0 | 2 | 2 |
| 16 | shaped_return | 5 | 378.05978 | 2.5706549 | 376.06572 | 380.04577 |
| 16 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 16 | threshold_restricted | 5 | 4040 | 89.442719 | 3960 | 4100 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | trap_visits | 5 | 710.2 | 5.4954527 | 705.985 | 714 |
| 16 | residual_max | 5 | 1.4665626e-07 | 4.5232187e-08 | 1.1125647e-07 | 1.8205604e-07 |
| 16 | local_defect_sum | 5 | -0.0819375 | 0.01930829 | -0.0961875 | -0.06590625 |
| 16 | beta_final | 5 | 0.1875 | 0 | 0.1875 | 0.1875 |
| 16 | early_decays | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 16 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 16 | excess_trap_vs_sparse | 5 | 34.8 | 7.1902712 | 29.4 | 40.6 |
| 17 | goals | 5 | 325.4 | 8.7063195 | 318.8 | 332 |
| 17 | truncations | 5 | 2.4 | 0.54772256 | 2 | 2.8 |
| 17 | shaped_return | 5 | 361.70403 | 19.947003 | 346.83472 | 376.57466 |
| 17 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 17 | threshold_restricted | 5 | 4240 | 167.33201 | 4120 | 4380 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | trap_visits | 5 | 717.2 | 6.7601775 | 712.4 | 722.6 |
| 17 | residual_max | 5 | 1.7201495e-16 | 6.6604566e-17 | 1.2424397e-16 | 2.3052235e-16 |
| 17 | local_defect_sum | 5 | 3.0122259e-14 | 8.4846481e-15 | 2.3895122e-14 | 3.6349396e-14 |
| 17 | beta_final | 5 | 0.15 | 0.05134899 | 0.1125 | 0.1875 |
| 17 | early_decays | 5 | 2.4 | 0.54772256 | 2 | 2.8 |
| 17 | total_decays | 5 | 2.4 | 0.54772256 | 2 | 2.8 |
| 17 | excess_trap_vs_sparse | 5 | 41.8 | 3.4205263 | 39.2 | 44.2 |
| 18 | goals | 5 | 304 | 3.8729833 | 301 | 307 |
| 18 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 18 | shaped_return | 5 | 304 | 3.8729833 | 301 | 307 |
| 18 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 18 | threshold_restricted | 5 | 4700 | 234.52079 | 4520 | 4880 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | trap_visits | 5 | 675.4 | 5.4129474 | 671.4 | 679.8 |
| 18 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 19 | goals | 5 | 0 | 0 | 0 | 0 |
| 19 | truncations | 5 | 40 | 0 | 40 | 40 |
| 19 | shaped_return | 5 | 427.572 | 13.413233 | 417.8655 | 438.561 |
| 19 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 19 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | trap_visits | 5 | 7444.6 | 1918.8787 | 6081.79 | 8880.2 |
| 19 | residual_max | 5 | 0.69748886 | 9.195562e-06 | 0.69748173 | 0.69749551 |
| 19 | local_defect_sum | 5 | 352.824 | 25.731336 | 334.161 | 373.902 |
| 19 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | excess_trap_vs_sparse | 5 | 6769.2 | 1919.0636 | 5404.775 | 8206.6 |
| 20 | goals | 5 | 0.6 | 0.89442719 | 0 | 1.205 |
| 20 | truncations | 5 | 39.4 | 0.89442719 | 38.795 | 40 |
| 20 | shaped_return | 5 | 126.222 | 1.485946 | 125.279 | 127.431 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 20 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 3040.4 | 9.4498677 | 3033.4 | 3048.2 |
| 20 | residual_max | 5 | 2.9242805e-16 | 5.3003569e-17 | 2.5678325e-16 | 3.4004989e-16 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | excess_trap_vs_sparse | 5 | 2365 | 9 | 2359 | 2373.4 |
| 21 | goals | 5 | 304.6 | 1.8165902 | 303.2 | 306 |
| 21 | truncations | 5 | 2 | 0 | 2 | 2 |
| 21 | shaped_return | 5 | 308.97455 | 1.8424299 | 307.56505 | 310.39856 |
| 21 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 21 | threshold_restricted | 5 | 4840 | 89.442719 | 4760 | 4900 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | trap_visits | 5 | 705.8 | 6.0991803 | 701.4 | 711 |
| 21 | residual_max | 5 | 7.7572357e-17 | 2.2497047e-17 | 6.2669268e-17 | 9.6420016e-17 |
| 21 | local_defect_sum | 5 | -2.504047e-16 | 4.9506419e-17 | -2.89363e-16 | -2.114464e-16 |
| 21 | beta_final | 5 | 9.094947e-13 | 0 | 9.094947e-13 | 9.094947e-13 |
| 21 | early_decays | 5 | 709.2 | 19.740821 | 691 | 721.6 |
| 21 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 21 | excess_trap_vs_sparse | 5 | 30.4 | 8.0808415 | 24.8 | 37.6 |
| 22 | goals | 5 | 319.6 | 1.8165902 | 318.2 | 321 |
| 22 | truncations | 5 | 3 | 0 | 3 | 3 |
| 22 | shaped_return | 5 | 351.09487 | 1.9606778 | 349.59312 | 352.63181 |
| 22 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 22 | threshold_restricted | 5 | 4400 | 100 | 4320 | 4480 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | trap_visits | 5 | 737.2 | 5.8906706 | 732.2 | 741.2 |
| 22 | residual_max | 5 | 2.2925576e-07 | 6.0309583e-08 | 1.7531323e-07 | 2.6971265e-07 |
| 22 | local_defect_sum | 5 | -0.1615 | 0.018009329 | -0.1721875 | -0.14725 |
| 22 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 22 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 22 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 22 | excess_trap_vs_sparse | 5 | 61.8 | 7.7910205 | 56.4 | 68.6 |
| 23 | goals | 5 | 319.8 | 1.0954451 | 319 | 320.6 |
| 23 | truncations | 5 | 3 | 0 | 3 | 3 |
| 23 | shaped_return | 5 | 351.39869 | 1.1280712 | 350.57187 | 352.2255 |
| 23 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 23 | threshold_restricted | 5 | 4400 | 158.11388 | 4280 | 4520 |
| 23 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | trap_visits | 5 | 733.8 | 8.5848704 | 727.6 | 741 |
| 23 | residual_max | 5 | 1.1963928e-16 | 1.8739662e-17 | 1.0502984e-16 | 1.3424872e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 23 | early_decays | 5 | 3 | 0 | 3 | 3 |
| 23 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 23 | excess_trap_vs_sparse | 5 | 58.4 | 11.238327 | 51.2 | 67.8 |
| 24 | goals | 5 | 304 | 3.8729833 | 301 | 307 |
| 24 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 24 | shaped_return | 5 | 304 | 3.8729833 | 301 | 307 |
| 24 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 24 | threshold_restricted | 5 | 4700 | 234.52079 | 4520 | 4880 |
| 24 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | trap_visits | 5 | 675.4 | 5.4129474 | 671.4 | 679.8 |
| 24 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 24 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 24 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 25 | goals | 5 | 0 | 0 | 0 | 0 |
| 25 | truncations | 5 | 40 | 0 | 40 | 40 |
| 25 | shaped_return | 5 | 854.434 | 25.008991 | 837.238 | 877.077 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 25 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 7614.6 | 1491.7053 | 6614.17 | 8877.4 |
| 25 | residual_max | 5 | 1.3949851 | 1.4054604e-05 | 1.3949729 | 1.394995 |
| 25 | local_defect_sum | 5 | 704.168 | 48.242628 | 670.836 | 747.694 |
| 25 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 25 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 25 | excess_trap_vs_sparse | 5 | 6939.2 | 1492.8917 | 5939.795 | 8202.6 |
| 26 | goals | 5 | 0 | 0 | 0 | 0 |
| 26 | truncations | 5 | 40 | 0 | 40 | 40 |
| 26 | shaped_return | 5 | 171.744 | 3.1944139 | 169.16 | 174.035 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 26 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 5637.8 | 151.76034 | 5527.8 | 5768.535 |
| 26 | residual_max | 5 | 6.4857427e-16 | 5.462392e-17 | 6.0591502e-16 | 6.9123352e-16 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 2 | 0 | 2 | 2 |
| 26 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 26 | excess_trap_vs_sparse | 5 | 4962.4 | 152.42966 | 4852.2 | 5094.925 |
| 27 | goals | 5 | 301.2 | 1.3038405 | 300.2 | 302 |
| 27 | truncations | 5 | 3 | 0 | 3 | 3 |
| 27 | shaped_return | 5 | 308.98203 | 0.96456985 | 308.21556 | 309.62659 |
| 27 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 27 | threshold_restricted | 5 | 4780 | 192.35384 | 4620 | 4920 |
| 27 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 27 | trap_visits | 5 | 759.8 | 7.8866977 | 753.6 | 766 |
| 27 | residual_max | 5 | 3.0326043e-16 | 8.9799992e-17 | 2.337211e-16 | 3.7396193e-16 |
| 27 | local_defect_sum | 5 | -4.5557705e-16 | 3.7070911e-16 | -7.3223858e-16 | -1.791496e-16 |
| 27 | beta_final | 5 | 1.8189894e-12 | 0 | 1.8189894e-12 | 1.8189894e-12 |
| 27 | early_decays | 5 | 945.6 | 19.138965 | 930.775 | 961.4 |
| 27 | total_decays | 5 | 10000 | 0 | 10000 | 10000 |
| 27 | excess_trap_vs_sparse | 5 | 84.4 | 11.717508 | 75.4 | 93.4 |
| 28 | goals | 5 | 311.6 | 1.8165902 | 310.2 | 313 |
| 28 | truncations | 5 | 4 | 0 | 4 | 4 |
| 28 | shaped_return | 5 | 346.26094 | 1.8100818 | 344.6455 | 347.66081 |
| 28 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 28 | threshold_restricted | 5 | 4640 | 54.772256 | 4600 | 4680 |
| 28 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | trap_visits | 5 | 845.6 | 19.449936 | 829.6 | 860 |
| 28 | residual_max | 5 | 3.2365518e-07 | 7.3863852e-08 | 2.6971265e-07 | 3.7759772e-07 |
| 28 | local_defect_sum | 5 | -0.2576875 | 0.022056834 | -0.273125 | -0.2386875 |
| 28 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 28 | early_decays | 5 | 4 | 0 | 4 | 4 |
| 28 | total_decays | 5 | 4 | 0 | 4 | 4 |
| 28 | excess_trap_vs_sparse | 5 | 170.2 | 17.253985 | 156.6 | 183.8 |
| 29 | goals | 5 | 311.2 | 1.3038405 | 310.2 | 312.2 |
| 29 | truncations | 5 | 4 | 0 | 4 | 4 |
| 29 | shaped_return | 5 | 346.01956 | 1.6296168 | 344.73544 | 347.29138 |
| 29 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 29 | threshold_restricted | 5 | 4560 | 134.16408 | 4460 | 4660 |
| 29 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | trap_visits | 5 | 848.4 | 19.359752 | 832.6 | 859.8 |
| 29 | residual_max | 5 | 1.6580181e-16 | 1.0497761e-16 | 8.5310639e-17 | 2.4717567e-16 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 29 | early_decays | 5 | 4 | 0 | 4 | 4 |
| 29 | total_decays | 5 | 4 | 0 | 4 | 4 |
| 29 | excess_trap_vs_sparse | 5 | 173 | 18.479719 | 158.6 | 185.6 |
| 30 | goals | 5 | 301.2 | 2.7748874 | 299 | 303.2 |
| 30 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 30 | shaped_return | 5 | 301.2 | 2.7748874 | 299 | 303.2 |
| 30 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 30 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 30 | threshold_restricted | 5 | 4960 | 114.01754 | 4860 | 5040 |
| 30 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 30 | trap_visits | 5 | 697.6 | 3.0495901 | 695.2 | 700 |
| 30 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 30 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 30 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 30 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 30 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 31 | goals | 5 | 0 | 0 | 0 | 0 |
| 31 | truncations | 5 | 40 | 0 | 40 | 40 |
| 31 | shaped_return | 5 | 404.2045 | 28.472725 | 383.9645 | 427.5315 |
| 31 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 31 | greedy_path_success_only | 0 | — | — | — | — |
| 31 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 31 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 31 | trap_visits | 5 | 4070.2 | 4390.6155 | 905.42 | 7718.2 |
| 31 | residual_max | 5 | 0.66821078 | 0.027587054 | 0.64694208 | 0.68947948 |
| 31 | local_defect_sum | 5 | 307.849 | 54.776786 | 268.889 | 352.633 |
| 31 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 31 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 31 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 31 | excess_trap_vs_sparse | 5 | 3372.6 | 4391.0721 | 205.07 | 7022.4 |
| 32 | goals | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 32 | truncations | 5 | 39.8 | 0.4472136 | 39.4 | 40 |
| 32 | shaped_return | 5 | 123.818 | 1.4177584 | 122.8325 | 125.013 |
| 32 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 32 | greedy_path_success_only | 0 | — | — | — | — |
| 32 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 32 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 32 | trap_visits | 5 | 3080.4 | 20.69541 | 3064.6 | 3095.215 |
| 32 | residual_max | 5 | 3.1727273e-16 | 6.8524861e-17 | 2.6877598e-16 | 3.786214e-16 |
| 32 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 32 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 32 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 32 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 32 | excess_trap_vs_sparse | 5 | 2382.8 | 21.947665 | 2364.8 | 2398.8 |
| 33 | goals | 5 | 315 | 2 | 313.4 | 316.6 |
| 33 | truncations | 5 | 3 | 0 | 3 | 3 |
| 33 | shaped_return | 5 | 346.53762 | 2.1209639 | 344.8435 | 348.23175 |
| 33 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 33 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 33 | threshold_restricted | 5 | 4640 | 114.01754 | 4560 | 4740 |
| 33 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 33 | trap_visits | 5 | 764.6 | 6.5421709 | 759.2 | 769.6 |
| 33 | residual_max | 5 | 1.2329164e-16 | 4.4657311e-17 | 8.5459711e-17 | 1.5823208e-16 |
| 33 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 33 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 33 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 33 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 33 | excess_trap_vs_sparse | 5 | 67 | 7.0356236 | 62 | 72.6 |
| 34 | goals | 5 | 301.2 | 2.5884358 | 299.2 | 303.2 |
| 34 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 34 | shaped_return | 5 | 301.2 | 2.5884358 | 299.2 | 303.2 |
| 34 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 34 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 34 | threshold_restricted | 5 | 5000 | 100 | 4920 | 5080 |
| 34 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 34 | trap_visits | 5 | 692.2 | 8.0746517 | 685 | 697.6 |
| 34 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 34 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 34 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 34 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 34 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 34 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 35 | goals | 5 | 0 | 0 | 0 | 0 |
| 35 | truncations | 5 | 40 | 0 | 40 | 40 |
| 35 | shaped_return | 5 | 400.6175 | 29.784425 | 378.765 | 424.333 |
| 35 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 35 | greedy_path_success_only | 0 | — | — | — | — |
| 35 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 35 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 35 | trap_visits | 5 | 3767.2 | 4620.5149 | 427.8 | 7590.6 |
| 35 | residual_max | 5 | 0.65152489 | 0.029006322 | 0.63255301 | 0.67613691 |
| 35 | local_defect_sum | 5 | 301.085 | 57.244153 | 259.08 | 346.656 |
| 35 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 35 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 35 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 35 | excess_trap_vs_sparse | 5 | 3075 | 4619.5427 | -266.4 | 6895.4 |
| 36 | goals | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 36 | truncations | 5 | 39.8 | 0.4472136 | 39.4 | 40 |
| 36 | shaped_return | 5 | 123.51 | 0.58465535 | 122.989 | 123.914 |
| 36 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 36 | greedy_path_success_only | 0 | — | — | — | — |
| 36 | threshold_restricted | 5 | 10000 | 0 | 10000 | 10000 |
| 36 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 36 | trap_visits | 5 | 3088 | 6.5192024 | 3083 | 3093 |
| 36 | residual_max | 5 | 3.6576947e-16 | 5.6713144e-17 | 3.2048572e-16 | 4.1105323e-16 |
| 36 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 36 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 36 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 36 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 36 | excess_trap_vs_sparse | 5 | 2395.8 | 8.9274856 | 2388.6 | 2402.2 |
| 37 | goals | 5 | 316.8 | 1.6431677 | 315.6 | 318.2 |
| 37 | truncations | 5 | 3 | 0 | 3 | 3 |
| 37 | shaped_return | 5 | 348.35181 | 1.8183523 | 347.03106 | 349.92519 |
| 37 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 37 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 37 | threshold_restricted | 5 | 4560 | 151.65751 | 4420 | 4660 |
| 37 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 37 | trap_visits | 5 | 763 | 7.5828754 | 756.4 | 768.2 |
| 37 | residual_max | 5 | 6.9385016e-17 | 1.464128e-17 | 5.7702177e-17 | 8.0045895e-17 |
| 37 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 37 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 37 | early_decays | 5 | 2.8 | 0.4472136 | 2.4 | 3 |
| 37 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 37 | excess_trap_vs_sparse | 5 | 70.8 | 13.535139 | 61 | 81.6 |
| 38 | goals | 5 | 303.2 | 2.6832816 | 300.8 | 305 |
| 38 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 38 | shaped_return | 5 | 303.43558 | 2.6721201 | 301.04823 | 305.23469 |
| 38 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 38 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 38 | threshold_restricted | 5 | 4820 | 83.666003 | 4760 | 4880 |
| 38 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 38 | trap_visits | 5 | 677.2 | 14.307341 | 666.785 | 689.4 |
| 38 | residual_max | 5 | 2.7893755e-17 | 2.9399017e-17 | 5.758337e-18 | 5.009812e-17 |
| 38 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 38 | beta_final | 5 | 1.3350093e-98 | 2.5303995e-98 | 9.1439201e-100 | 3.6026963e-98 |
| 38 | early_decays | 5 | 11.6 | 5.0299105 | 7.8 | 15.605 |
| 38 | total_decays | 5 | 164.8 | 4.7116876 | 162.2 | 169 |
| 38 | excess_trap_vs_sparse | 5 | 1.8 | 12.774976 | -8.4 | 12 |
| 39 | goals | 5 | 305 | 2 | 303.2 | 306.4 |
| 39 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 39 | shaped_return | 5 | 305.31133 | 2.0102029 | 303.50622 | 306.7225 |
| 39 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 39 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 39 | threshold_restricted | 5 | 4720 | 109.54451 | 4640 | 4820 |
| 39 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 39 | trap_visits | 5 | 675.6 | 7.2663608 | 670.6 | 681.4 |
| 39 | residual_max | 5 | 2.5846246e-17 | 2.0543314e-17 | 1.0658282e-17 | 4.103421e-17 |
| 39 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 39 | beta_final | 5 | 5.6729431e-50 | 7.2405691e-50 | 6.5482735e-51 | 1.1980668e-49 |
| 39 | early_decays | 5 | 18.4 | 7.436397 | 12.8 | 24 |
| 39 | total_decays | 5 | 164.6 | 3.5777088 | 162 | 167.6 |
| 39 | excess_trap_vs_sparse | 5 | 0.2 | 9.4973681 | -4.8 | 8.6 |
| 40 | goals | 5 | 301.4 | 4.0373258 | 298.4 | 304.6 |
| 40 | truncations | 5 | 1.8 | 0.4472136 | 1.4 | 2 |
| 40 | shaped_return | 5 | 303.01627 | 4.0520595 | 300.00744 | 306.21059 |
| 40 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 40 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 40 | threshold_restricted | 5 | 4820 | 216.79483 | 4640 | 4980 |
| 40 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 40 | trap_visits | 5 | 691.4 | 5.07937 | 687.395 | 695.4 |
| 40 | residual_max | 5 | 6.6268396e-17 | 2.7181312e-17 | 4.5881387e-17 | 8.6655404e-17 |
| 40 | local_defect_sum | 5 | 6.0806608e-17 | 9.1653628e-17 | 2.3797404e-18 | 1.3923371e-16 |
| 40 | beta_final | 5 | 9.5730307e-09 | 3.6329429e-09 | 6.2919296e-09 | 1.2359291e-08 |
| 40 | early_decays | 5 | 24.8 | 3.8340579 | 21.4 | 26.8 |
| 40 | total_decays | 5 | 169.4 | 4.5055521 | 166.4 | 173.6 |
| 40 | excess_trap_vs_sparse | 5 | 16 | 3.1622777 | 13.8 | 18.6 |
| 41 | goals | 5 | 314.6 | 9.6332757 | 307.2 | 322 |
| 41 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 41 | shaped_return | 5 | 331.51837 | 20.971992 | 315.75894 | 347.27781 |
| 41 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 41 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 41 | threshold_restricted | 5 | 4480 | 178.88544 | 4340 | 4620 |
| 41 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 41 | trap_visits | 5 | 693.4 | 10.06479 | 686.4 | 701.4 |
| 41 | residual_max | 5 | 6.2996823e-17 | 3.0651575e-17 | 4.1396292e-17 | 8.779393e-17 |
| 41 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 41 | beta_final | 5 | 0.06875 | 0.05134899 | 0.03125 | 0.10625 |
| 41 | early_decays | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 41 | total_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 41 | excess_trap_vs_sparse | 5 | 18 | 6.670832 | 12.8 | 23.2 |
| 42 | goals | 5 | 348.6 | 1.5165751 | 347.6 | 349.8 |
| 42 | truncations | 5 | 4 | 0 | 4 | 4 |
| 42 | shaped_return | 5 | 424.79494 | 1.7093617 | 423.64173 | 426.23327 |
| 42 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 42 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 42 | threshold_restricted | 5 | 3520 | 83.666003 | 3460 | 3580 |
| 42 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 42 | trap_visits | 5 | 732.2 | 4.0865633 | 728.6 | 735 |
| 42 | residual_max | 5 | 2.0816682e-16 | 1.3877788e-17 | 1.9706459e-16 | 2.1926905e-16 |
| 42 | local_defect_sum | 5 | 8.5412927e-14 | 1.822123e-15 | 8.383419e-14 | 8.6683438e-14 |
| 42 | beta_final | 5 | 0.32805 | 0 | 0.32805 | 0.32805 |
| 42 | early_decays | 5 | 3.6 | 0.54772256 | 3.2 | 4 |
| 42 | total_decays | 5 | 4 | 0 | 4 | 4 |
| 42 | excess_trap_vs_sparse | 5 | 56.8 | 8.4675853 | 49.4 | 62.6 |
| 43 | goals | 5 | 318.2 | 4.4384682 | 315.6 | 322.2 |
| 43 | truncations | 5 | 4.4 | 0.89442719 | 4 | 5.2 |
| 43 | shaped_return | 5 | 366.32625 | 39.306679 | 348.0945 | 401.57625 |
| 43 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 43 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 43 | threshold_restricted | 5 | 4300 | 406.20192 | 3940 | 4540 |
| 43 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 43 | trap_visits | 5 | 765.8 | 93.175641 | 720 | 850 |
| 43 | residual_max | 5 | 1.0853509e-16 | 4.1696578e-17 | 7.6983966e-17 | 1.4330117e-16 |
| 43 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 43 | beta_final | 5 | 0.2 | 0.1677051 | 0.125 | 0.35 |
| 43 | early_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 43 | total_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 43 | excess_trap_vs_sparse | 5 | 90.4 | 94.489682 | 44.4 | 176 |
| 44 | goals | 5 | 335.4 | 5.3197744 | 330.6 | 338.4 |
| 44 | truncations | 5 | 4.4 | 0.89442719 | 4 | 5.2 |
| 44 | shaped_return | 5 | 405.422 | 17.465632 | 397.02425 | 421.13713 |
| 44 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 44 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 44 | threshold_restricted | 5 | 3840 | 230.21729 | 3660 | 4020 |
| 44 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 44 | trap_visits | 5 | 766.6 | 92.888643 | 719.8 | 851.6 |
| 44 | residual_max | 5 | 1.0868025e-16 | 4.1952595e-17 | 7.6983966e-17 | 1.4373663e-16 |
| 44 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 44 | beta_final | 5 | 0.3 | 0.1118034 | 0.25 | 0.4 |
| 44 | early_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 44 | total_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 44 | excess_trap_vs_sparse | 5 | 91.2 | 93.993085 | 45.8 | 176 |
| 45 | goals | 5 | 333.4 | 4.6151923 | 329.4 | 336.6 |
| 45 | truncations | 5 | 6 | 1 | 5.2 | 6.8 |
| 45 | shaped_return | 5 | 436.59435 | 2.2674437 | 434.7545 | 438.17712 |
| 45 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 45 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 45 | threshold_restricted | 5 | 3560 | 54.772256 | 3520 | 3600 |
| 45 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 45 | trap_visits | 5 | 874.2 | 34.361315 | 853 | 905.4 |
| 45 | residual_max | 5 | 1.1846708e-16 | 3.5164321e-17 | 8.7648778e-17 | 1.4460989e-16 |
| 45 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 45 | beta_final | 5 | 0.46 | 0.02236068 | 0.45 | 0.48 |
| 45 | early_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 45 | total_decays | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 45 | excess_trap_vs_sparse | 5 | 198.8 | 34.744784 | 178.2 | 230.4 |
| 46 | goals | 5 | 303 | 2.4494897 | 301.2 | 305 |
| 46 | truncations | 5 | 1.4 | 0.54772256 | 1 | 1.8 |
| 46 | shaped_return | 5 | 303.46196 | 2.4394811 | 301.66198 | 305.42969 |
| 46 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 46 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 46 | threshold_restricted | 5 | 4820 | 130.38405 | 4720 | 4920 |
| 46 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 46 | trap_visits | 5 | 690.4 | 6.7305275 | 684.6 | 695.2 |
| 46 | residual_max | 5 | 1.0019624e-16 | 6.7526416e-17 | 4.867582e-17 | 1.5442318e-16 |
| 46 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 46 | beta_final | 5 | 1.5558944e-99 | 3.2255237e-99 | 1.4343152e-102 | 4.480512e-99 |
| 46 | early_decays | 5 | 17 | 8.7749644 | 10 | 24 |
| 46 | total_decays | 5 | 168.4 | 4.5607017 | 164.8 | 172 |
| 46 | excess_trap_vs_sparse | 5 | 15 | 4.8989795 | 11 | 18.2 |
| 47 | goals | 5 | 304.2 | 1.6431677 | 302.8 | 305.4 |
| 47 | truncations | 5 | 1.2 | 0.4472136 | 1 | 1.6 |
| 47 | shaped_return | 5 | 304.78999 | 1.6755139 | 303.36314 | 306.01646 |
| 47 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 47 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 47 | threshold_restricted | 5 | 4740 | 151.65751 | 4620 | 4840 |
| 47 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 47 | trap_visits | 5 | 687.8 | 3.2710854 | 685.2 | 690.2 |
| 47 | residual_max | 5 | 1.464152e-16 | 4.0448694e-17 | 1.1253102e-16 | 1.748818e-16 |
| 47 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 47 | beta_final | 5 | 7.7109262e-50 | 6.322727e-50 | 2.6059456e-50 | 1.2829271e-49 |
| 47 | early_decays | 5 | 14.8 | 3.8340579 | 11.4 | 16.8 |
| 47 | total_decays | 5 | 164.4 | 3.2093613 | 162.6 | 167.205 |
| 47 | excess_trap_vs_sparse | 5 | 12.4 | 6.3482281 | 7.8 | 17.8 |
| 48 | goals | 5 | 302.6 | 1.5165751 | 301.6 | 303.8 |
| 48 | truncations | 5 | 2 | 0 | 2 | 2 |
| 48 | shaped_return | 5 | 305.45143 | 1.5355281 | 304.4072 | 306.66935 |
| 48 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 48 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 48 | threshold_restricted | 5 | 4740 | 151.65751 | 4620 | 4860 |
| 48 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 48 | trap_visits | 5 | 700.2 | 7.6941536 | 694 | 705.4 |
| 48 | residual_max | 5 | 1.6089897e-16 | 9.8901435e-17 | 8.4557388e-17 | 2.3857439e-16 |
| 48 | local_defect_sum | 5 | 6.8452537e-16 | 1.8534754e-16 | 5.2286711e-16 | 8.0477391e-16 |
| 48 | beta_final | 5 | 2.2790419e-08 | 7.0818612e-09 | 1.7547318e-08 | 2.8366377e-08 |
| 48 | early_decays | 5 | 25.8 | 1.3038405 | 24.8 | 26.8 |
| 48 | total_decays | 5 | 167.4 | 3.0495901 | 165.2 | 169.6 |
| 48 | excess_trap_vs_sparse | 5 | 24.8 | 8.2885463 | 18.6 | 31.8 |
| 49 | goals | 5 | 310.8 | 1.9235384 | 309.6 | 312.4 |
| 49 | truncations | 5 | 2 | 0 | 2 | 2 |
| 49 | shaped_return | 5 | 327.37209 | 1.9418711 | 326.14717 | 328.99716 |
| 49 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 49 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 49 | threshold_restricted | 5 | 4620 | 164.31677 | 4480 | 4740 |
| 49 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 49 | trap_visits | 5 | 725.6 | 7.9246451 | 719.4 | 731.6 |
| 49 | residual_max | 5 | 8.9693661e-17 | 5.5574953e-17 | 4.4992471e-17 | 1.3205769e-16 |
| 49 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 49 | beta_final | 5 | 0.0625 | 0 | 0.0625 | 0.0625 |
| 49 | early_decays | 5 | 2 | 0 | 2 | 2 |
| 49 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 49 | excess_trap_vs_sparse | 5 | 50.2 | 7.0498227 | 45 | 56.2 |
| 50 | goals | 5 | 321.4 | 2.0736441 | 319.8 | 323 |
| 50 | truncations | 5 | 7.4 | 0.54772256 | 7 | 7.8 |
| 50 | shaped_return | 5 | 427.56189 | 4.9733186 | 423.61328 | 431.24959 |
| 50 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 50 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 50 | threshold_restricted | 5 | 3820 | 44.72136 | 3800 | 3860 |
| 50 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 50 | trap_visits | 5 | 952.4 | 22.973898 | 934.8 | 970 |
| 50 | residual_max | 5 | 3.5422394e-16 | 3.7758778e-17 | 3.2505622e-16 | 3.8339167e-16 |
| 50 | local_defect_sum | 5 | -6.5244338e-14 | 4.0394073e-14 | -9.4805414e-14 | -3.5587505e-14 |
| 50 | beta_final | 5 | 0.45916502 | 0.0261974 | 0.44003315 | 0.4782969 |
| 50 | early_decays | 5 | 6.4 | 1.6733201 | 5.2 | 7.6 |
| 50 | total_decays | 5 | 7.4 | 0.54772256 | 7 | 7.8 |
| 50 | excess_trap_vs_sparse | 5 | 277 | 20.964255 | 261 | 293 |
| 51 | goals | 5 | 328.2 | 1.0954451 | 327.4 | 329.2 |
| 51 | truncations | 5 | 5 | 0 | 5 | 5 |
| 51 | shaped_return | 5 | 390.664 | 1.2118985 | 389.78275 | 391.74425 |
| 51 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 51 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 51 | threshold_restricted | 5 | 4140 | 114.01754 | 4060 | 4220 |
| 51 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 51 | trap_visits | 5 | 849.6 | 7.0922493 | 844 | 855.2 |
| 51 | residual_max | 5 | 1.2328575e-16 | 3.9810365e-17 | 9.1369187e-17 | 1.5073923e-16 |
| 51 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 51 | beta_final | 5 | 0.25 | 0 | 0.25 | 0.25 |
| 51 | early_decays | 5 | 1 | 0 | 1 | 1 |
| 51 | total_decays | 5 | 1 | 0 | 1 | 1 |
| 51 | excess_trap_vs_sparse | 5 | 174.2 | 10.305338 | 166.4 | 182.6 |
| 52 | goals | 5 | 316.2 | 1.7888544 | 314.8 | 317.6 |
| 52 | truncations | 5 | 7.6 | 0.54772256 | 7.2 | 8 |
| 52 | shaped_return | 5 | 400.77213 | 26.771465 | 380.78875 | 420.7555 |
| 52 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 52 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 52 | threshold_restricted | 5 | 4300 | 282.84271 | 4080 | 4520 |
| 52 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 52 | trap_visits | 5 | 933.4 | 94.79346 | 863 | 1004.8 |
| 52 | residual_max | 5 | 1.3511179e-16 | 2.6344805e-17 | 1.1567573e-16 | 1.545407e-16 |
| 52 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 52 | beta_final | 5 | 0.35 | 0.13693064 | 0.25 | 0.45 |
| 52 | early_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 52 | total_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 52 | excess_trap_vs_sparse | 5 | 258 | 94.754947 | 187.2 | 328.8 |
| 53 | goals | 5 | 215.2 | 13.971399 | 204.4 | 225.805 |
| 53 | truncations | 5 | 17.4 | 1.1401754 | 16.6 | 18.4 |
| 53 | shaped_return | 5 | 352.11029 | 14.67583 | 341.06003 | 363.16055 |
| 53 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 53 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 53 | threshold_restricted | 5 | 5980 | 356.37059 | 5700 | 6260 |
| 53 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 53 | trap_visits | 5 | 1555.6 | 88.483332 | 1492.4 | 1625.8 |
| 53 | residual_max | 5 | 4.6889097e-16 | 5.6157534e-17 | 4.2553987e-16 | 5.1224207e-16 |
| 53 | local_defect_sum | 5 | 8.4970919e-14 | 7.5168108e-14 | 1.7581769e-14 | 1.1934835e-13 |
| 53 | beta_final | 5 | 0.67068 | 0.032601871 | 0.6561 | 0.69984 |
| 53 | early_decays | 5 | 3 | 1.4142136 | 1.8 | 4 |
| 53 | total_decays | 5 | 3.8 | 0.4472136 | 3.4 | 4 |
| 53 | excess_trap_vs_sparse | 5 | 880.2 | 93.30702 | 812.2 | 952.8 |
| 54 | goals | 5 | 304.2 | 2.2803509 | 302.4 | 306 |
| 54 | truncations | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 54 | shaped_return | 5 | 307.53073 | 2.2817068 | 305.72998 | 309.33181 |
| 54 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 54 | greedy_path_success_only | 5 | 20 | 0 | 20 | 20 |
| 54 | threshold_restricted | 5 | 4660 | 167.33201 | 4520 | 4780 |
| 54 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 54 | trap_visits | 5 | 676.6 | 9.4498677 | 668.8 | 683.6 |
| 54 | residual_max | 5 | 0.0062950847 | 6.1904728e-05 | 0.0062492203 | 0.0063400705 |
| 54 | local_defect_sum | 5 | 1.05517 | 0.0042562601 | 1.0521 | 1.05884 |
| 54 | beta_final | 5 | 0.01 | 0 | 0.01 | 0.01 |
| 54 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 54 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 54 | excess_trap_vs_sparse | 5 | 1.2 | 5.8051701 | -3.4 | 5.2 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 0 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 1 − 18 | goals | -9.4 | 3.2093613 | -11.8, -7 | 0 / 0 / 5 |
| 1 − 18 | trap_visits | 243.2 | 11.945711 | 234, 252.4 | 5 / 0 / 0 |
| 2 − 18 | goals | 40.2 | 3.9623226 | 37.2, 43.2 | 5 / 0 / 0 |
| 2 − 18 | trap_visits | 11 | 6.670832 | 5.8, 15.8 | 5 / 0 / 0 |
| 3 − 18 | goals | 2.6 | 5.8566202 | -1.8, 7.2 | 3 / 0 / 2 |
| 3 − 18 | trap_visits | -9.4 | 14.028542 | -19.8, 1 | 2 / 0 / 3 |
| 4 − 18 | goals | 20.4 | 4.4497191 | 17.2, 24.2 | 5 / 0 / 0 |
| 4 − 18 | trap_visits | 3 | 9 | -3.605, 9.6 | 3 / 1 / 1 |
| 5 − 18 | goals | 15.8 | 6.6858059 | 10, 20.2 | 5 / 0 / 0 |
| 5 − 18 | trap_visits | 2.8 | 3.8340579 | -0.2, 5.6 | 3 / 1 / 1 |
| 6 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 6 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 18 | goals | -296.8 | 3.4928498 | -299.4, -294.2 | 0 / 0 / 5 |
| 7 − 18 | trap_visits | 7738.4 | 37.091778 | 7706.2, 7762.4 | 5 / 0 / 0 |
| 8 − 18 | goals | 17.8 | 4.5497253 | 14.6, 21.2 | 5 / 0 / 0 |
| 8 − 18 | trap_visits | 268 | 7.0356236 | 262.8, 273.8 | 5 / 0 / 0 |
| 9 − 18 | goals | 1.8 | 4.1472883 | -1.4, 5 | 3 / 0 / 2 |
| 9 − 18 | trap_visits | 2.6 | 10.334409 | -4, 11.4 | 2 / 1 / 2 |
| 10 − 18 | goals | 20.6 | 5.7271284 | 16.4, 25.4 | 5 / 0 / 0 |
| 10 − 18 | trap_visits | 12.8 | 10.68644 | 4.795, 22 | 4 / 0 / 1 |
| 11 − 18 | goals | 21.2 | 4.8166378 | 17.6, 24.8 | 5 / 0 / 0 |
| 11 − 18 | trap_visits | 16.2 | 9.5760117 | 8, 23 | 5 / 0 / 0 |
| 12 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 12 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 13 − 18 | goals | -304 | 3.8729833 | -307, -301 | 0 / 0 / 5 |
| 13 − 18 | trap_visits | 7838.2 | 1000.6252 | 7095.6, 8679.6 | 5 / 0 / 0 |
| 14 − 18 | goals | -121.6 | 30.948344 | -144.4, -99 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | 1102.8 | 114.91823 | 1018.2, 1189.6 | 5 / 0 / 0 |
| 15 − 18 | goals | 3 | 2.6457513 | 1.2, 5.2 | 4 / 1 / 0 |
| 15 − 18 | trap_visits | 8.4 | 6.8044103 | 3.2, 13.6 | 4 / 1 / 0 |
| 16 − 18 | goals | 29.4 | 5.7271284 | 25.2, 34.2 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | 34.8 | 7.1902712 | 29.4, 40.6 | 5 / 0 / 0 |
| 17 − 18 | goals | 21.4 | 8.4439327 | 15, 27.8 | 5 / 0 / 0 |
| 17 − 18 | trap_visits | 41.8 | 3.4205263 | 39.2, 44.2 | 5 / 0 / 0 |
| 18 − 23 | goals | -15.8 | 4.1472883 | -19.2, -12.8 | 0 / 0 / 5 |
| 18 − 23 | trap_visits | -58.4 | 11.238327 | -67.8, -51.2 | 0 / 0 / 5 |
| 19 − 18 | goals | -304 | 3.8729833 | -307, -301 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | 6769.2 | 1919.0636 | 5404.775, 8206.6 | 5 / 0 / 0 |
| 19 − 23 | goals | -319.8 | 1.0954451 | -320.6, -319 | 0 / 0 / 5 |
| 19 − 23 | trap_visits | 6710.8 | 1918.6064 | 5348.2, 8149.8 | 5 / 0 / 0 |
| 20 − 18 | goals | -303.4 | 3.6469165 | -306.2, -300.6 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 2365 | 9 | 2359, 2373.4 | 5 / 0 / 0 |
| 20 − 23 | goals | -319.2 | 1.0954451 | -320.2, -318.4 | 0 / 0 / 5 |
| 20 − 23 | trap_visits | 2306.6 | 15.20855 | 2294.8, 2318.605 | 5 / 0 / 0 |
| 21 − 18 | goals | 0.6 | 5.0299105 | -3.4, 4.6 | 3 / 0 / 2 |
| 21 − 18 | trap_visits | 30.4 | 8.0808415 | 24.8, 37.6 | 5 / 0 / 0 |
| 21 − 23 | goals | -15.2 | 2.5884358 | -17.2, -13.2 | 0 / 0 / 5 |
| 21 − 23 | trap_visits | -28 | 9.8742088 | -36.6, -21 | 0 / 0 / 5 |
| 22 − 18 | goals | 15.6 | 5.4589376 | 11.6, 19.8 | 5 / 0 / 0 |
| 22 − 18 | trap_visits | 61.8 | 7.7910205 | 56.4, 68.6 | 5 / 0 / 0 |
| 22 − 23 | goals | -0.2 | 2.1679483 | -2.2, 1 | 3 / 1 / 1 |
| 22 − 23 | trap_visits | 3.4 | 4.7222876 | -0.2, 7.4 | 4 / 0 / 1 |
| 23 − 18 | goals | 15.8 | 4.1472883 | 12.8, 19.2 | 5 / 0 / 0 |
| 23 − 18 | trap_visits | 58.4 | 11.238327 | 51.2, 67.8 | 5 / 0 / 0 |
| 24 − 18 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 24 − 18 | trap_visits | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 25 − 18 | goals | -304 | 3.8729833 | -307, -301 | 0 / 0 / 5 |
| 25 − 18 | trap_visits | 6939.2 | 1492.8917 | 5939.795, 8202.6 | 5 / 0 / 0 |
| 26 − 18 | goals | -304 | 3.8729833 | -307, -301 | 0 / 0 / 5 |
| 26 − 18 | trap_visits | 4962.4 | 152.42966 | 4852.2, 5094.925 | 5 / 0 / 0 |
| 27 − 18 | goals | -2.8 | 4.6043458 | -6.205, 0.6 | 1 / 1 / 3 |
| 27 − 18 | trap_visits | 84.4 | 11.717508 | 75.4, 93.4 | 5 / 0 / 0 |
| 28 − 18 | goals | 7.6 | 3.5777088 | 4.995, 10.6 | 5 / 0 / 0 |
| 28 − 18 | trap_visits | 170.2 | 17.253985 | 156.6, 183.8 | 5 / 0 / 0 |
| 29 − 18 | goals | 7.2 | 3.9623226 | 4.2, 10.2 | 5 / 0 / 0 |
| 29 − 18 | trap_visits | 173 | 18.479719 | 158.6, 185.6 | 5 / 0 / 0 |
| 30 − 18 | goals | -2.8 | 4.8166378 | -6.6, 1 | 2 / 0 / 3 |
| 30 − 18 | trap_visits | 22.2 | 5.3103672 | 17.8, 26.8 | 5 / 0 / 0 |
| 31 − 19 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 31 − 19 | trap_visits | -3374.4 | 3085.3953 | -5783.245, -963.8 | 1 / 0 / 4 |
| 31 − 30 | goals | -301.2 | 2.7748874 | -303.2, -299 | 0 / 0 / 5 |
| 31 − 30 | trap_visits | 3372.6 | 4391.0721 | 205.07, 7022.4 | 5 / 0 / 0 |
| 32 − 20 | goals | -0.4 | 1.1401754 | -1.2, 0.4 | 1 / 2 / 2 |
| 32 − 20 | trap_visits | 40 | 23.484037 | 22.4, 57.6 | 5 / 0 / 0 |
| 32 − 30 | goals | -301 | 2.7386128 | -303, -299 | 0 / 0 / 5 |
| 32 − 30 | trap_visits | 2382.8 | 21.947665 | 2364.8, 2398.8 | 5 / 0 / 0 |
| 33 − 23 | goals | -4.8 | 2.6832816 | -6.8, -2.8 | 0 / 0 / 5 |
| 33 − 23 | trap_visits | 30.8 | 11.519549 | 21.8, 39.2 | 5 / 0 / 0 |
| 33 − 30 | goals | 13.8 | 3.7013511 | 10.4, 16.4 | 5 / 0 / 0 |
| 33 − 30 | trap_visits | 67 | 7.0356236 | 62, 72.6 | 5 / 0 / 0 |
| 34 − 18 | goals | -2.8 | 5.2630789 | -7, 1.4 | 1 / 0 / 4 |
| 34 − 18 | trap_visits | 16.8 | 11.945711 | 6, 23.6 | 4 / 0 / 1 |
| 35 − 19 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 35 − 19 | trap_visits | -3677.4 | 3227.5647 | -6112.155, -1174.2 | 0 / 0 / 5 |
| 35 − 34 | goals | -301.2 | 2.5884358 | -303.2, -299.2 | 0 / 0 / 5 |
| 35 − 34 | trap_visits | 3075 | 4619.5427 | -266.4, 6895.4 | 2 / 0 / 3 |
| 36 − 20 | goals | -0.4 | 0.54772256 | -0.8, 0 | 0 / 3 / 2 |
| 36 − 20 | trap_visits | 47.6 | 11.436783 | 38.8, 56.4 | 5 / 0 / 0 |
| 36 − 34 | goals | -301 | 2.5495098 | -303, -299 | 0 / 0 / 5 |
| 36 − 34 | trap_visits | 2395.8 | 8.9274856 | 2388.6, 2402.2 | 5 / 0 / 0 |
| 37 − 23 | goals | -3 | 1.8708287 | -4.4, -1.4 | 0 / 1 / 4 |
| 37 − 23 | trap_visits | 29.2 | 9.7313925 | 21.8, 36.6 | 5 / 0 / 0 |
| 37 − 34 | goals | 15.6 | 3.2093613 | 13.2, 18.2 | 5 / 0 / 0 |
| 37 − 34 | trap_visits | 70.8 | 13.535139 | 61, 81.6 | 5 / 0 / 0 |
| 38 − 11 | goals | -22 | 3.8078866 | -25.2, -19.4 | 0 / 0 / 5 |
| 38 − 11 | trap_visits | -14.4 | 16.303374 | -27.4, -1.4 | 1 / 1 / 3 |
| 38 − 18 | goals | -0.8 | 2.9495762 | -2.8, 1.8 | 1 / 1 / 3 |
| 38 − 18 | trap_visits | 1.8 | 12.774976 | -8.4, 12 | 3 / 0 / 2 |
| 39 − 11 | goals | -20.2 | 1.0954451 | -21, -19.4 | 0 / 0 / 5 |
| 39 − 11 | trap_visits | -16 | 7.8421936 | -22, -9.8 | 0 / 0 / 5 |
| 39 − 18 | goals | 1 | 4.6904158 | -2.6, 4.6 | 2 / 0 / 3 |
| 39 − 18 | trap_visits | 0.2 | 9.4973681 | -4.8, 8.6 | 1 / 0 / 4 |
| 40 − 11 | goals | -23.8 | 5.3103672 | -28, -19.8 | 0 / 0 / 5 |
| 40 − 11 | trap_visits | -0.2 | 12.316655 | -8.8, 10.4 | 2 / 0 / 3 |
| 40 − 18 | goals | -2.6 | 5.8137767 | -6.8, 1.8 | 1 / 0 / 4 |
| 40 − 18 | trap_visits | 16 | 3.1622777 | 13.8, 18.6 | 5 / 0 / 0 |
| 41 − 11 | goals | -10.6 | 8.6775573 | -17.4, -4 | 0 / 0 / 5 |
| 41 − 11 | trap_visits | 1.8 | 9.9849887 | -5.8, 9.6 | 2 / 0 / 3 |
| 41 − 18 | goals | 10.6 | 9.7621719 | 3.2, 18.205 | 4 / 0 / 1 |
| 41 − 18 | trap_visits | 18 | 6.670832 | 12.8, 23.2 | 5 / 0 / 0 |
| 42 − 11 | goals | 23.4 | 1.5165751 | 22.2, 24.4 | 5 / 0 / 0 |
| 42 − 11 | trap_visits | 40.6 | 9.6591925 | 34, 48.4 | 5 / 0 / 0 |
| 42 − 18 | goals | 44.6 | 4.929503 | 41, 48.6 | 5 / 0 / 0 |
| 42 − 18 | trap_visits | 56.8 | 8.4675853 | 49.4, 62.6 | 5 / 0 / 0 |
| 43 − 11 | goals | -7 | 6.041523 | -11.2, -1.6 | 1 / 0 / 4 |
| 43 − 11 | trap_visits | 74.2 | 93.309699 | 26.4, 158.8 | 5 / 0 / 0 |
| 43 − 18 | goals | 14.2 | 5.0695167 | 10, 18 | 5 / 0 / 0 |
| 43 − 18 | trap_visits | 90.4 | 94.489682 | 44.4, 176 | 5 / 0 / 0 |
| 44 − 11 | goals | 10.2 | 4.2071368 | 6.4, 12.8 | 5 / 0 / 0 |
| 44 − 11 | trap_visits | 75 | 92.460803 | 29.8, 158 | 5 / 0 / 0 |
| 44 − 18 | goals | 31.4 | 7.6354437 | 24.8, 36.6 | 5 / 0 / 0 |
| 44 − 18 | trap_visits | 91.2 | 93.993085 | 45.8, 176 | 5 / 0 / 0 |
| 45 − 11 | goals | 8.2 | 4.6583259 | 4.6, 11.8 | 5 / 0 / 0 |
| 45 − 11 | trap_visits | 182.6 | 35.969431 | 158.4, 211.4 | 5 / 0 / 0 |
| 45 − 18 | goals | 29.4 | 6.6558245 | 23.4, 34 | 5 / 0 / 0 |
| 45 − 18 | trap_visits | 198.8 | 34.744784 | 178.2, 230.4 | 5 / 0 / 0 |
| 46 − 18 | goals | -1 | 3.1622777 | -3.4, 1.4 | 2 / 0 / 3 |
| 46 − 18 | trap_visits | 15 | 4.8989795 | 11, 18.2 | 5 / 0 / 0 |
| 46 − 23 | goals | -16.8 | 2.4899799 | -18.6, -14.8 | 0 / 0 / 5 |
| 46 − 23 | trap_visits | -43.4 | 9.396808 | -50.81, -37 | 0 / 0 / 5 |
| 47 − 18 | goals | 0.2 | 4.6583259 | -3.2, 4 | 2 / 1 / 2 |
| 47 − 18 | trap_visits | 12.4 | 6.3482281 | 7.8, 17.8 | 5 / 0 / 0 |
| 47 − 23 | goals | -15.6 | 1.1401754 | -16.4, -14.6 | 0 / 0 / 5 |
| 47 − 23 | trap_visits | -46 | 6.9641941 | -51.2, -40.6 | 0 / 0 / 5 |
| 48 − 18 | goals | -1.4 | 3.7815341 | -4.2, 1.6 | 2 / 0 / 3 |
| 48 − 18 | trap_visits | 24.8 | 8.2885463 | 18.6, 31.8 | 5 / 0 / 0 |
| 48 − 23 | goals | -17.2 | 1.3038405 | -18.2, -16.2 | 0 / 0 / 5 |
| 48 − 23 | trap_visits | -33.6 | 8.3845095 | -40, -27.2 | 0 / 0 / 5 |
| 49 − 18 | goals | 6.8 | 3.1144823 | 4.4, 9.2 | 5 / 0 / 0 |
| 49 − 18 | trap_visits | 50.2 | 7.0498227 | 45, 56.2 | 5 / 0 / 0 |
| 49 − 23 | goals | -9 | 1.8708287 | -10.6, -7.8 | 0 / 0 / 5 |
| 49 − 23 | trap_visits | -8.2 | 6.4575537 | -13, -3.4 | 0 / 0 / 5 |
| 50 − 18 | goals | 17.4 | 3.9115214 | 14.6, 20.8 | 5 / 0 / 0 |
| 50 − 18 | trap_visits | 277 | 20.964255 | 261, 293 | 5 / 0 / 0 |
| 50 − 23 | goals | 1.6 | 2.5099801 | -0.4, 3.6 | 4 / 0 / 1 |
| 50 − 23 | trap_visits | 218.6 | 19.320973 | 203.195, 232.4 | 5 / 0 / 0 |
| 51 − 18 | goals | 24.2 | 3.5637059 | 21.6, 27.2 | 5 / 0 / 0 |
| 51 − 18 | trap_visits | 174.2 | 10.305338 | 166.4, 182.6 | 5 / 0 / 0 |
| 51 − 23 | goals | 8.4 | 0.89442719 | 7.6, 9 | 5 / 0 / 0 |
| 51 − 23 | trap_visits | 115.8 | 7.7265775 | 111, 122.6 | 5 / 0 / 0 |
| 52 − 18 | goals | 12.2 | 3.1144823 | 9.595, 14.6 | 5 / 0 / 0 |
| 52 − 18 | trap_visits | 258 | 94.754947 | 187.2, 328.8 | 5 / 0 / 0 |
| 52 − 23 | goals | -3.6 | 2.1908902 | -5.6, -2 | 0 / 0 / 5 |
| 52 − 23 | trap_visits | 199.6 | 99.387122 | 124.2, 275 | 5 / 0 / 0 |
| 53 − 18 | goals | -88.8 | 17.455658 | -101.8, -75.595 | 0 / 0 / 5 |
| 53 − 18 | trap_visits | 880.2 | 93.30702 | 812.2, 952.8 | 5 / 0 / 0 |
| 53 − 23 | goals | -104.6 | 14.028542 | -115, -93.8 | 0 / 0 / 5 |
| 53 − 23 | trap_visits | 821.8 | 82.974092 | 760.2, 884.4 | 5 / 0 / 0 |
| 54 − 18 | goals | 0.2 | 2.5884358 | -1.8, 2.2 | 3 / 0 / 2 |
| 54 − 18 | trap_visits | 1.2 | 5.8051701 | -3.4, 5.2 | 3 / 1 / 1 |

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
| 0 | goals | 5 | 79.8 | 13.535139 | 70.2 | 92 |
| 0 | post_goals | 5 | 73 | 13.322913 | 63 | 84.8 |
| 0 | truncations | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 0 | shaped_return | 5 | 79.8 | 13.535139 | 70.2 | 92 |
| 0 | greedy_success | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 0 | greedy_path_success_only | 4 | 16 | 0 | 16 | 16 |
| 0 | threshold_restricted | 5 | 4820 | 248.99799 | 4600 | 4980 |
| 0 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 0 | first_gate_restricted | 5 | 472.8 | 93.108539 | 406.4 | 546.17 |
| 0 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | stable_gate_restricted | 5 | 3820 | 248.99799 | 3600 | 3980 |
| 0 | stable_gate_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 0 | trap_visits | 5 | 736 | 29.521179 | 709.8 | 754.6 |
| 0 | post_trap | 5 | 587.6 | 27.8801 | 564.6 | 607 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_at_change | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_post_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 0.6 | 1.3416408 | 0 | 1.8 |
| 1 | post_goals | 5 | 0 | 0 | 0 | 0 |
| 1 | truncations | 5 | 11.8 | 0.4472136 | 11.4 | 12 |
| 1 | shaped_return | 5 | 234.10769 | 17.494885 | 222.68876 | 248.64615 |
| 1 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | greedy_path_success_only | 0 | — | — | — | — |
| 1 | threshold_restricted | 5 | 5000 | 0 | 5000 | 5000 |
| 1 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 1 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 1 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | trap_visits | 5 | 3580.4 | 934.45187 | 2904.6 | 4308 |
| 1 | post_trap | 5 | 3269.8 | 590.09126 | 2828.6 | 3719.4 |
| 1 | residual_max | 5 | 0.34355233 | 0.10076872 | 0.26298115 | 0.42330511 |
| 1 | local_defect_sum | 5 | 129.79538 | 25.603504 | 112.62107 | 150.55769 |
| 1 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 1 | excess_trap_vs_sparse | 5 | 2844.4 | 946.33784 | 2160 | 3568.2 |
| 1 | excess_post_trap_vs_sparse | 5 | 2682.2 | 609.04162 | 2226 | 3152.4 |
| 2 | goals | 5 | 55.4 | 31.197756 | 29.6 | 78.6 |
| 2 | post_goals | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 2 | truncations | 5 | 9.8 | 0.4472136 | 9.4 | 10 |
| 2 | shaped_return | 5 | 214.62692 | 54.104658 | 169.49846 | 254.99923 |
| 2 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 2 | greedy_path_success_only | 0 | — | — | — | — |
| 2 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 2 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 2 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 2 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 2 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 2 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 2 | trap_visits | 5 | 2474.6 | 426.96112 | 2147.2 | 2810.8 |
| 2 | post_trap | 5 | 2314.2 | 454.77324 | 1966 | 2674.6 |
| 2 | residual_max | 5 | 1.2811278e-15 | 3.7325699e-16 | 1.0677782e-15 | 1.6296444e-15 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 2 | excess_trap_vs_sparse | 5 | 1738.6 | 411.78368 | 1424 | 2061 |
| 2 | excess_post_trap_vs_sparse | 5 | 1726.6 | 439.2423 | 1386.4 | 2081.4 |
| 3 | goals | 5 | 105 | 6.0827625 | 100 | 109.8 |
| 3 | post_goals | 5 | 28.6 | 2.5099801 | 26.4 | 30.4 |
| 3 | truncations | 5 | 2 | 0 | 2 | 2 |
| 3 | shaped_return | 5 | 130.03401 | 8.7789563 | 122.9566 | 136.9947 |
| 3 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 3 | greedy_path_success_only | 0 | — | — | — | — |
| 3 | threshold_restricted | 5 | 360 | 89.442719 | 300 | 440 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | first_gate_restricted | 5 | 1096.8 | 47.871704 | 1056.8 | 1128.6 |
| 3 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 3 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 3 | trap_visits | 5 | 1076 | 114.57748 | 998.4 | 1179 |
| 3 | post_trap | 5 | 868.2 | 67.001493 | 817.8 | 922.8 |
| 3 | residual_max | 5 | 3.5527137e-16 | 1.4475537e-16 | 2.4424907e-16 | 4.6629367e-16 |
| 3 | local_defect_sum | 5 | 2.1868236e-17 | 5.8696397e-16 | -4.6933006e-16 | 4.6787115e-16 |
| 3 | beta_final | 5 | 9.5367432e-07 | 1.1837645e-22 | 9.5367432e-07 | 9.5367432e-07 |
| 3 | early_decays | 5 | 92.2 | 79.47767 | 47 | 166 |
| 3 | total_decays | 5 | 5000 | 0 | 5000 | 5000 |
| 3 | beta_at_change | 5 | 0.0625 | 7.7579192e-18 | 0.0625 | 0.0625 |
| 3 | excess_trap_vs_sparse | 5 | 340 | 96.697983 | 284.6 | 425.4 |
| 3 | excess_post_trap_vs_sparse | 5 | 280.6 | 53.247535 | 244.2 | 326 |
| 4 | goals | 5 | 75.2 | 21.347131 | 58 | 90 |
| 4 | post_goals | 5 | 13.8 | 4.7116876 | 11 | 18 |
| 4 | truncations | 5 | 4.8 | 1.3038405 | 3.8 | 5.8 |
| 4 | shaped_return | 5 | 150.10877 | 39.872685 | 119.73869 | 180.47885 |
| 4 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 4 | greedy_path_success_only | 0 | — | — | — | — |
| 4 | threshold_restricted | 5 | 1320 | 2064.4612 | 300 | 3120 |
| 4 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 4 | first_gate_restricted | 5 | 2187.2 | 419.53927 | 1855.835 | 2503.8 |
| 4 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 4 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 4 | trap_visits | 5 | 1267.4 | 260.04096 | 1077.575 | 1482 |
| 4 | post_trap | 5 | 1090 | 178.45868 | 957 | 1237.6 |
| 4 | residual_max | 5 | 0.0010542957 | 0.00031768625 | 0.00081384243 | 0.0012947494 |
| 4 | local_defect_sum | 5 | -0.4199354 | 0.054779939 | -0.46001352 | -0.37760216 |
| 4 | beta_final | 5 | 0.0020996094 | 0.0017740139 | 0.00068359375 | 0.003515625 |
| 4 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 4 | total_decays | 5 | 9.6 | 1.8165902 | 8.2 | 11 |
| 4 | beta_at_change | 5 | 0.9 | 0.2236068 | 0.7 | 1 |
| 4 | excess_trap_vs_sparse | 5 | 531.4 | 239.9527 | 355 | 726.6 |
| 4 | excess_post_trap_vs_sparse | 5 | 502.4 | 165.50619 | 378.4 | 634.6 |
| 5 | goals | 5 | 75.2 | 19.524344 | 59.6 | 88.8 |
| 5 | post_goals | 5 | 14.4 | 6.4265076 | 10.2 | 20.2 |
| 5 | truncations | 5 | 4.8 | 1.3038405 | 3.8 | 5.8 |
| 5 | shaped_return | 5 | 150.25897 | 38.343133 | 121.12841 | 179.38953 |
| 5 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 5 | greedy_path_success_only | 0 | — | — | — | — |
| 5 | threshold_restricted | 5 | 1340 | 2057.4256 | 300 | 3120 |
| 5 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 5 | first_gate_restricted | 5 | 2182.6 | 459.94108 | 1811 | 2522 |
| 5 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 5 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 5 | trap_visits | 5 | 1278.2 | 270.44815 | 1077.4 | 1494.8 |
| 5 | post_trap | 5 | 1104.8 | 185.58475 | 964.8 | 1254.4 |
| 5 | residual_max | 5 | 7.7522789e-16 | 2.0774846e-16 | 6.2172489e-16 | 9.547918e-16 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.0036132813 | 0.0038385242 | 0.00078125 | 0.0064453125 |
| 5 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 5 | total_decays | 5 | 9 | 1.8708287 | 7.6 | 10.4 |
| 5 | beta_at_change | 5 | 0.9 | 0.2236068 | 0.7 | 1 |
| 5 | excess_trap_vs_sparse | 5 | 542.2 | 252.39295 | 354.8 | 739.4 |
| 5 | excess_post_trap_vs_sparse | 5 | 517.2 | 174.83335 | 392.2 | 657.4 |
| 6 | goals | 5 | 65.2 | 3.7013511 | 62 | 67.6 |
| 6 | post_goals | 5 | 58.2 | 3.4928498 | 55.6 | 61 |
| 6 | truncations | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 6 | shaped_return | 5 | 65.2 | 3.7013511 | 62 | 67.6 |
| 6 | greedy_success | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 6 | greedy_path_success_only | 1 | 16 | — | 16 | 16 |
| 6 | threshold_restricted | 5 | 4960 | 54.772256 | 4920 | 5000 |
| 6 | threshold_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 6 | first_gate_restricted | 5 | 466.4 | 154.52929 | 337.2 | 567.2 |
| 6 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | stable_gate_restricted | 5 | 3960 | 54.772256 | 3920 | 4000 |
| 6 | stable_gate_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 6 | trap_visits | 5 | 760.2 | 3.9623226 | 756.8 | 763 |
| 6 | post_trap | 5 | 605.2 | 6.340347 | 599.4 | 609.4 |
| 6 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 6 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 6 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 6 | beta_at_change | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 6 | excess_post_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 7 | goals | 5 | 0.8 | 1.7888544 | 0 | 2.4 |
| 7 | post_goals | 5 | 0 | 0 | 0 | 0 |
| 7 | truncations | 5 | 11.6 | 0.89442719 | 10.8 | 12 |
| 7 | shaped_return | 5 | 230.21183 | 23.650392 | 213.10888 | 247.6729 |
| 7 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | greedy_path_success_only | 0 | — | — | — | — |
| 7 | threshold_restricted | 5 | 5000 | 0 | 5000 | 5000 |
| 7 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 7 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 7 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 7 | trap_visits | 5 | 3012.2 | 1661.1236 | 1675.6 | 4163.6 |
| 7 | post_trap | 5 | 2765.2 | 1440.487 | 1494.4 | 3700.4 |
| 7 | residual_max | 5 | 0.34147755 | 0.10363573 | 0.25730484 | 0.42275709 |
| 7 | local_defect_sum | 5 | 123.09876 | 35.291222 | 97.060414 | 149.1371 |
| 7 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 7 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 7 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 7 | excess_trap_vs_sparse | 5 | 2252 | 1658.8115 | 918.8 | 3402.8 |
| 7 | excess_post_trap_vs_sparse | 5 | 2160 | 1435.5922 | 895 | 3092 |
| 8 | goals | 5 | 63 | 26.038433 | 39.6 | 81 |
| 8 | post_goals | 5 | 0.4 | 0.54772256 | 0 | 0.8 |
| 8 | truncations | 5 | 9.6 | 0.54772256 | 9.2 | 10 |
| 8 | shaped_return | 5 | 219.96154 | 42.928612 | 180.94615 | 249.06769 |
| 8 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 8 | greedy_path_success_only | 0 | — | — | — | — |
| 8 | threshold_restricted | 5 | 1280 | 2081.3457 | 300 | 3160 |
| 8 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 8 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 8 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 8 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 8 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 8 | trap_visits | 5 | 3041 | 286.58245 | 2820.2 | 3261.8 |
| 8 | post_trap | 5 | 2865.8 | 270.80565 | 2653.6 | 3078 |
| 8 | residual_max | 5 | 1.4983012e-15 | 2.20829e-16 | 1.2926884e-15 | 1.6296206e-15 |
| 8 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 8 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 8 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 8 | excess_trap_vs_sparse | 5 | 2280.8 | 289.188 | 2057.6 | 2504 |
| 8 | excess_post_trap_vs_sparse | 5 | 2260.6 | 273.37392 | 2047 | 2474.2 |
| 9 | goals | 5 | 91 | 10.559356 | 82.6 | 98.6 |
| 9 | post_goals | 5 | 21.4 | 6.465292 | 16.4 | 26.4 |
| 9 | truncations | 5 | 4 | 0.70710678 | 3.4 | 4.6 |
| 9 | shaped_return | 5 | 171.09264 | 27.08784 | 147.62267 | 190.78702 |
| 9 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 9 | greedy_path_success_only | 0 | — | — | — | — |
| 9 | threshold_restricted | 5 | 400 | 141.42136 | 300 | 520 |
| 9 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | first_gate_restricted | 5 | 1729.8 | 280.47228 | 1496.4 | 1959.6 |
| 9 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 9 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 9 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 9 | trap_visits | 5 | 1201.8 | 210.53907 | 1054.8 | 1374.8 |
| 9 | post_trap | 5 | 1006.6 | 147.72373 | 901 | 1129.6 |
| 9 | residual_max | 5 | 8.5632088e-16 | 1.9297387e-16 | 7.095846e-16 | 1.0117521e-15 |
| 9 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 9 | beta_final | 5 | 0.010351562 | 0.007294863 | 0.0044921875 | 0.015625 |
| 9 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 9 | total_decays | 5 | 7.2 | 1.7888544 | 6 | 8.8 |
| 9 | beta_at_change | 5 | 0.9 | 0.2236068 | 0.7 | 1 |
| 9 | excess_trap_vs_sparse | 5 | 441.6 | 209.8459 | 296 | 616 |
| 9 | excess_post_trap_vs_sparse | 5 | 401.4 | 142.83487 | 302 | 521.2 |
| 10 | goals | 5 | 70 | 4.9497475 | 66.4 | 74.2 |
| 10 | post_goals | 5 | 62.8 | 3.7682887 | 60.2 | 66.005 |
| 10 | truncations | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 10 | shaped_return | 5 | 70 | 4.9497475 | 66.4 | 74.2 |
| 10 | greedy_success | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 10 | greedy_path_success_only | 4 | 16 | 0 | 16 | 16 |
| 10 | threshold_restricted | 5 | 5000 | 0 | 5000 | 5000 |
| 10 | threshold_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 10 | first_gate_restricted | 5 | 445.8 | 25.430297 | 428.8 | 467.8 |
| 10 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 10 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 10 | stable_gate_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 10 | trap_visits | 5 | 764 | 13.472194 | 753.6 | 774.4 |
| 10 | post_trap | 5 | 618 | 11.313708 | 609.4 | 627 |
| 10 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 10 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 10 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 10 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 10 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 10 | beta_at_change | 5 | 0 | 0 | 0 | 0 |
| 10 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 10 | excess_post_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 11 | goals | 5 | 0.6 | 1.3416408 | 0 | 1.8 |
| 11 | post_goals | 5 | 0 | 0 | 0 | 0 |
| 11 | truncations | 5 | 11.8 | 0.4472136 | 11.4 | 12 |
| 11 | shaped_return | 5 | 215.25917 | 38.267397 | 182.86509 | 243.28284 |
| 11 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 11 | greedy_path_success_only | 0 | — | — | — | — |
| 11 | threshold_restricted | 5 | 5000 | 0 | 5000 | 5000 |
| 11 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 11 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 11 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 11 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 11 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 11 | trap_visits | 5 | 2495 | 2253.6925 | 719 | 4225.8 |
| 11 | post_trap | 5 | 2186 | 1939.3327 | 682.4 | 3663.4 |
| 11 | residual_max | 5 | 0.33490051 | 0.11579926 | 0.23866536 | 0.42330511 |
| 11 | local_defect_sum | 5 | 99.495325 | 59.853774 | 48.40432 | 143.52899 |
| 11 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 11 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 11 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 11 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 11 | excess_trap_vs_sparse | 5 | 1731 | 2242.9176 | -35.8 | 3453.2 |
| 11 | excess_post_trap_vs_sparse | 5 | 1568 | 1933.4749 | 67.4 | 3046 |
| 12 | goals | 5 | 60 | 28.451713 | 35.8 | 81 |
| 12 | post_goals | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 12 | truncations | 5 | 9.4 | 0.54772256 | 9 | 9.8 |
| 12 | shaped_return | 5 | 215.26308 | 47.529519 | 174.49615 | 250.02923 |
| 12 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 12 | greedy_path_success_only | 0 | — | — | — | — |
| 12 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 12 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 12 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 12 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 12 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 12 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 12 | trap_visits | 5 | 3064.4 | 353.821 | 2785.965 | 3339.4 |
| 12 | post_trap | 5 | 2896.8 | 363.75775 | 2606 | 3176.8 |
| 12 | residual_max | 5 | 1.0223872e-15 | 1.4097704e-16 | 8.9203487e-16 | 1.1160435e-15 |
| 12 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 12 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 12 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 12 | excess_trap_vs_sparse | 5 | 2300.4 | 345.3184 | 2025.28 | 2567.8 |
| 12 | excess_post_trap_vs_sparse | 5 | 2278.8 | 369.72584 | 1987 | 2562.6 |
| 13 | goals | 5 | 87 | 15.215124 | 74.6 | 97.4 |
| 13 | post_goals | 5 | 20.2 | 5.585696 | 16 | 24.605 |
| 13 | truncations | 5 | 3.8 | 0.83666003 | 3.2 | 4.4 |
| 13 | shaped_return | 5 | 165.61771 | 31.756905 | 140.92985 | 189.45387 |
| 13 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | greedy_path_success_only | 0 | — | — | — | — |
| 13 | threshold_restricted | 5 | 1300 | 2072.4382 | 300 | 3120 |
| 13 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 13 | first_gate_restricted | 5 | 1731 | 304.46675 | 1494.6 | 1981.4 |
| 13 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 13 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 13 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 13 | trap_visits | 5 | 1188.2 | 216.00741 | 1044.36 | 1372.2 |
| 13 | post_trap | 5 | 1002 | 141.23031 | 908.8 | 1122 |
| 13 | residual_max | 5 | 6.6613381e-16 | 3.2368285e-16 | 4.2188475e-16 | 9.1038288e-16 |
| 13 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 13 | beta_final | 5 | 0.0072265625 | 0.0055069813 | 0.0029296875 | 0.01171875 |
| 13 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 13 | total_decays | 5 | 7.6 | 1.5165751 | 6.6 | 8.8 |
| 13 | beta_at_change | 5 | 0.9 | 0.2236068 | 0.7 | 1 |
| 13 | excess_trap_vs_sparse | 5 | 424.2 | 213.33471 | 278 | 603 |
| 13 | excess_post_trap_vs_sparse | 5 | 384 | 146.80599 | 286.2 | 512.4 |
| 14 | goals | 5 | 80.2 | 6.7230945 | 75 | 85.4 |
| 14 | post_goals | 5 | 68 | 4.472136 | 64.395 | 71.4 |
| 14 | truncations | 5 | 0.8 | 0.4472136 | 0.4 | 1 |
| 14 | shaped_return | 5 | 81.095312 | 6.7497527 | 75.890484 | 86.350247 |
| 14 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 14 | greedy_path_success_only | 5 | 16 | 0 | 16 | 16 |
| 14 | threshold_restricted | 5 | 4900 | 122.47449 | 4800 | 4980 |
| 14 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 14 | first_gate_restricted | 5 | 378.2 | 203.66075 | 221.6 | 534.8 |
| 14 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 14 | stable_gate_restricted | 5 | 3900 | 122.47449 | 3800 | 3980 |
| 14 | stable_gate_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 14 | trap_visits | 5 | 774.2 | 19.34425 | 757.6 | 786.4 |
| 14 | post_trap | 5 | 651.4 | 37.673598 | 621.945 | 679 |
| 14 | residual_max | 5 | 2.220446e-16 | 8.7770837e-17 | 1.5543122e-16 | 2.8865799e-16 |
| 14 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 14 | beta_final | 5 | 7.8569766e-91 | 1.756195e-90 | 5.3938764e-95 | 2.3565566e-90 |
| 14 | early_decays | 5 | 2.2 | 1.0954451 | 1.4 | 3.2 |
| 14 | total_decays | 5 | 155.2 | 5.0695167 | 151 | 159.2 |
| 14 | beta_at_change | 5 | 9.3538907e-20 | 1.9046789e-19 | 1.439956e-21 | 2.6565071e-19 |
| 14 | excess_trap_vs_sparse | 5 | 38.2 | 15.530615 | 26 | 50.4 |
| 14 | excess_post_trap_vs_sparse | 5 | 63.8 | 33.357158 | 36.4 | 86.225 |
| 15 | goals | 5 | 83.4 | 13.352902 | 75.2 | 95.4 |
| 15 | post_goals | 5 | 54.8 | 19.07092 | 38 | 66.4 |
| 15 | truncations | 5 | 1 | 1.2247449 | 0.2 | 2 |
| 15 | shaped_return | 5 | 88.791526 | 22.026903 | 76.60904 | 108.84113 |
| 15 | greedy_success | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 15 | greedy_path_success_only | 2 | 16 | 0 | 16 | 16 |
| 15 | threshold_restricted | 5 | 4060 | 2101.9039 | 2180 | 5000 |
| 15 | threshold_attainment | 5 | 0.4 | 0.54772256 | 0.11762077 | 0.76927572 |
| 15 | first_gate_restricted | 5 | 697.4 | 455.53573 | 450.6 | 1104 |
| 15 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 15 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 15 | stable_gate_attainment | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 15 | trap_visits | 5 | 845 | 105.81352 | 776.2 | 942.4 |
| 15 | post_trap | 5 | 712.6 | 82.269678 | 650.8 | 780.8 |
| 15 | residual_max | 5 | 8.6736174e-17 | 5.6478504e-17 | 4.3715032e-17 | 1.3322676e-16 |
| 15 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 15 | beta_final | 5 | 3.0058126e-46 | 6.163785e-46 | 3.4211388e-48 | 8.5836373e-46 |
| 15 | early_decays | 5 | 2 | 0.70710678 | 1.4 | 2.6 |
| 15 | total_decays | 5 | 154.4 | 4.6151923 | 150.6 | 157.8 |
| 15 | beta_at_change | 5 | 0.05 | 0.1118034 | 4.3655746e-11 | 0.15 |
| 15 | excess_trap_vs_sparse | 5 | 109 | 94.278842 | 53.2 | 190.6 |
| 15 | excess_post_trap_vs_sparse | 5 | 125 | 70.445014 | 72.2 | 183 |
| 16 | goals | 5 | 105 | 2.3452079 | 103.2 | 106.805 |
| 16 | post_goals | 5 | 21.8 | 1.3038405 | 20.8 | 22.8 |
| 16 | truncations | 5 | 3.2 | 0.4472136 | 3 | 3.6 |
| 16 | shaped_return | 5 | 142.42294 | 5.3164831 | 138.39594 | 146.55683 |
| 16 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 16 | greedy_path_success_only | 0 | — | — | — | — |
| 16 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 16 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | first_gate_restricted | 5 | 1511.2 | 142.17138 | 1428.8 | 1635.6 |
| 16 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 16 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 16 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 16 | trap_visits | 5 | 1144.4 | 151.32349 | 1041.4 | 1282.8 |
| 16 | post_trap | 5 | 922.8 | 108.57117 | 843.8 | 1020 |
| 16 | residual_max | 5 | 4.4073714e-16 | 2.4677938e-16 | 2.840722e-16 | 6.7034423e-16 |
| 16 | local_defect_sum | 5 | 8.4905485e-15 | 4.3597482e-15 | 5.2376388e-15 | 1.1743458e-14 |
| 16 | beta_final | 5 | 7.0728954e-08 | 1.1867476e-08 | 6.0795027e-08 | 7.9430858e-08 |
| 16 | early_decays | 5 | 1.6 | 0.54772256 | 1.2 | 2 |
| 16 | total_decays | 5 | 149.8 | 1.6431677 | 148.6 | 151.2 |
| 16 | beta_at_change | 5 | 0.4149 | 0.036056206 | 0.3888 | 0.441 |
| 16 | excess_trap_vs_sparse | 5 | 408.4 | 133.11574 | 332.4 | 529.4 |
| 16 | excess_post_trap_vs_sparse | 5 | 335.2 | 95.768993 | 278 | 419.6 |
| 17 | goals | 5 | 103 | 1.8708287 | 101.6 | 104.6 |
| 17 | post_goals | 5 | 19.8 | 1.3038405 | 18.8 | 20.8 |
| 17 | truncations | 5 | 3.8 | 0.4472136 | 3.4 | 4 |
| 17 | shaped_return | 5 | 147.83371 | 2.8134011 | 145.68298 | 150.21611 |
| 17 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 17 | greedy_path_success_only | 0 | — | — | — | — |
| 17 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 17 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | first_gate_restricted | 5 | 1703.4 | 117.381 | 1606.8 | 1790.2 |
| 17 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 17 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 17 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 17 | trap_visits | 5 | 1173.4 | 156.50815 | 1068.6 | 1295.17 |
| 17 | post_trap | 5 | 949.2 | 113.66486 | 869.8 | 1036.05 |
| 17 | residual_max | 5 | 3.2268627e-16 | 1.2054628e-16 | 2.2928441e-16 | 4.1488149e-16 |
| 17 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 17 | beta_final | 5 | 4.4250488e-05 | 4.4617284e-05 | 1.6784668e-05 | 8.5449219e-05 |
| 17 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 17 | total_decays | 5 | 7 | 0.70710678 | 6.4 | 7.6 |
| 17 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 17 | excess_trap_vs_sparse | 5 | 437.4 | 137.02299 | 349.2 | 544.64 |
| 17 | excess_post_trap_vs_sparse | 5 | 361.6 | 97.469482 | 298 | 438.445 |
| 18 | goals | 5 | 102.2 | 2.3874673 | 100.6 | 104.4 |
| 18 | post_goals | 5 | 19 | 0.70710678 | 18.4 | 19.6 |
| 18 | truncations | 5 | 3.8 | 0.4472136 | 3.4 | 4 |
| 18 | shaped_return | 5 | 149.61964 | 3.3767168 | 147.22629 | 152.57898 |
| 18 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 18 | greedy_path_success_only | 0 | — | — | — | — |
| 18 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 18 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | first_gate_restricted | 5 | 1784 | 161.62302 | 1661.6 | 1899 |
| 18 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 18 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 18 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 18 | trap_visits | 5 | 1212.8 | 176.11133 | 1093.8 | 1347.43 |
| 18 | post_trap | 5 | 988.6 | 133.45524 | 895.8 | 1086.73 |
| 18 | residual_max | 5 | 2.5329882e-16 | 1.4943811e-16 | 1.5543122e-16 | 3.7734132e-16 |
| 18 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 18 | beta_final | 5 | 0.005078125 | 0.0026203922 | 0.003125 | 0.00703125 |
| 18 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 18 | total_decays | 5 | 6.8 | 0.83666003 | 6.2 | 7.4 |
| 18 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 18 | excess_trap_vs_sparse | 5 | 476.8 | 156.12719 | 373.2 | 599.325 |
| 18 | excess_post_trap_vs_sparse | 5 | 401 | 116.82893 | 322 | 494.84 |
| 19 | goals | 5 | 98.2 | 3.7013511 | 95.6 | 101.2 |
| 19 | post_goals | 5 | 15 | 1.2247449 | 14 | 15.8 |
| 19 | truncations | 5 | 7 | 0 | 7 | 7 |
| 19 | shaped_return | 5 | 168.91501 | 4.9038249 | 165.34544 | 172.71827 |
| 19 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | greedy_path_success_only | 0 | — | — | — | — |
| 19 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 19 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 19 | first_gate_restricted | 5 | 2819 | 398.24239 | 2468 | 3042.8 |
| 19 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 19 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 19 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 19 | trap_visits | 5 | 1468.8 | 192.34656 | 1343.4 | 1620.045 |
| 19 | post_trap | 5 | 1244.6 | 148.83649 | 1144.6 | 1361.13 |
| 19 | residual_max | 5 | 5.2305988e-16 | 1.1688406e-16 | 4.4601853e-16 | 6.276579e-16 |
| 19 | local_defect_sum | 5 | 1.2821688e-14 | 1.4593502e-15 | 1.1662893e-14 | 1.3980483e-14 |
| 19 | beta_final | 5 | 0.15376719 | 0.0070170182 | 0.14749098 | 0.1569053 |
| 19 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 19 | total_decays | 5 | 11.2 | 0.4472136 | 11 | 11.6 |
| 19 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 19 | excess_trap_vs_sparse | 5 | 732.8 | 173.41194 | 622.8 | 868.88 |
| 19 | excess_post_trap_vs_sparse | 5 | 657 | 133.89922 | 571.6 | 763.895 |
| 20 | goals | 5 | 99.8 | 3.2710854 | 97.6 | 102.8 |
| 20 | post_goals | 5 | 16.6 | 0.54772256 | 16.2 | 17 |
| 20 | truncations | 5 | 5 | 0 | 5 | 5 |
| 20 | shaped_return | 5 | 158.33159 | 4.0202969 | 155.41543 | 161.80757 |
| 20 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | greedy_path_success_only | 0 | — | — | — | — |
| 20 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 20 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 20 | first_gate_restricted | 5 | 2236.6 | 66.202719 | 2186.2 | 2289.4 |
| 20 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 20 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 20 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 20 | trap_visits | 5 | 1289.6 | 200.7618 | 1149.4 | 1436.785 |
| 20 | post_trap | 5 | 1065.4 | 158.6452 | 952.2 | 1183.105 |
| 20 | residual_max | 5 | 4.2960362e-16 | 1.7305263e-16 | 3.1906622e-16 | 5.8189401e-16 |
| 20 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 20 | beta_final | 5 | 0.03125 | 0 | 0.03125 | 0.03125 |
| 20 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 20 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 20 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 20 | excess_trap_vs_sparse | 5 | 553.6 | 180.48629 | 428.8 | 688.915 |
| 20 | excess_post_trap_vs_sparse | 5 | 477.8 | 141.46448 | 377.6 | 584.305 |
| 21 | goals | 5 | 99.8 | 4.6043458 | 96.6 | 103.8 |
| 21 | post_goals | 5 | 16.6 | 2.1908902 | 14.6 | 18.2 |
| 21 | truncations | 5 | 6.4 | 0.54772256 | 6 | 6.8 |
| 21 | shaped_return | 5 | 168.36548 | 5.5753691 | 164.32096 | 172.94163 |
| 21 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 21 | greedy_path_success_only | 0 | — | — | — | — |
| 21 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 21 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | first_gate_restricted | 5 | 2727 | 161.32576 | 2602.6 | 2848 |
| 21 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 21 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 21 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 21 | trap_visits | 5 | 1429.6 | 207.06352 | 1282.8 | 1577.635 |
| 21 | post_trap | 5 | 1205.4 | 165.5364 | 1085.6 | 1330 |
| 21 | residual_max | 5 | 4.1463897e-16 | 1.5391749e-16 | 2.9974827e-16 | 5.4062593e-16 |
| 21 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 21 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 21 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 21 | total_decays | 5 | 2 | 0 | 2 | 2 |
| 21 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 21 | excess_trap_vs_sparse | 5 | 693.6 | 186.46796 | 562.2 | 828.205 |
| 21 | excess_post_trap_vs_sparse | 5 | 617.8 | 147.74539 | 511 | 726.325 |
| 22 | goals | 5 | 83.6 | 3.0495901 | 81.4 | 86.2 |
| 22 | post_goals | 5 | 0.4 | 0.54772256 | 0 | 0.8 |
| 22 | truncations | 5 | 9.6 | 0.54772256 | 9.2 | 10 |
| 22 | shaped_return | 5 | 169.53896 | 4.0201667 | 166.47744 | 172.7565 |
| 22 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 22 | greedy_path_success_only | 0 | — | — | — | — |
| 22 | threshold_restricted | 5 | 300 | 0 | 300 | 300 |
| 22 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 22 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 22 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 22 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 22 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 22 | trap_visits | 5 | 1795 | 201.549 | 1653.4 | 1939.08 |
| 22 | post_trap | 5 | 1570.8 | 159.89278 | 1455 | 1693.2 |
| 22 | residual_max | 5 | 7.6532608e-16 | 1.6467804e-16 | 6.4259924e-16 | 8.8805291e-16 |
| 22 | local_defect_sum | 5 | 1.9595436e-14 | 9.2872371e-16 | 1.8801627e-14 | 2.0278224e-14 |
| 22 | beta_final | 5 | 0.34263 | 0.019964487 | 0.32805 | 0.35721 |
| 22 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 22 | total_decays | 5 | 3.6 | 0.54772256 | 3.2 | 4 |
| 22 | beta_at_change | 5 | 0.5 | 0 | 0.5 | 0.5 |
| 22 | excess_trap_vs_sparse | 5 | 1059 | 181.29672 | 932.8 | 1187.31 |
| 22 | excess_post_trap_vs_sparse | 5 | 983.2 | 142.31901 | 881.6 | 1087.77 |
| 23 | goals | 5 | 73.8 | 9.1487704 | 67 | 81.4 |
| 23 | post_goals | 5 | 59.2 | 5.9329588 | 54 | 63.4 |
| 23 | truncations | 5 | 0.6 | 0.54772256 | 0.2 | 1 |
| 23 | shaped_return | 5 | 75.684755 | 9.1030494 | 68.949396 | 83.323901 |
| 23 | greedy_success | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 23 | greedy_path_success_only | 3 | 16 | 0 | 16 | 16 |
| 23 | threshold_restricted | 5 | 5000 | 0 | 5000 | 5000 |
| 23 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 23 | first_gate_restricted | 5 | 518 | 74.85319 | 458.4 | 574.8 |
| 23 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 23 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 23 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 23 | trap_visits | 5 | 816.4 | 83.031922 | 755.6 | 886.4 |
| 23 | post_trap | 5 | 698.2 | 104.99381 | 620 | 784 |
| 23 | residual_max | 5 | 5.7731597e-16 | 3.8778423e-16 | 3.1086245e-16 | 9.1038288e-16 |
| 23 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 23 | beta_final | 5 | 6.28364e-90 | 1.4050645e-89 | 9.5096551e-99 | 1.8850919e-89 |
| 23 | early_decays | 5 | 3.6 | 1.8165902 | 2.2 | 5 |
| 23 | total_decays | 5 | 159 | 6.9641941 | 152.6 | 163.2 |
| 23 | beta_at_change | 5 | 2.2204469e-16 | 3.8459247e-16 | 1.323489e-22 | 5.7731598e-16 |
| 23 | excess_trap_vs_sparse | 5 | 80.4 | 76.901235 | 20.6 | 140.2 |
| 23 | excess_post_trap_vs_sparse | 5 | 110.6 | 107.21614 | 27.4 | 193.8 |
| 24 | goals | 5 | 93.8 | 13.141537 | 83.8 | 103.8 |
| 24 | post_goals | 5 | 50.2 | 25.113741 | 30.6 | 69.8 |
| 24 | truncations | 5 | 1.6 | 0.89442719 | 1 | 2.4 |
| 24 | shaped_return | 5 | 108.68897 | 30.351469 | 86.79198 | 133.9193 |
| 24 | greedy_success | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 24 | greedy_path_success_only | 3 | 16 | 0 | 16 | 16 |
| 24 | threshold_restricted | 5 | 3060 | 2522.4988 | 1180 | 4940 |
| 24 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 24 | first_gate_restricted | 5 | 815.6 | 378.86515 | 541 | 1130.8 |
| 24 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 24 | stable_gate_restricted | 5 | 3940 | 134.16408 | 3820 | 4000 |
| 24 | stable_gate_attainment | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 24 | trap_visits | 5 | 980.4 | 271.31587 | 788.8 | 1199.27 |
| 24 | post_trap | 5 | 817 | 195.53644 | 675.2 | 966.6 |
| 24 | residual_max | 5 | 4.2255198e-16 | 2.3961565e-16 | 2.4625074e-16 | 6.2172489e-16 |
| 24 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 24 | beta_final | 5 | 4.8082054e-45 | 9.8502715e-45 | 2.0143665e-46 | 1.3627628e-44 |
| 24 | early_decays | 5 | 2.4 | 1.1401754 | 1.6 | 3.2 |
| 24 | total_decays | 5 | 150.2 | 3.3466401 | 147.4 | 152.4 |
| 24 | beta_at_change | 5 | 0.15 | 0.2236068 | 1.8684659e-09 | 0.35 |
| 24 | excess_trap_vs_sparse | 5 | 244.4 | 255.6703 | 63 | 460.6 |
| 24 | excess_post_trap_vs_sparse | 5 | 229.4 | 184.08775 | 95 | 368.105 |
| 25 | goals | 5 | 96.2 | 3.4928498 | 94 | 99.2 |
| 25 | post_goals | 5 | 19.8 | 4.2071368 | 16.4 | 23 |
| 25 | truncations | 5 | 4 | 0.70710678 | 3.4 | 4.6 |
| 25 | shaped_return | 5 | 150.48332 | 19.449905 | 138.49728 | 168.12357 |
| 25 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | greedy_path_success_only | 0 | — | — | — | — |
| 25 | threshold_restricted | 5 | 360 | 89.442719 | 300 | 440 |
| 25 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 25 | first_gate_restricted | 5 | 1771.2 | 231.43185 | 1617.8 | 1984.4 |
| 25 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 25 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 25 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 25 | trap_visits | 5 | 1179.8 | 220.96764 | 1052.8 | 1373.6 |
| 25 | post_trap | 5 | 972 | 169.62901 | 870.4 | 1118.8 |
| 25 | residual_max | 5 | 9.0070205e-16 | 2.8107821e-16 | 6.8833828e-16 | 1.1255895e-15 |
| 25 | local_defect_sum | 5 | 7.5012203e-15 | 7.3768258e-15 | 1.0944411e-15 | 1.2686215e-14 |
| 25 | beta_final | 5 | 8.9197995e-08 | 1.6762631e-08 | 7.6162695e-08 | 1.0247507e-07 |
| 25 | early_decays | 5 | 3 | 2.3452079 | 1.6 | 5.2 |
| 25 | total_decays | 5 | 154.2 | 1.7888544 | 152.8 | 155.6 |
| 25 | beta_at_change | 5 | 0.60633378 | 0.16889507 | 0.51018336 | 0.7643862 |
| 25 | excess_trap_vs_sparse | 5 | 443.8 | 206.70801 | 328 | 627.4 |
| 25 | excess_post_trap_vs_sparse | 5 | 384.4 | 162.14592 | 288.4 | 526.4 |
| 26 | goals | 5 | 77.2 | 20.290392 | 60 | 90.2 |
| 26 | post_goals | 5 | 16.2 | 9.0111043 | 11 | 24.2 |
| 26 | truncations | 5 | 4.2 | 1.3038405 | 3 | 5 |
| 26 | shaped_return | 5 | 145.57411 | 40.74677 | 114.47775 | 176.67047 |
| 26 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | greedy_path_success_only | 0 | — | — | — | — |
| 26 | threshold_restricted | 5 | 1340 | 2057.4256 | 300 | 3120 |
| 26 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 26 | first_gate_restricted | 5 | 1978.2 | 560.85355 | 1470.6 | 2354.6 |
| 26 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 26 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 26 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 26 | trap_visits | 5 | 1235.8 | 274.38422 | 1034 | 1444.4 |
| 26 | post_trap | 5 | 1058.8 | 192.18663 | 914.2 | 1203.4 |
| 26 | residual_max | 5 | 6.8166923e-16 | 3.8682e-16 | 3.7958744e-16 | 9.8375102e-16 |
| 26 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 26 | beta_final | 5 | 0.00019650459 | 0.00043606779 | 6.6757202e-07 | 0.00058674812 |
| 26 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 26 | total_decays | 5 | 9 | 2.3452079 | 7 | 10.4 |
| 26 | beta_at_change | 5 | 0.85 | 0.3354102 | 0.55 | 1 |
| 26 | excess_trap_vs_sparse | 5 | 499.8 | 256.90796 | 312 | 689.6 |
| 26 | excess_post_trap_vs_sparse | 5 | 471.2 | 183.75718 | 332.2 | 608.8 |
| 27 | goals | 5 | 57.4 | 28.130055 | 35.6 | 78.6 |
| 27 | post_goals | 5 | 1.4 | 2.607681 | 0 | 3.8 |
| 27 | truncations | 5 | 9.6 | 0.54772256 | 9.2 | 10 |
| 27 | shaped_return | 5 | 174.80227 | 46.63709 | 136.53168 | 209.70389 |
| 27 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 27 | greedy_path_success_only | 0 | — | — | — | — |
| 27 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 27 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 27 | first_gate_restricted | 5 | 3942.8 | 127.90309 | 3828.4 | 4000 |
| 27 | first_gate_attainment | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 27 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 27 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 27 | trap_visits | 5 | 1664.4 | 307.78125 | 1447.2 | 1939.2 |
| 27 | post_trap | 5 | 1503.4 | 227.02379 | 1330.8 | 1682.6 |
| 27 | residual_max | 5 | 1.1207232e-15 | 2.4554808e-16 | 9.3019328e-16 | 1.3058378e-15 |
| 27 | local_defect_sum | 5 | 2.6539881e-14 | 6.2507658e-15 | 2.2229441e-14 | 3.1689373e-14 |
| 27 | beta_final | 5 | 0.19353766 | 0.011277122 | 0.18530202 | 0.20177331 |
| 27 | early_decays | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 27 | total_decays | 5 | 15.6 | 0.54772256 | 15.2 | 16 |
| 27 | beta_at_change | 5 | 0.98 | 0.04472136 | 0.94 | 1 |
| 27 | excess_trap_vs_sparse | 5 | 928.4 | 287.12419 | 726.4 | 1185.6 |
| 27 | excess_post_trap_vs_sparse | 5 | 915.8 | 208.79104 | 759.6 | 1087 |
| 28 | goals | 5 | 64.6 | 25.725474 | 45 | 84 |
| 28 | post_goals | 5 | 9.4 | 6.6558245 | 5.6 | 15.4 |
| 28 | truncations | 5 | 7 | 1.2247449 | 6 | 7.8 |
| 28 | shaped_return | 5 | 162.68226 | 43.011375 | 128.49111 | 195.15482 |
| 28 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 28 | greedy_path_success_only | 0 | — | — | — | — |
| 28 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 28 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 28 | first_gate_restricted | 5 | 3013.2 | 375.80407 | 2681.4 | 3253.2 |
| 28 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 28 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 28 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 28 | trap_visits | 5 | 1489.2 | 251.18161 | 1313.2 | 1707.8 |
| 28 | post_trap | 5 | 1328.8 | 181.7545 | 1186.2 | 1474.2 |
| 28 | residual_max | 5 | 9.8857756e-16 | 3.4364109e-16 | 6.8439706e-16 | 1.1642731e-15 |
| 28 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 28 | beta_final | 5 | 0.034375 | 0.025674495 | 0.015625 | 0.053125 |
| 28 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 28 | total_decays | 5 | 2.6 | 0.54772256 | 2.2 | 3 |
| 28 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 28 | excess_trap_vs_sparse | 5 | 753.2 | 234.18518 | 594.8 | 966 |
| 28 | excess_post_trap_vs_sparse | 5 | 741.2 | 167.75041 | 610.4 | 885.2 |
| 29 | goals | 5 | 59.8 | 27.453597 | 38 | 80.4 |
| 29 | post_goals | 5 | 4.6 | 4.3931765 | 1.8 | 8.4 |
| 29 | truncations | 5 | 8.4 | 0.89442719 | 7.6 | 9 |
| 29 | shaped_return | 5 | 172.68856 | 45.403923 | 135.91462 | 206.84404 |
| 29 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 29 | greedy_path_success_only | 0 | — | — | — | — |
| 29 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 29 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 29 | first_gate_restricted | 5 | 3406.4 | 604.31349 | 2907.2 | 3842.8 |
| 29 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 29 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 29 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 29 | trap_visits | 5 | 1654.8 | 317.01057 | 1431.2 | 1928 |
| 29 | post_trap | 5 | 1494.4 | 248.60169 | 1303.8 | 1694.4 |
| 29 | residual_max | 5 | 9.0748457e-16 | 3.3411172e-16 | 6.0340078e-16 | 1.1314454e-15 |
| 29 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 29 | beta_final | 5 | 0.125 | 0 | 0.125 | 0.125 |
| 29 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 29 | total_decays | 5 | 3 | 0 | 3 | 3 |
| 29 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 29 | excess_trap_vs_sparse | 5 | 918.8 | 299.24772 | 712.8 | 1186.2 |
| 29 | excess_post_trap_vs_sparse | 5 | 906.8 | 233.77382 | 728 | 1105.4 |
| 30 | goals | 5 | 55.4 | 31.197756 | 29.6 | 78.6 |
| 30 | post_goals | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 30 | truncations | 5 | 9.8 | 0.4472136 | 9.4 | 10 |
| 30 | shaped_return | 5 | 205.2563 | 50.93263 | 163.07772 | 243.34644 |
| 30 | greedy_success | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 30 | greedy_path_success_only | 0 | — | — | — | — |
| 30 | threshold_restricted | 5 | 2180 | 2574.296 | 300 | 4060 |
| 30 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 30 | first_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 30 | first_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 30 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 30 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 30 | trap_visits | 5 | 2165.2 | 319.53826 | 1904.4 | 2401 |
| 30 | post_trap | 5 | 2004.8 | 308.99951 | 1764.4 | 2224.825 |
| 30 | residual_max | 5 | 1.7318536e-15 | 3.8899003e-16 | 1.4412712e-15 | 2.0224361e-15 |
| 30 | local_defect_sum | 5 | 3.4011682e-14 | 5.927151e-15 | 2.9454217e-14 | 3.8254677e-14 |
| 30 | beta_final | 5 | 0.67068 | 0.032601871 | 0.6561 | 0.69984 |
| 30 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 30 | total_decays | 5 | 3.8 | 0.4472136 | 3.4 | 4 |
| 30 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 30 | excess_trap_vs_sparse | 5 | 1429.2 | 303.88106 | 1184.4 | 1646.4 |
| 30 | excess_post_trap_vs_sparse | 5 | 1417.2 | 294.95288 | 1185.6 | 1622.85 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 0 − 5 | goals | 4.6 | 29.610809 | -13, 31.4 | 1 / 0 / 4 |
| 0 − 5 | trap_visits | -542.2 | 252.39295 | -739.4, -354.8 | 0 / 0 / 5 |
| 0 − 5 | post_goals | 58.6 | 16.652327 | 43.6, 70.81 | 5 / 0 / 0 |
| 0 − 5 | post_trap | -517.2 | 174.83335 | -657.4, -392.2 | 0 / 0 / 5 |
| 1 − 0 | goals | -79.2 | 12.316655 | -90.2, -70.2 | 0 / 0 / 5 |
| 1 − 0 | trap_visits | 2844.4 | 946.33784 | 2160, 3568.2 | 5 / 0 / 0 |
| 1 − 0 | post_goals | -73 | 13.322913 | -84.8, -63 | 0 / 0 / 5 |
| 1 − 0 | post_trap | 2682.2 | 609.04162 | 2226, 3152.4 | 5 / 0 / 0 |
| 1 − 5 | goals | -74.6 | 20.659138 | -88.8, -58 | 0 / 0 / 5 |
| 1 − 5 | trap_visits | 2302.2 | 877.99869 | 1660, 2994.8 | 5 / 0 / 0 |
| 1 − 5 | post_goals | -14.4 | 6.4265076 | -20.2, -10.2 | 0 / 0 / 5 |
| 1 − 5 | post_trap | 2165 | 570.28984 | 1748.2, 2653.4 | 5 / 0 / 0 |
| 2 − 0 | goals | -24.4 | 34.875493 | -51.265, 1.4 | 1 / 0 / 4 |
| 2 − 0 | trap_visits | 1738.6 | 411.78368 | 1424, 2061 | 5 / 0 / 0 |
| 2 − 0 | post_goals | -72.8 | 13.330416 | -84.8, -62.8 | 0 / 0 / 5 |
| 2 − 0 | post_trap | 1726.6 | 439.2423 | 1386.4, 2081.4 | 5 / 0 / 0 |
| 2 − 5 | goals | -19.8 | 18.753666 | -36.8, -9.8 | 0 / 0 / 5 |
| 2 − 5 | trap_visits | 1196.4 | 481.6153 | 855.2, 1605.6 | 5 / 0 / 0 |
| 2 − 5 | post_goals | -14.2 | 6.6105976 | -20, -9.8 | 0 / 0 / 5 |
| 2 − 5 | post_trap | 1209.4 | 507.68622 | 855.2, 1644.6 | 5 / 0 / 0 |
| 3 − 0 | goals | 25.2 | 12.194261 | 14.2, 32.2 | 5 / 0 / 0 |
| 3 − 0 | trap_visits | 340 | 96.697983 | 284.6, 425.4 | 5 / 0 / 0 |
| 3 − 0 | post_goals | -44.4 | 13.427584 | -55.4, -34.6 | 0 / 0 / 5 |
| 3 − 0 | post_trap | 280.6 | 53.247535 | 244.2, 326 | 5 / 0 / 0 |
| 3 − 5 | goals | 29.8 | 17.640862 | 19.2, 45.2 | 5 / 0 / 0 |
| 3 − 5 | trap_visits | -202.2 | 179.64326 | -345.2, -64.2 | 0 / 0 / 5 |
| 3 − 5 | post_goals | 14.2 | 5.6302753 | 9.2, 18.2 | 5 / 0 / 0 |
| 3 − 5 | post_trap | -236.6 | 140.46459 | -346, -128.2 | 0 / 0 / 5 |
| 4 − 0 | goals | -4.6 | 31.437239 | -33, 14.2 | 4 / 0 / 1 |
| 4 − 0 | trap_visits | 531.4 | 239.9527 | 355, 726.6 | 5 / 0 / 0 |
| 4 − 0 | post_goals | -59.2 | 16.407315 | -72.005, -45.2 | 0 / 0 / 5 |
| 4 − 0 | post_trap | 502.4 | 165.50619 | 378.4, 634.6 | 5 / 0 / 0 |
| 4 − 5 | goals | 0 | 1.8708287 | -1.6, 1.2 | 2 / 2 / 1 |
| 4 − 5 | trap_visits | -10.8 | 26.555602 | -25.4, 12.8 | 1 / 0 / 4 |
| 4 − 5 | post_goals | -0.6 | 2.3021729 | -2.4, 1.2 | 2 / 1 / 2 |
| 4 − 5 | post_trap | -14.8 | 17.810109 | -25.4, 0.8 | 1 / 0 / 4 |
| 5 − 0 | goals | -4.6 | 29.610809 | -31.4, 13 | 4 / 0 / 1 |
| 5 − 0 | trap_visits | 542.2 | 252.39295 | 354.8, 739.4 | 5 / 0 / 0 |
| 5 − 0 | post_goals | -58.6 | 16.652327 | -70.81, -43.6 | 0 / 0 / 5 |
| 5 − 0 | post_trap | 517.2 | 174.83335 | 392.2, 657.4 | 5 / 0 / 0 |
| 6 − 0 | goals | -14.6 | 12.739702 | -25, -5.385 | 1 / 0 / 4 |
| 6 − 0 | trap_visits | 24.2 | 31.043518 | 3.2, 51.2 | 4 / 1 / 0 |
| 6 − 0 | post_goals | -14.8 | 12.949903 | -25.4, -4.4 | 1 / 0 / 4 |
| 6 − 0 | post_trap | 17.6 | 29.42448 | -3.4, 39.8 | 4 / 0 / 1 |
| 7 − 1 | goals | 0.2 | 0.4472136 | 0, 0.6 | 1 / 4 / 0 |
| 7 − 1 | trap_visits | -568.2 | 931.23772 | -1395.4, 28.4 | 1 / 0 / 4 |
| 7 − 1 | post_goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 7 − 1 | post_trap | -504.6 | 956.50734 | -1346, 57.865 | 1 / 0 / 4 |
| 7 − 6 | goals | -64.4 | 3.3615473 | -66.6, -61.4 | 0 / 0 / 5 |
| 7 − 6 | trap_visits | 2252 | 1658.8115 | 918.8, 3402.8 | 4 / 0 / 1 |
| 7 − 6 | post_goals | -58.2 | 3.4928498 | -61, -55.6 | 0 / 0 / 5 |
| 7 − 6 | post_trap | 2160 | 1435.5922 | 895, 3092 | 4 / 0 / 1 |
| 8 − 2 | goals | 7.6 | 9.8132563 | 1.4, 15.8 | 3 / 2 / 0 |
| 8 − 2 | trap_visits | 566.4 | 232.9384 | 371.8, 727.8 | 5 / 0 / 0 |
| 8 − 2 | post_goals | 0.2 | 0.4472136 | 0, 0.6 | 1 / 4 / 0 |
| 8 − 2 | post_trap | 551.6 | 241.32198 | 361, 717.4 | 5 / 0 / 0 |
| 8 − 6 | goals | -2.2 | 26.799254 | -26.4, 16.2 | 3 / 0 / 2 |
| 8 − 6 | trap_visits | 2280.8 | 289.188 | 2057.6, 2504 | 5 / 0 / 0 |
| 8 − 6 | post_goals | -57.8 | 3.5637059 | -60.6, -55.2 | 0 / 0 / 5 |
| 8 − 6 | post_trap | 2260.6 | 273.37392 | 2047, 2474.2 | 5 / 0 / 0 |
| 9 − 5 | goals | 15.8 | 9.2032603 | 9.4, 23.2 | 5 / 0 / 0 |
| 9 − 5 | trap_visits | -76.4 | 72.400276 | -130.2, -18.6 | 1 / 0 / 4 |
| 9 − 5 | post_goals | 7 | 3.5355339 | 4.8, 10.2 | 5 / 0 / 0 |
| 9 − 5 | post_trap | -98.2 | 51.601357 | -136.8, -57.78 | 0 / 0 / 5 |
| 9 − 6 | goals | 25.8 | 12.173742 | 16.6, 34.605 | 5 / 0 / 0 |
| 9 − 6 | trap_visits | 441.6 | 209.8459 | 296, 616 | 5 / 0 / 0 |
| 9 − 6 | post_goals | -36.8 | 7.981228 | -43, -30.6 | 0 / 0 / 5 |
| 9 − 6 | post_trap | 401.4 | 142.83487 | 302, 521.2 | 5 / 0 / 0 |
| 10 − 0 | goals | -9.8 | 16.02186 | -22.8, 3.6 | 1 / 0 / 4 |
| 10 − 0 | trap_visits | 28 | 36.117863 | 6, 60.2 | 4 / 0 / 1 |
| 10 − 0 | post_goals | -10.2 | 15.722595 | -22.8, 2.8 | 1 / 0 / 4 |
| 10 − 0 | post_trap | 30.4 | 37.152389 | 3.2, 61.4 | 4 / 0 / 1 |
| 11 − 1 | goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 11 − 1 | trap_visits | -1085.4 | 1472.0242 | -2282.8, -21.4 | 0 / 1 / 4 |
| 11 − 1 | post_goals | 0 | 0 | 0, 0 | 0 / 5 / 0 |
| 11 − 1 | post_trap | -1083.8 | 1469.4059 | -2278, -21.4 | 0 / 1 / 4 |
| 11 − 10 | goals | -69.4 | 5.1283526 | -73.8, -66.2 | 0 / 0 / 5 |
| 11 − 10 | trap_visits | 1731 | 2242.9176 | -35.8, 3453.2 | 3 / 0 / 2 |
| 11 − 10 | post_goals | -62.8 | 3.7682887 | -66.005, -60.2 | 0 / 0 / 5 |
| 11 − 10 | post_trap | 1568 | 1933.4749 | 67.4, 3046 | 3 / 0 / 2 |
| 12 − 2 | goals | 4.6 | 4.7222876 | 1, 8.2 | 3 / 2 / 0 |
| 12 − 2 | trap_visits | 589.8 | 190.58253 | 446.4, 732.6 | 5 / 0 / 0 |
| 12 − 2 | post_goals | 0.4 | 0.54772256 | 0, 0.8 | 2 / 3 / 0 |
| 12 − 2 | post_trap | 582.6 | 193.28037 | 433.2, 726.6 | 5 / 0 / 0 |
| 12 − 10 | goals | -10 | 32.534597 | -38, 13.6 | 3 / 0 / 2 |
| 12 − 10 | trap_visits | 2300.4 | 345.3184 | 2025.28, 2567.8 | 5 / 0 / 0 |
| 12 − 10 | post_goals | -62.2 | 3.7013511 | -65.2, -59.6 | 0 / 0 / 5 |
| 12 − 10 | post_trap | 2278.8 | 369.72584 | 1987, 2562.6 | 5 / 0 / 0 |
| 13 − 5 | goals | 11.8 | 4.6583259 | 8.2, 15.4 | 5 / 0 / 0 |
| 13 − 5 | trap_visits | -90 | 74.296702 | -147.2, -34 | 0 / 0 / 5 |
| 13 − 5 | post_goals | 5.8 | 2.3874673 | 4, 7.8 | 5 / 0 / 0 |
| 13 − 5 | post_trap | -102.8 | 63.825543 | -157.2, -56 | 0 / 0 / 5 |
| 13 − 10 | goals | 17 | 16.941074 | 3.79, 29.2 | 4 / 0 / 1 |
| 13 − 10 | trap_visits | 424.2 | 213.33471 | 278, 603 | 5 / 0 / 0 |
| 13 − 10 | post_goals | -42.6 | 3.2863353 | -45.4, -40.2 | 0 / 0 / 5 |
| 13 − 10 | post_trap | 384 | 146.80599 | 286.2, 512.4 | 5 / 0 / 0 |
| 14 − 0 | goals | 0.4 | 13.813037 | -11.8, 8.805 | 3 / 0 / 2 |
| 14 − 0 | trap_visits | 38.2 | 15.530615 | 26, 50.4 | 5 / 0 / 0 |
| 14 − 0 | post_goals | -5 | 11.575837 | -14.21, 2.8 | 1 / 1 / 3 |
| 14 − 0 | post_trap | 63.8 | 33.357158 | 36.4, 86.225 | 5 / 0 / 0 |
| 14 − 18 | goals | -22 | 5.2440442 | -25.6, -17.6 | 0 / 0 / 5 |
| 14 − 18 | trap_visits | -438.6 | 163.01626 | -560.825, -328.4 | 0 / 0 / 5 |
| 14 − 18 | post_goals | 49 | 4.8989795 | 44.795, 52.6 | 5 / 0 / 0 |
| 14 − 18 | post_trap | -337.2 | 117.3465 | -434.2, -253 | 0 / 0 / 5 |
| 15 − 0 | goals | 3.6 | 19.462785 | -11.4, 18 | 3 / 0 / 2 |
| 15 − 0 | trap_visits | 109 | 94.278842 | 53.2, 190.6 | 5 / 0 / 0 |
| 15 − 0 | post_goals | -18.2 | 22.420972 | -36.4, -1.6 | 1 / 0 / 4 |
| 15 − 0 | post_trap | 125 | 70.445014 | 72.2, 183 | 5 / 0 / 0 |
| 15 − 18 | goals | -18.8 | 13.535139 | -28, -7.4 | 1 / 0 / 4 |
| 15 − 18 | trap_visits | -367.8 | 196.91292 | -511.2, -219.6 | 0 / 0 / 5 |
| 15 − 18 | post_goals | 35.8 | 18.899735 | 19, 47 | 5 / 0 / 0 |
| 15 − 18 | post_trap | -276 | 129.40634 | -373, -179 | 0 / 0 / 5 |
| 16 − 0 | goals | 25.2 | 13.627179 | 13, 34.005 | 5 / 0 / 0 |
| 16 − 0 | trap_visits | 408.4 | 133.11574 | 332.4, 529.4 | 5 / 0 / 0 |
| 16 − 0 | post_goals | -51.2 | 13.065221 | -62.8, -41.8 | 0 / 0 / 5 |
| 16 − 0 | post_trap | 335.2 | 95.768993 | 278, 419.6 | 5 / 0 / 0 |
| 16 − 18 | goals | 2.8 | 0.83666003 | 2.2, 3.4 | 5 / 0 / 0 |
| 16 − 18 | trap_visits | -68.4 | 57.517823 | -118, -28.8 | 0 / 0 / 5 |
| 16 − 18 | post_goals | 2.8 | 0.83666003 | 2.2, 3.4 | 5 / 0 / 0 |
| 16 − 18 | post_trap | -65.8 | 52.408969 | -110.2, -28.8 | 0 / 0 / 5 |
| 17 − 0 | goals | 23.2 | 13.349157 | 11.2, 32.2 | 5 / 0 / 0 |
| 17 − 0 | trap_visits | 437.4 | 137.02299 | 349.2, 544.64 | 5 / 0 / 0 |
| 17 − 0 | post_goals | -53.2 | 12.969194 | -64.4, -43.6 | 0 / 0 / 5 |
| 17 − 0 | post_trap | 361.6 | 97.469482 | 298, 438.445 | 5 / 0 / 0 |
| 17 − 18 | goals | 0.8 | 0.83666003 | 0.2, 1.4 | 3 / 2 / 0 |
| 17 − 18 | trap_visits | -39.4 | 20.366639 | -54.8, -24 | 0 / 0 / 5 |
| 17 − 18 | post_goals | 0.8 | 0.83666003 | 0.2, 1.4 | 3 / 2 / 0 |
| 17 − 18 | post_trap | -39.4 | 20.366639 | -54.8, -24 | 0 / 0 / 5 |
| 18 − 0 | goals | 22.4 | 13.903237 | 10, 31.405 | 4 / 0 / 1 |
| 18 − 0 | trap_visits | 476.8 | 156.12719 | 373.2, 599.325 | 5 / 0 / 0 |
| 18 − 0 | post_goals | -54 | 13.360389 | -65.8, -44.2 | 0 / 0 / 5 |
| 18 − 0 | post_trap | 401 | 116.82893 | 322, 494.84 | 5 / 0 / 0 |
| 19 − 0 | goals | 18.4 | 13.240091 | 7, 27 | 4 / 0 / 1 |
| 19 − 0 | trap_visits | 732.8 | 173.41194 | 622.8, 868.88 | 5 / 0 / 0 |
| 19 − 0 | post_goals | -58 | 12.389512 | -68.8, -49 | 0 / 0 / 5 |
| 19 − 0 | post_trap | 657 | 133.89922 | 571.6, 763.895 | 5 / 0 / 0 |
| 19 − 18 | goals | -4 | 1.5811388 | -5.2, -2.8 | 0 / 0 / 5 |
| 19 − 18 | trap_visits | 256 | 20.639767 | 244, 274.8 | 5 / 0 / 0 |
| 19 − 18 | post_goals | -4 | 1.5811388 | -5.2, -2.8 | 0 / 0 / 5 |
| 19 − 18 | post_trap | 256 | 20.639767 | 244, 274.8 | 5 / 0 / 0 |
| 20 − 0 | goals | 20 | 14.177447 | 7.6, 29.4 | 4 / 0 / 1 |
| 20 − 0 | trap_visits | 553.6 | 180.48629 | 428.8, 688.915 | 5 / 0 / 0 |
| 20 − 0 | post_goals | -56.4 | 13.427584 | -68.4, -46.6 | 0 / 0 / 5 |
| 20 − 0 | post_trap | 477.8 | 141.46448 | 377.6, 584.305 | 5 / 0 / 0 |
| 20 − 18 | goals | -2.4 | 0.89442719 | -3, -1.6 | 0 / 0 / 5 |
| 20 − 18 | trap_visits | 76.8 | 27.471804 | 55.6, 97.805 | 5 / 0 / 0 |
| 20 − 18 | post_goals | -2.4 | 0.89442719 | -3, -1.6 | 0 / 0 / 5 |
| 20 − 18 | post_trap | 76.8 | 27.471804 | 55.6, 97.805 | 5 / 0 / 0 |
| 21 − 0 | goals | 20 | 13.416408 | 8.4, 28.2 | 4 / 0 / 1 |
| 21 − 0 | trap_visits | 693.6 | 186.46796 | 562.2, 828.205 | 5 / 0 / 0 |
| 21 − 0 | post_goals | -56.4 | 12.340989 | -67.4, -48 | 0 / 0 / 5 |
| 21 − 0 | post_trap | 617.8 | 147.74539 | 511, 726.325 | 5 / 0 / 0 |
| 21 − 18 | goals | -2.4 | 2.5099801 | -4.4, -0.4 | 1 / 0 / 4 |
| 21 − 18 | trap_visits | 216.8 | 36.670151 | 189, 246 | 5 / 0 / 0 |
| 21 − 18 | post_goals | -2.4 | 2.5099801 | -4.4, -0.4 | 1 / 0 / 4 |
| 21 − 18 | post_trap | 216.8 | 36.670151 | 189, 246 | 5 / 0 / 0 |
| 22 − 0 | goals | 3.8 | 13.627179 | -8, 12.805 | 4 / 0 / 1 |
| 22 − 0 | trap_visits | 1059 | 181.29672 | 932.8, 1187.31 | 5 / 0 / 0 |
| 22 − 0 | post_goals | -72.6 | 12.93445 | -84.2, -62.8 | 0 / 0 / 5 |
| 22 − 0 | post_trap | 983.2 | 142.31901 | 881.6, 1087.77 | 5 / 0 / 0 |
| 22 − 18 | goals | -18.6 | 0.89442719 | -19.4, -18 | 0 / 0 / 5 |
| 22 − 18 | trap_visits | 582.2 | 32.034357 | 559.2, 609 | 5 / 0 / 0 |
| 22 − 18 | post_goals | -18.6 | 0.89442719 | -19.4, -18 | 0 / 0 / 5 |
| 22 − 18 | post_trap | 582.2 | 32.034357 | 559.2, 609 | 5 / 0 / 0 |
| 23 − 0 | goals | -6 | 18.881208 | -22.2, 7.6 | 2 / 1 / 2 |
| 23 − 0 | trap_visits | 80.4 | 76.901235 | 20.6, 140.2 | 4 / 0 / 1 |
| 23 − 0 | post_goals | -13.8 | 15.385058 | -25.4, -2.575 | 1 / 0 / 4 |
| 23 − 0 | post_trap | 110.6 | 107.21614 | 27.4, 193.8 | 4 / 0 / 1 |
| 23 − 5 | goals | -1.4 | 16.742162 | -14.2, 11 | 3 / 0 / 2 |
| 23 − 5 | trap_visits | -461.8 | 209.58697 | -629.8, -301.8 | 0 / 0 / 5 |
| 23 − 5 | post_goals | 44.8 | 5.0695167 | 41, 49 | 5 / 0 / 0 |
| 23 − 5 | post_trap | -406.6 | 132.83373 | -509.4, -303.8 | 0 / 0 / 5 |
| 24 − 0 | goals | 14 | 20.772578 | -3.6, 29.2 | 4 / 0 / 1 |
| 24 − 0 | trap_visits | 244.4 | 255.6703 | 63, 460.6 | 5 / 0 / 0 |
| 24 − 0 | post_goals | -22.8 | 24.772969 | -42.2, -4.6 | 1 / 0 / 4 |
| 24 − 0 | post_trap | 229.4 | 184.08775 | 95, 368.105 | 5 / 0 / 0 |
| 24 − 5 | goals | 18.6 | 14.397917 | 7.4, 30.005 | 5 / 0 / 0 |
| 24 − 5 | trap_visits | -297.8 | 115.75059 | -403.6, -219.8 | 0 / 0 / 5 |
| 24 − 5 | post_goals | 35.8 | 21.487205 | 19.6, 52 | 5 / 0 / 0 |
| 24 − 5 | post_trap | -287.8 | 75.320648 | -349.2, -231.505 | 0 / 0 / 5 |
| 25 − 0 | goals | 16.4 | 13.296616 | 4.4, 24.8 | 4 / 0 / 1 |
| 25 − 0 | trap_visits | 443.8 | 206.70801 | 328, 627.4 | 5 / 0 / 0 |
| 25 − 0 | post_goals | -53.2 | 14.669697 | -64.6, -42.395 | 0 / 0 / 5 |
| 25 − 0 | post_trap | 384.4 | 162.14592 | 288.4, 526.4 | 5 / 0 / 0 |
| 25 − 5 | goals | 21 | 17.860571 | 9.2, 35.6 | 5 / 0 / 0 |
| 25 − 5 | trap_visits | -98.4 | 155.21694 | -223.8, 8.6 | 2 / 0 / 3 |
| 25 − 5 | post_goals | 5.4 | 4.7222876 | 1.6, 9.4 | 4 / 0 / 1 |
| 25 − 5 | post_trap | -132.8 | 122.2567 | -243.8, -58.2 | 0 / 0 / 5 |
| 26 − 0 | goals | -2.6 | 31.548376 | -30.4, 14.8 | 4 / 0 / 1 |
| 26 − 0 | trap_visits | 499.8 | 256.90796 | 312, 689.6 | 5 / 0 / 0 |
| 26 − 0 | post_goals | -56.8 | 19.967474 | -71.405, -39.4 | 0 / 0 / 5 |
| 26 − 0 | post_trap | 471.2 | 183.75718 | 332.2, 608.8 | 5 / 0 / 0 |
| 26 − 5 | goals | 2 | 3.8078866 | -0.6, 5 | 3 / 1 / 1 |
| 26 − 5 | trap_visits | -42.4 | 27.636932 | -59.4, -17.6 | 1 / 0 / 4 |
| 26 − 5 | post_goals | 1.8 | 3.4205263 | -0.6, 4.405 | 3 / 1 / 1 |
| 26 − 5 | post_trap | -46 | 31.416556 | -67.2, -18.2 | 1 / 0 / 4 |
| 27 − 0 | goals | -22.4 | 33.29114 | -49.2, 1.4 | 1 / 0 / 4 |
| 27 − 0 | trap_visits | 928.4 | 287.12419 | 726.4, 1185.6 | 5 / 0 / 0 |
| 27 − 0 | post_goals | -71.6 | 15.241391 | -84.8, -59.2 | 0 / 0 / 5 |
| 27 − 0 | post_trap | 915.8 | 208.79104 | 759.6, 1087 | 5 / 0 / 0 |
| 27 − 5 | goals | -17.8 | 14.342245 | -30.8, -9.8 | 0 / 0 / 5 |
| 27 − 5 | trap_visits | 386.2 | 86.51705 | 311, 448 | 5 / 0 / 0 |
| 27 − 5 | post_goals | -13 | 4.3011626 | -16.6, -9.8 | 0 / 0 / 5 |
| 27 − 5 | post_trap | 398.6 | 102.37089 | 311, 472.8 | 5 / 0 / 0 |
| 28 − 0 | goals | -15.2 | 31.30016 | -40.4, 6.8 | 2 / 0 / 3 |
| 28 − 0 | trap_visits | 753.2 | 234.18518 | 594.8, 966 | 5 / 0 / 0 |
| 28 − 0 | post_goals | -63.6 | 17.572706 | -77, -48 | 0 / 0 / 5 |
| 28 − 0 | post_trap | 741.2 | 167.75041 | 610.4, 885.2 | 5 / 0 / 0 |
| 28 − 5 | goals | -10.6 | 12.033287 | -21.4, -4.4 | 0 / 0 / 5 |
| 28 − 5 | trap_visits | 211 | 113.5011 | 118, 289.4 | 5 / 0 / 0 |
| 28 − 5 | post_goals | -5 | 1.4142136 | -6.2, -4 | 0 / 0 / 5 |
| 28 − 5 | post_trap | 224 | 130.67134 | 118, 315.86 | 5 / 0 / 0 |
| 29 − 0 | goals | -20 | 32.179186 | -45.2, 3.2 | 1 / 0 / 4 |
| 29 − 0 | trap_visits | 918.8 | 299.24772 | 712.8, 1186.2 | 5 / 0 / 0 |
| 29 − 0 | post_goals | -68.4 | 15.646086 | -80.805, -54.8 | 0 / 0 / 5 |
| 29 − 0 | post_trap | 906.8 | 233.77382 | 728, 1105.4 | 5 / 0 / 0 |
| 29 − 5 | goals | -15.4 | 14.397917 | -28.4, -8 | 0 / 0 / 5 |
| 29 − 5 | trap_visits | 376.6 | 145.51392 | 249, 469.8 | 5 / 0 / 0 |
| 29 − 5 | post_goals | -9.8 | 2.3874673 | -11.605, -8 | 0 / 0 / 5 |
| 29 − 5 | post_trap | 389.6 | 159.51426 | 249.6, 495.84 | 5 / 0 / 0 |
| 30 − 0 | goals | -24.4 | 34.875493 | -51.265, 1.4 | 1 / 0 / 4 |
| 30 − 0 | trap_visits | 1429.2 | 303.88106 | 1184.4, 1646.4 | 5 / 0 / 0 |
| 30 − 0 | post_goals | -72.8 | 13.330416 | -84.8, -62.8 | 0 / 0 / 5 |
| 30 − 0 | post_trap | 1417.2 | 294.95288 | 1185.6, 1622.85 | 5 / 0 / 0 |
| 30 − 5 | goals | -19.8 | 18.753666 | -36.8, -9.8 | 0 / 0 / 5 |
| 30 − 5 | trap_visits | 887 | 302.42602 | 638, 1128.8 | 5 / 0 / 0 |
| 30 − 5 | post_goals | -14.2 | 6.6105976 | -20, -9.8 | 0 / 0 / 5 |
| 30 − 5 | post_trap | 900 | 324.50963 | 639.8, 1167.8 | 5 / 0 / 0 |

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
| 0 | goals | 5 | 294.8 | 22.653918 | 274.2 | 308 |
| 0 | post_goals | 5 | 275.6 | 23.201293 | 254.4 | 289.6 |
| 0 | truncations | 5 | 0.2 | 0.4472136 | 0 | 0.6 |
| 0 | shaped_return | 5 | 294.8 | 22.653918 | 274.2 | 308 |
| 0 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | greedy_path_success_only | 5 | 10.4 | 0.89442719 | 10 | 11.2 |
| 0 | threshold_restricted | 5 | 5060 | 1092.2454 | 4480 | 6040 |
| 0 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 0 | first_gate_restricted | 5 | 181.6 | 94.669425 | 114 | 261.2 |
| 0 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 0 | stable_gate_restricted | 5 | 2060 | 1092.2454 | 1480 | 3040 |
| 0 | stable_gate_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 0 | trap_visits | 5 | 1050.2 | 51.49466 | 1008.6 | 1087.2 |
| 0 | post_trap | 5 | 585.2 | 54.595787 | 537.4 | 626.45 |
| 0 | residual_max | 5 | 0 | 0 | 0 | 0 |
| 0 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_final | 5 | 0 | 0 | 0 | 0 |
| 0 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 0 | beta_at_change | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 0 | excess_post_trap_vs_sparse | 5 | 0 | 0 | 0 | 0 |
| 1 | goals | 5 | 36.8 | 72.977394 | 0.8 | 102.8 |
| 1 | post_goals | 5 | 36.6 | 72.531373 | 0.8 | 102.2 |
| 1 | truncations | 5 | 14 | 4.2426407 | 10.2 | 16.8 |
| 1 | shaped_return | 5 | 376.8284 | 63.609377 | 332.74438 | 430.61302 |
| 1 | greedy_success | 5 | 0.2 | 0.4472136 | 0.036224109 | 0.62446537 |
| 1 | greedy_path_success_only | 1 | 12 | — | 12 | 12 |
| 1 | threshold_restricted | 5 | 7000 | 0 | 7000 | 7000 |
| 1 | threshold_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | first_gate_restricted | 5 | 2555.2 | 1604.4659 | 1284.8 | 3735.6 |
| 1 | first_gate_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 1 | stable_gate_restricted | 5 | 4000 | 0 | 4000 | 4000 |
| 1 | stable_gate_attainment | 5 | 0 | 0 | 2.7755576e-17 | 0.43448246 |
| 1 | trap_visits | 5 | 4259.6 | 1177.6762 | 3328.8 | 5190.4 |
| 1 | post_trap | 5 | 2347.8 | 1215.8411 | 1369.2 | 3240.2 |
| 1 | residual_max | 5 | 0.3736634 | 0.08121234 | 0.32097305 | 0.44076623 |
| 1 | local_defect_sum | 5 | 176.58533 | 87.59575 | 102.04 | 237.66929 |
| 1 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 1 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 1 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 1 | excess_trap_vs_sparse | 5 | 3209.4 | 1213.5732 | 2254.8 | 4164 |
| 1 | excess_post_trap_vs_sparse | 5 | 1762.6 | 1262.7244 | 749 | 2687.8 |
| 2 | goals | 5 | 344.4 | 8.2036577 | 337.4 | 350 |
| 2 | post_goals | 5 | 344.4 | 8.2036577 | 337.4 | 350 |
| 2 | truncations | 5 | 7 | 0 | 7 | 7 |
| 2 | shaped_return | 5 | 745.92846 | 9.375333 | 738.70846 | 753.74308 |
| 2 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | greedy_path_success_only | 5 | 10 | 0 | 10 | 10 |
| 2 | threshold_restricted | 5 | 3360 | 134.16408 | 3300 | 3480 |
| 2 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | first_gate_restricted | 5 | 63.6 | 19.295077 | 50 | 79.4 |
| 2 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | stable_gate_restricted | 5 | 360 | 134.16408 | 300 | 480 |
| 2 | stable_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 2 | trap_visits | 5 | 3291 | 386.05505 | 2998.6 | 3619.6 |
| 2 | post_trap | 5 | 884 | 171.52405 | 788.6 | 1039.2 |
| 2 | residual_max | 5 | 1.5659055e-15 | 3.5133762e-16 | 1.3033084e-15 | 1.8285026e-15 |
| 2 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_final | 5 | 1 | 0 | 1 | 1 |
| 2 | early_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | total_decays | 5 | 0 | 0 | 0 | 0 |
| 2 | beta_at_change | 5 | 1 | 0 | 1 | 1 |
| 2 | excess_trap_vs_sparse | 5 | 2240.8 | 412.54479 | 1938 | 2605.2 |
| 2 | excess_post_trap_vs_sparse | 5 | 298.8 | 217.25032 | 190 | 495.6 |
| 3 | goals | 5 | 297.4 | 5.6391489 | 293 | 301.8 |
| 3 | post_goals | 5 | 280.2 | 5.4037024 | 276 | 284.4 |
| 3 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 3 | shaped_return | 5 | 307.12712 | 5.8170409 | 302.38528 | 311.44164 |
| 3 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | greedy_path_success_only | 5 | 10 | 0 | 10 | 10 |
| 3 | threshold_restricted | 5 | 4520 | 130.38405 | 4420 | 4620.5 |
| 3 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | first_gate_restricted | 5 | 131.2 | 80.051234 | 74 | 193.8 |
| 3 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | stable_gate_restricted | 5 | 1520 | 130.38405 | 1420 | 1620.5 |
| 3 | stable_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 3 | trap_visits | 5 | 1168.4 | 57.847213 | 1114.6 | 1207.6 |
| 3 | post_trap | 5 | 602 | 14.491377 | 591.6 | 614.4 |
| 3 | residual_max | 5 | 7.0538337e-16 | 7.8648544e-16 | 2.1807153e-16 | 1.3299793e-15 |
| 3 | local_defect_sum | 5 | -2.2850583e-16 | 3.3987103e-16 | -5.0621814e-16 | 6.287409e-17 |
| 3 | beta_final | 5 | 3.7252903e-09 | 4.6240802e-25 | 3.7252903e-09 | 3.7252903e-09 |
| 3 | early_decays | 5 | 1053.8 | 134.47937 | 965.4 | 1168.2 |
| 3 | total_decays | 5 | 7000 | 0 | 7000 | 7000 |
| 3 | beta_at_change | 5 | 0.00024414062 | 0 | 0.00024414062 | 0.00024414062 |
| 3 | excess_trap_vs_sparse | 5 | 118.2 | 85.250806 | 61.4 | 196.4 |
| 3 | excess_post_trap_vs_sparse | 5 | 16.8 | 64.982305 | -28.6 | 72 |
| 4 | goals | 5 | 285 | 34.604913 | 254 | 306.8 |
| 4 | post_goals | 5 | 266.8 | 35.541525 | 234.4 | 288.4 |
| 4 | truncations | 5 | 2.4 | 0.54772256 | 2 | 2.8 |
| 4 | shaped_return | 5 | 315.08099 | 35.367143 | 285.12983 | 339.76488 |
| 4 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | greedy_path_success_only | 5 | 11.2 | 2.6832816 | 10 | 13.6 |
| 4 | threshold_restricted | 5 | 5120 | 1052.1407 | 4620 | 6060 |
| 4 | threshold_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 4 | first_gate_restricted | 5 | 200.2 | 127.39388 | 105.2 | 297 |
| 4 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 4 | stable_gate_restricted | 5 | 2120 | 1052.1407 | 1620 | 3060 |
| 4 | stable_gate_attainment | 5 | 0.8 | 0.4472136 | 0.37553463 | 0.96377589 |
| 4 | trap_visits | 5 | 1160 | 204.33306 | 983.2 | 1306.6 |
| 4 | post_trap | 5 | 488.2 | 233.75029 | 276.2 | 602.4 |
| 4 | residual_max | 5 | 0.0012237245 | 0.0008134684 | 0.00061482529 | 0.0018667386 |
| 4 | local_defect_sum | 5 | -0.42019231 | 0.10108877 | -0.51199519 | -0.36949519 |
| 4 | beta_final | 5 | 0.05 | 0.01711633 | 0.0375 | 0.0625 |
| 4 | early_decays | 5 | 4.4 | 0.54772256 | 4 | 4.8 |
| 4 | total_decays | 5 | 4.4 | 0.54772256 | 4 | 4.8 |
| 4 | beta_at_change | 5 | 0.05 | 0.01711633 | 0.0375 | 0.0625 |
| 4 | excess_trap_vs_sparse | 5 | 109.8 | 240.80012 | -89 | 280.15 |
| 4 | excess_post_trap_vs_sparse | 5 | -97 | 271.77104 | -345.4 | 41.8 |
| 5 | goals | 5 | 278.2 | 30.490982 | 251.6 | 298 |
| 5 | post_goals | 5 | 259 | 32.372828 | 230 | 280.2 |
| 5 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 5 | shaped_return | 5 | 310.63094 | 30.355248 | 284.77625 | 330.777 |
| 5 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | greedy_path_success_only | 5 | 11.6 | 2.607681 | 10 | 14 |
| 5 | threshold_restricted | 5 | 5620 | 1267.675 | 4660 | 6580 |
| 5 | threshold_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 5 | first_gate_restricted | 5 | 230.8 | 150.01567 | 120.2 | 344.4 |
| 5 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 5 | stable_gate_restricted | 5 | 2620 | 1267.675 | 1660 | 3580 |
| 5 | stable_gate_attainment | 5 | 0.6 | 0.54772256 | 0.23072428 | 0.88237923 |
| 5 | trap_visits | 5 | 1156.6 | 219.79149 | 973.8 | 1316.6 |
| 5 | post_trap | 5 | 463.4 | 218.0947 | 266.6 | 583.2 |
| 5 | residual_max | 5 | 8.4691033e-16 | 2.7761692e-16 | 6.0700276e-16 | 1.047478e-15 |
| 5 | local_defect_sum | 5 | 0 | 0 | 0 | 0 |
| 5 | beta_final | 5 | 0.05625 | 0.013975425 | 0.04375 | 0.0625 |
| 5 | early_decays | 5 | 4 | 0.70710678 | 3.4 | 4.6 |
| 5 | total_decays | 5 | 4.2 | 0.4472136 | 4 | 4.6 |
| 5 | beta_at_change | 5 | 0.05625 | 0.013975425 | 0.04375 | 0.0625 |
| 5 | excess_trap_vs_sparse | 5 | 106.4 | 233.61785 | -90.8 | 271.2 |
| 5 | excess_post_trap_vs_sparse | 5 | -121.8 | 234.57025 | -328.8 | 22.4 |
| 6 | goals | 5 | 360.8 | 7.6941536 | 356.2 | 367.6 |
| 6 | post_goals | 5 | 347.6 | 7.6354437 | 342.6 | 354.4 |
| 6 | truncations | 5 | 2.2 | 0.4472136 | 2 | 2.6 |
| 6 | shaped_return | 5 | 707.90537 | 13.871826 | 698.77432 | 720.30515 |
| 6 | greedy_success | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | greedy_path_success_only | 5 | 10 | 0 | 10 | 10 |
| 6 | threshold_restricted | 5 | 3380 | 44.72136 | 3340 | 3400 |
| 6 | threshold_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | first_gate_restricted | 5 | 104.4 | 60.173084 | 58.8 | 152.8 |
| 6 | first_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | stable_gate_restricted | 5 | 380 | 44.72136 | 340 | 400 |
| 6 | stable_gate_attainment | 5 | 1 | 0 | 0.56551754 | 1 |
| 6 | trap_visits | 5 | 1925.8 | 263.2835 | 1706.8 | 2148.4 |
| 6 | post_trap | 5 | 894 | 161.32731 | 809.6 | 1041.4 |
| 6 | residual_max | 5 | 8.8359739e-16 | 2.1874763e-16 | 7.1706394e-16 | 1.047478e-15 |
| 6 | local_defect_sum | 5 | -6.0489808e-15 | 6.4218009e-15 | -1.1842437e-14 | -1.6512833e-15 |
| 6 | beta_final | 5 | 0.99999999 | 4.7816999e-09 | 0.99999998 | 0.99999999 |
| 6 | early_decays | 5 | 4 | 0.70710678 | 3.4 | 4.6 |
| 6 | total_decays | 5 | 7.4 | 0.54772256 | 7 | 7.8 |
| 6 | beta_at_change | 5 | 0.27717293 | 0.060798552 | 0.22907787 | 0.32087727 |
| 6 | excess_trap_vs_sparse | 5 | 875.6 | 247.30912 | 677.2 | 1067.4 |
| 6 | excess_post_trap_vs_sparse | 5 | 308.8 | 124.6122 | 239 | 421.6 |

| Arm − reference | Metric | Mean difference | SD | 95% interval | Wins / ties / losses |
|---|---|---:|---:|---|---|
| 1 − 0 | goals | -258 | 71.179351 | -301.6, -194.2 | 0 / 0 / 5 |
| 1 − 0 | trap_visits | 3209.4 | 1213.5732 | 2254.8, 4164 | 5 / 0 / 0 |
| 1 − 0 | post_goals | -239 | 70.830784 | -282.8, -175.8 | 0 / 0 / 5 |
| 1 − 0 | post_trap | 1762.6 | 1262.7244 | 749, 2687.8 | 4 / 0 / 1 |
| 2 − 0 | goals | 49.6 | 26.434826 | 33.4, 73.4 | 5 / 0 / 0 |
| 2 − 0 | trap_visits | 2240.8 | 412.54479 | 1938, 2605.2 | 5 / 0 / 0 |
| 2 − 0 | post_goals | 68.8 | 26.948098 | 52.2, 92.8 | 5 / 0 / 0 |
| 2 − 0 | post_trap | 298.8 | 217.25032 | 190, 495.6 | 5 / 0 / 0 |
| 3 − 0 | goals | 2.6 | 26.216407 | -14.6, 25.615 | 2 / 0 / 3 |
| 3 − 0 | trap_visits | 118.2 | 85.250806 | 61.4, 196.4 | 5 / 0 / 0 |
| 3 − 0 | post_goals | 4.6 | 26.359059 | -12.8, 27.43 | 2 / 0 / 3 |
| 3 − 0 | post_trap | 16.8 | 64.982305 | -28.6, 72 | 2 / 0 / 3 |
| 4 − 0 | goals | -9.8 | 49.580238 | -52.2, 26.6 | 2 / 0 / 3 |
| 4 − 0 | trap_visits | 109.8 | 240.80012 | -89, 280.15 | 4 / 0 / 1 |
| 4 − 0 | post_goals | -8.8 | 50.43015 | -53, 27 | 2 / 0 / 3 |
| 4 − 0 | post_trap | -97 | 271.77104 | -345.4, 41.8 | 3 / 0 / 2 |
| 5 − 0 | goals | -16.6 | 44.478084 | -50.435, 19 | 1 / 0 / 4 |
| 5 − 0 | trap_visits | 106.4 | 233.61785 | -90.8, 271.2 | 4 / 0 / 1 |
| 5 − 0 | post_goals | -16.6 | 45.632225 | -53.015, 18 | 1 / 0 / 4 |
| 5 − 0 | post_trap | -121.8 | 234.57025 | -328.8, 22.4 | 2 / 0 / 3 |
| 6 − 0 | goals | 66 | 19.33908 | 55.2, 83.2 | 5 / 0 / 0 |
| 6 − 0 | trap_visits | 875.6 | 247.30912 | 677.2, 1067.4 | 5 / 0 / 0 |
| 6 − 0 | post_goals | 72 | 19.937402 | 60.8, 89.405 | 5 / 0 / 0 |
| 6 − 0 | post_trap | 308.8 | 124.6122 | 239, 421.6 | 5 / 0 / 0 |
| 6 − 5 | goals | 82.6 | 28.970675 | 63.4, 108 | 5 / 0 / 0 |
| 6 − 5 | trap_visits | 769.2 | 254.41148 | 573.8, 969.6 | 5 / 0 / 0 |
| 6 − 5 | post_goals | 88.6 | 29.93827 | 68.4, 114.6 | 5 / 0 / 0 |
| 6 − 5 | post_trap | 430.6 | 249.48006 | 238.2, 623 | 5 / 0 / 0 |
