# CS4620J Topic 5 — Is More Planning Always Better?

Under an equal budget of real interactions, increasing Dyna-Q from 5 to 50 backups per step helped in the deterministic maze and reduced reward at 20% and 30% slip. Reliability gating improved single-sample prioritized sweeping under slip. An empirical transition model earned more goals than either single-sample prioritized planner. During a forced model freeze, the adaptive planner could avoid wrong backups and still fail to recover faster.

## Reproduce

Run in this directory. The experiment uses Python 3.12, NumPy, Matplotlib, and a local C++17 compiler. The Python entry point builds the tabular kernel on first use. The supplied Windows environment uses MinGW-w64 g++ on PATH. Set `CXX` to a compatible compiler executable if necessary. Python dependencies are pinned in `requirements.txt`. The saved data and plotting code are sufficient to rebuild the figures without a compiler.

```powershell
$python = 'D:\temp\course\CS462\tmp\nb3_venv\Scripts\python.exe'
& $python run_all.py --pilot
& $python run_all.py --seeds 30
& $python run_all.py --plot-only
& $python -m unittest discover -s tests -v
```

The pilot uses seeds 1000–1004 and writes to `results/pilot/`. The main suite uses seeds 0–29. All 100 distinct configurations use every seed. Identical settings shared by different experiment panels reuse the same runs. A seed is the independent replicate. The 100 configurations evaluated on a given seed are paired observations. `--workers N` controls local CPU parallelism. Other positive seed counts write to a separate `results/seeds_N/` directory. Numerical behavior was verified with the compiler and libraries recorded in `results/execution.json`.

## Testbeds and budgets

| Testbed | Real steps | Layout and change | BFS steps before → after |
|---|---:|---|---:|
| Static | 4,000 | Left gate, row 3, column 0 | 16 |
| Blocking | 4,000 | After 1,000 steps the right gate closes and the left gate opens | 10 → 16 |
| Shortcut | 6,000 | After 3,000 steps a right gate opens alongside the existing left gate | 16 → 10 |
| Stochastic | 4,000 | Same left-gate maze as static, with perpendicular action slips | 16 under intended motion |

All four grids have 6 rows and 9 columns, start at (5, 3), and end at (0, 8). Coordinates are zero-based. The goal pays +1 and all other transitions pay zero. Every planner receives the original real reward. Truncating at 400 steps resets the position and preserves the global clock. Every nonterminal transition bootstraps, including the transition that reaches the time limit. Environment motion at interactions 1,001 and 3,001 first uses the changed blocking and shortcut layouts, respectively. A state occupied when a wall appears follows NB4’s usual rule for movement out of that state.

The slip sweep uses probabilities 0, 0.1, 0.2 and 0.3. An intended action is executed with probability 1 − p, and each perpendicular action with probability p/2. Wall collisions leave the agent in place. Holding geometry and rewards fixed makes the p=0 condition an exact deterministic control.

## What each planner learns

Every real interaction gives one direct Q-learning update with α=0.2, γ=0.95, ε=0.1, and initial Q=0. Training samples uniformly among tied greedy actions using seeded draws. Evaluation uses the first maximum in up/right/down/left order. NumPy generates the exploration, tie-breaking and slip draws in advance for each interaction. A separate seeded stream chooses planning pairs, so changing planning effort cannot consume future environment draws.

| Method | Simulated update |
|---|---|
| Q-learning | Uses the direct real update alone. |
| Dyna-Q | Samples uniformly from observed state–action pairs with replacement. Replays the latest observed successor and reward. |
| Dyna-Q+ | Initializes all four actions in each newly visited state as zero-reward self-loops and overwrites the executed action with its observation. Adds 0.001√τ to simulated reward, with τ measured since the last real execution, or since time zero for an untried action. |
| PS | Uses last-seen transitions, a deduplicated max-priority queue and predecessor lists. Recomputes absolute Bellman residuals following direct learning, model replacement, and changes in a successor’s maximum Q. Removes superseded predecessor edges. Stops when the queue is empty or the cap is reached. |
| Adaptive | Uses the PS queue. Confidence starts at one on first real observation. Subsequent observations update it by 0.25 × (match − confidence), where match indicates that the cached and actual successor and reward agree. Confidence below 0.75 excludes the pair. Otherwise confidence scales both its residual priority and simulated learning rate. |
| Adaptive+ | Adds synthetic untried actions and a capped simulated bonus min(0.001√τ, 0.05) to Adaptive. During each real step, one cyclic modeled candidate is reconsidered so a growing bonus can re-enter a dormant queue. |
| Count PS | Stores observed successor counts per pair, retains all empirical predecessor edges, and computes the count-weighted expected Bellman target. Only experienced transitions contribute. |
| E4 controls | **PS + bonus** removes reliability gating from Adaptive+ while retaining the same initialization, bonus and aging scan. **Uniform gated** retains the no-bonus confidence and residual rules but proposes uniformly sampled pairs, up to the same cap. **Fixed rank** uses the PS ranking, then spends the remaining budget on uniform backups whenever the queue empties. |

