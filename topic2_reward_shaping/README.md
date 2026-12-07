# Finite-budget reward shaping in tabular mazes

This CS4620J Topic 2 project tests how detour geometry, shaping strength and a moving barrier affect learning of a sparse goal reward. All performance comparisons use the original task reward. Each real interaction consumes one unit of budget, including collisions with walls. Greedy evaluations use a frozen layout and consume no training steps.

## Reproduce

Run these PowerShell commands from `D:\temp\course\CS462\final_project`. The tested environment uses Python 3.12.7, NumPy and Matplotlib. The default is one CPU process. `--jobs N` can distribute the seven mazes across processes on systems that allow multiprocessing.

```powershell
$python = '..\tmp\nb3_venv\Scripts\python.exe'
& $python -m unittest discover -s tests -v
& $python -m src.envs
& $python run_all.py --pilot
& $python run_all.py --seeds 30
& $python run_all.py --plot-only
```

The pilot writes to `pilot/`. The full run writes to `results/` and `figures/`. Plot-only reads the saved summary and raw archives. `results/execution.json` records measured CPU-run wall time and library versions. Each condition uses seeds 0–29, with identical random draws across methods for each seed. Sharing an experimental arm across suites or repeating the sparse reference across weights adds no independent evidence.

## Design and measurement

| Suite | Comparison | Main outcome |
|---|---|---|
| E1 | 5 detours × 5 weights × 6 shaping rules | Original goals in 10,000 steps and time to three consecutive optimal greedy checkpoints |
| E2 | NB4 blocking and shortcut mazes × 6 shaping rules | Original goals, first new-route training success, and stable optimal greedy recovery |
| E3 | Matched dynamic ablations, spatial diagnostics and 3 TD target rules | Trap visits, discounted residual, cumulative goals and trajectories |
| E4 | 3 stagnation windows × 3 reduction factors at 2 initial weights. Shortcut with and without recovery | Premature decay and re-enabling guidance |

The 11×11 static mazes each contain 23 walkable cells, an identical two-cell blind branch and a unique 20-step solution. A depth of 8 requires eight initial steps west, each of which increases distance to the goal. At fixed optimal length, the identity `L* = Manhattan(S,G) + 2d` forces start–goal distance to vary. In the changing mazes the old layout governs the first 1,000 or 3,000 transitions. The next transition uses the new wall. A reset preserves that global clock. The interaction budgets are 5,000 for blocking and 7,000 for shortcut.

The six shaping rules share a normalized negative Manhattan potential. The default adaptive schedule halves the weight after each 250 consecutive goal-free steps, down to a floor of zero. Truncation leaves the stagnation counter running. Success clears it. Optional recovery raises the weight by 5% of the distance to its original value after each goal. Blind decay halves every 250 interactions. Strict dynamic PBRS uses the new weight in its successor term. Naive adaptive PBRS applies the current weight to both terms. Their schedules agree on a common trajectory, while different training trajectories can create different realized schedules.

Q-learning, SARSA and Expected SARSA use α = 0.2, γ = 0.95, ε = 0.1 and identical Q initialization of 0.5. SARSA carries its sampled successor action into the following step. Time-limit transitions bootstrap from the final physical state. The cap is 250 static or 400 changing-maze steps. For each seed, greedy ties have a fixed state-specific choice. A repeated state proves a cycle. Successful greedy path length is conditional on reaching G, with its denominator and success fraction both available.

Measurements of waiting time include every seed. Failure to reach an event contributes the full observation budget to the restricted time. The companion attainment rate gives the fraction that actually reached the event. On ShortcutMaze an original goal may use either route. The gate-specific outcome requires a full post-change episode whose last northbound crossing used the new gate. The stable gate endpoint requires three successive shortest-path greedy checks using the new route.

## Pilot decisions and limits