All priority queues use a strict threshold, normally θ=0.001. Tied queue priorities use state–action index order. Because α is below one, a simulated update can leave a residual. The backed-up pair is reconsidered together with affected predecessors. This is a relaxed-backup Dyna implementation of prioritized sweeping with the same direct real update as the other methods. The implemented planners live in `src/kernel.cpp`, with their public Python configuration and bindings in `src/planners.py`.

### Controlled model freeze

In BlockingMaze the probe freezes **all model writes** for the first L interactions after the barrier shift, using L=0, 100, 300 or 600. Existing simulated transitions and predecessor edges persist. Previously unseen pairs wait for an observation after the freeze before entering the model. Real learning, action selection, planning, and confidence updates from comparisons with cached predictions continue throughout. After the freeze the next real visit to a pair can overwrite it. There is no bulk refresh and observations collected during the freeze are not replayed. The planner receives no change notification. This controlled intervention isolates persistent model error from ordinary model discovery.

## Evaluation and uncertainty

- **E1** counts original real goals and actual simulated backups separately. Checkpoints occur every 25 real interactions. Greedy optimality means that the frozen, deterministic evaluation policy reaches the goal in the BFS minimum number of steps. The static frontier uses mean goals and mean planning work at the common 4,000-step endpoint. Goals per 1,000 planning updates is the mean of within-seed ratios and is undefined for Q-learning.
- **E2** starts the discovery clock at the barrier shift. An event occurs on the first real attempted transition whose outcome differs between old and new geometry. On BlockingMaze this may be the closed gate or the opened gate. The event is observable even if the agent had never tried the pair before. A separate field records first passage into an opened gate. Stage 2 ends on the third consecutive post-discovery optimal greedy checkpoint. Every shortest post-change route uses the newly opened gate. A policy can subsequently lose optimality. Conditional times exclude seeds without that event, with denominators shown. The restricted time to discovery or recovery uses the full 3,000-step post-change budget for censored seeds.
- **E3** exactly evaluates the final frozen policy from the start over 400 steps under true slip dynamics. An absorbing-goal matrix power yields both success probability and expected discounted goal reward. The latter distinguishes prompt goal attainment from eventual arrival after wandering. For each last-sample planning backup, the expected disagreement with an independent true outcome is 1 − P(current cached outcome | state, action). The diagnostic sums this quantity over actual backups. Under deterministic motion it counts wrong backups exactly. Under slip it measures predictive disagreement, and individual disagreements can still produce beneficial Q updates. The oracle transition probabilities only score the backups. Count PS has no single replayed outcome and receives no single-sample mismatch score.
- **E4** compares components in all four regimes, then crosses four θ values with four confidence cutoffs at p=0.2. A zero confidence cutoff still weights eligible updates and priorities by confidence. Work counters include applied backups, popped or sampled candidate attempts, and successor terms contributing to applied simulated targets. Queue maintenance also takes work. Logical model pairs and empirical outcome entries describe model size. They do not measure process memory or per-method wall time.
- Main results report pointwise, unadjusted 95% percentile bootstrap intervals from 2,000 seed resamples using RNG seed 46205. All paired contrasts resample complete paired seed differences. Attainment proportions use Wilson score intervals. Conditional stage-time intervals resample the attaining seeds. Cells without an eligible observation are null in JSON. Sensitivity results describe the tested grid and are exploratory. No confirmatory seeds were discarded. The disjoint pilot exercised the entire grid, and the main defaults remained θ=0.001 and minimum confidence 0.75.

## Results from 30 paired seeds

| Experiment | Finding |
|---|---|
| E1, static | Dyna-Q(50) earned 184.53 goals and PS/Adaptive(50) earned 183.07. Adaptive used 23,976.77 planning updates against 200,000. The paired goal difference was −1.47 [−3.90, 0.50]. Static PS and Adaptive were identical for each seed at both caps. Q-learning averaged 7.63 goals. |
| E2, changing barriers | At cap 50, Adaptive+ confirmed a new optimal route in 30/30 seeds in **each** maze (Wilson 95% interval 0.886–1.000). Adaptive confirmed 13/30 on blocking and 0/30 on shortcut. Adaptive+ averaged 6.40 real steps to discover the blocking change and 435.27 more to confirm recovery. On shortcut these means were 444.23 and 113.27. Shortcut post-change goals increased by 68.63 [65.43, 71.87], with 147,184 additional planning updates on average. |
| E3, stochastic model | Raising Dyna-Q from 5 to 50 changed goals by +13.80 [10.77, 17.10] at p=0, −5.03 [−17.17, 4.23] at p=0.1, −14.53 [−24.20, −5.07] at p=0.2, and −8.67 [−13.83, −4.13] at p=0.3. At p=0.2, Adaptive earned 32.37 [19.23, 44.50] more goals than PS and used 52,524 fewer backups on average. Dyna-Q(5) still earned 110.77 goals against Adaptive’s 60.10. Count PS earned 129.40, using 75,111 backups containing 148,400 successor terms and storing 346.83 logical outcome counts on average. |
| E3, forced staleness | At L=600, Adaptive made 225.17 wrong backups during the freeze, compared with 4,888.00 for PS. It made more total backups within that window (21,903.27 versus 5,690.27). The paired post-change goal difference was +0.50 [−19.00, 19.43]. Avoiding modeled errors alone did not establish a recovery advantage. |
| E4, ablation and sensitivity | At p=0.2, uniform proposals with the same confidence and residual gates earned 91.17 goals versus 60.10 for priority proposals. Default Adaptive+, compared with matched PS + bonus, gained 37.70 [29.73, 44.87] goals. At θ=0.05 and cutoff 0, Adaptive earned 99.47 goals with 3,784 backups. At θ=1, all cutoffs yielded zero planning and reproduced Q-learning’s 6.10 goals. On static, the bonus increased planning by 175,367 updates on average and reduced final shortest-route attainment by 30 percentage points [13, 50]. |