The first five-seed pilot used zero-initialized Q values. On the aligned maze at β = 1 it yielded 0.0 mean fixed-PBRS goals, 0.2 strict-adaptive goals and 12.6 sparse goals per 10,000 interactions. The original raw archives are in `pilot/zero_init_raw/`. The second pilot tested the same initial value of 0.5 for every state-action pair and method. It yielded 5.4, 340.8 and 304.8 goals, respectively. Initialization materially affects this finite-budget problem. For a fresh wall self-loop, fixed PBRS initially adds a TD increment proportional to `(1 − γ)(β D/d_max − Q_initial)`. Even collisions can become favored when this quantity is positive.

The five-seed comparison indicated a reversal between weights 0.5 and 1.0. The final grid retains both and adds 0.75. The stress suite includes 0.5 to test premature decay when the fixed potential is beneficial. On the deep detour, the tiny dense bonus (β = 0.01) yielded 304.2 pilot goals versus 304.0 sparse. The β = 1 dense arm earned zero goals. At β = 2, holding against a wall beside G earns a discounted 1.90 versus 1.10 for immediate completion. This analytic comparison establishes that the dense reward can change the preferred action. A failure to reach the goal at smaller weights is only finite-budget evidence.

The full seed set includes the pilot seeds. The sweep is exploratory. Geometry, initialization, budget and hyperparameters define the scope of the conclusions. The final tables report all arms, including ties, censored runs and unfavorable comparisons. A near-zero telescoping residual verifies the shaping algebra. Tabular control on physical states alone does not condition its value estimate on the adaptive schedule's history, and reducing the shaping weight preserves previously learned Q values.

## Files and provenance

| Path | Contents |
|---|---|
| `src/envs.py`, `src/shaping.py`, `src/agents.py` | Layouts and BFS, shaping rules and schedules, batched independent tabular learners |
| `src/experiments.py`, `src/reporting.py`, `src/plotting.py` | Condition definitions, seed-level statistics and figures |
| `results/raw/<maze>.json` and `.npz` | Ordered arm definitions and raw observations. Main metrics use [arm, seed]. Checkpoint series add a time axis. Visits use [layout phase, arm, seed, state]. |
| `results/summary.json` and `summary_tables.md` | Means, sample SDs, pointwise 95% intervals, paired differences and win/tie/loss counts, with an E1–E4 results digest |
| `figures/fig0_*` through `fig4_*` | Vector PDFs and 300-DPI PNGs for layouts, static boundary, changing mazes, mechanisms, and the algorithm/stress comparison |
| `tests/test_sanity.py` | Geometry, schedule mathematics, terminal and truncation behavior, dense incentives, batching and bookkeeping |
| `paper/main.pdf`, `main.tex`, `references.bib` | Seven-page two-column English short paper (plus references and appendices A–C) |
| `proposal/proposal.pdf`, `proposal.tex`, `proposal.md` | One-page project proposal covering RQ, hypotheses, baselines, compute budget, and team split |
| `slides/CS4620J_Final_Project_Slides.pptx`, `build_slides.py`, `speaker_notes.md` | 12-minute timed presentation (+ 1 Q&A backup slide) styled with the SJTU template, reproducible builder, and 3-speaker script + Q&A prep |

Figure 0 uses BFS routes. Figure 1 uses all five static archives. Figure 2 uses the two changing-maze archives. Figure 3 pools all seeds for visitation and fixes seed 0 for both trajectory overlays. Its residual panel uses all episodes in the run. Figure 4 uses the E3 and E4 arms. The marker intervals are pointwise. Bootstrap draws resample whole seeds with 2,000 draws at random seed 462. Binary-rate intervals use Wilson's formula.

The grid dynamics and switching layouts adapt the supplied CS4620J NB4 `cs4620j/envs.py` and Sutton & Barto, Examples 8.2–8.3. The TD targets follow the supplied NB2 `td_control`. The potential-difference definitions follow the original fixed and dynamic PBRS papers. [Ng, Harada & Russell (1999)](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf) · [Devlin & Kudenko (2012)](https://eprints.whiterose.ac.uk/id/eprint/75121/1/aamas2012.pdf)