The static mean frontier contains Q-learning, PS/Adaptive(5), PS/Adaptive(50), and Adaptive+(50). This is a descriptive frontier of observed means. The uncertainty on paired goal differences matters when selecting among neighboring points. The results cover one grid geometry, one slip mechanism, single-step planning, and one global-freeze intervention.

## Figures and source data

Both the vector PDF and 300-DPI PNG of each figure are in `figures/`. The Python Matplotlib source is `src/plotting.py`.

| Stem | Reading the figure |
|---|---|
| `fig0_topic5_environments` | Blue lines show a BFS-shortest intended-motion path. S and G mark start and goal. The stochastic panel deliberately shares geometry with the static control. |
| `fig1_static_budget_frontier` | A and B show paired-real-checkpoint means against real steps and actual mean cumulative planning work. B’s horizontal bars show planning-work intervals at 1,000-step checkpoints for variable-work methods. C uses Wilson intervals for checkpoint attainment. D shows the final mean frontier and marginal uncertainty on each axis. Open symbols indicate cap 5, filled symbols cap 50, and the cross Q-learning. PS and Adaptive coincide. |
| `fig2_two_stage_recovery` | The vertical dotted line marks each barrier shift. Each row uses Q-learning and cap-50 planners. Stage labels give the numbers of discoveries and confirmations; an absent stage has no estimable conditional latency. The cap-5 results and all Wilson intervals appear in the tables. |
| `fig3_stale_and_stochastic` | Upper panels show original goals, exact expected discounted return, and expected single-sample mismatch. Lower panels show post-change original goals and work inside the controlled freeze. Bands give seed-bootstrap intervals. |
| `fig4_ablations_and_sensitivity` | Each cell gives a seed mean and its 95% bootstrap interval. Planning work is in thousands. Color scales are panel-specific. Blocking and shortcut columns use different real interaction budgets. |

- `src/envs.py`, `src/planners.py`, `src/kernel.cpp` implement the environments and learners. `src/experiments.py` defines the design and metrics, and `src/reporting.py` generates the statistics and tables.
- `results/manifest.json` maps every experiment to its configurations, seeds, budgets, and checkpoints. `results/runs/<key>.json` contains per-seed endpoints and diagnostics. The corresponding NPZ array `curves[seed, checkpoint, metric]` stores cumulative goals, applied planning updates, and an intended-motion shortest-route indicator. For stochastic runs this last indicator describes geometry; evaluate performance using `final_success` and `final_return`.
- `results/summary.json` contains full-precision estimates, intervals, eligible sample sizes and paired comparisons. `results/summary_tables.md` presents all primary conditions, ablations, and the sensitivity grid. `results/execution.json` records tests, runtimes, source hashes, output integrity checks and figure sizes. Pilot equivalents live under `results/pilot/`.
- `paper/main.pdf`, `paper/main.tex`, `paper/references.bib`: seven-page two-column English short paper plus one page of references and appendices A–C.
- `proposal/proposal.pdf`, `proposal/proposal.tex`, `proposal/proposal.md`: one-page project proposal.
- `slides/CS4620J_Topic5_Slides.pptx`, `slides/build_slides.py`, `slides/speaker_notes.md`: 12-minute timed presentation (+ 1 Q&A backup slide) styled with the SJTU template, reproducible build/audit script, and 3-speaker script + Q&A prep.

## Course and algorithm sources

CS4620J *Final Research Project Guide*, Topic 5, p. 3. CS4620J NB4, `cs4620j/envs.py`, classes `ChangingMaze` and `GridWorld`, supplied with the course. CS4620J *Lecture 4 — Planning and Learning*, including the prioritized sweeping slide (p. 30). *Lecture 8 — Model-Based Deep RL*, especially the probabilistic dynamics, learned-model error, and Dyna-style update material (pp. 11, 47, 58). The experiment tests tabular one-step model error; Lecture 8 also discusses properties of longer learned rollouts.

Sutton and Barto, *Reinforcement Learning: An Introduction*, 2nd ed. (2018), Chapter 8 and Examples 8.2–8.3. Moore and Atkeson, “Prioritized Sweeping: Reinforcement Learning with Less Data and Less Time,” *Machine Learning* 13 (1993), pp. 103–130.

