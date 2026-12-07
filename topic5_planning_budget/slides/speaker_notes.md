# Where Should a Planning Budget Go?

CS4620J Final Project · Topic 5 · Fall 2026

The talk runs from 0:00 to 12:00. Bracketed directions are silent. Slide 13 stays in reserve for questions. Each slide also has a short cue in its PowerPoint notes pane.

## Member 1 · Question and testbeds · 0:00–3:30

### Slide 1 · 0:00–0:30 · Where should a planning budget go?

Suppose an agent moves right once and, by chance, slips upward into a better position. It gets one real observation. What happens if it rehearses that same lucky move fifty times? For our project we asked when a planning budget buys useful experience and when it makes a misleading observation more influential. We looked at which transitions the learner replays, how often, and what happens to the goals it actually earns.

### Slide 2 · 0:30–1:25 · Why count planning updates?

Imagine the first time the agent reaches the goal. The final action receives a reward. The action one square earlier can now look better too. In Lecture 4’s Dyna framework, a model lets the learner revisit that earlier decision immediately. Repeating this process can spread useful information down a whole corridor before the next real visit.

Now close a gate on that corridor. A cached transition still says the agent can pass through the wall. Extra rehearsal reinforces the old route until real experience corrects it. Lecture 8 raises a related concern for learned dynamics. This gives us two budgets to report. Each move in the maze uses a real interaction. Each applied simulated update uses planning work. Only real goal arrivals count toward our reward measure.

### Slide 3 · 1:25–2:25 · Research question and hypotheses

We held real interactions fixed and asked which backups were worth spending. Our first prediction concerned efficiency. In a deterministic maze, once the useful value changes have propagated, a priority queue should empty. We expected it to use fewer backups than uniform Dyna-Q while earning similar goals.

Our second prediction concerned a change in geometry. A recency bonus should encourage the agent to check an overlooked shortcut. Once the change is observed, prioritizing affected states should shorten the time until the greedy policy consistently uses the new route.

Our third prediction concerned model error. Replaying each sample more often should help in the deterministic control and lose its advantage under slip. Discounting repeatedly unreliable pairs should also cut wrong replay under a freeze. We exercised all conditions on pilot seeds 1000 through 1004. We then paired methods on thirty fresh seeds, zero through twenty-nine.

### Slide 4 · 2:25–3:30 · Experimental testbeds

[Trace the two rows of the maze figure.] Blue marks a shortest route. In the static control, the left gate gives a sixteen-step path. In BlockingMaze the agent initially uses the right gate. After a thousand moves, that gate closes and the left gate opens. The path grows from ten to sixteen steps. Running into the new wall gives immediate evidence that the map changed.

In ShortcutMaze, we add the right gate after three thousand moves. The old left route still pays, so the agent can keep succeeding without discovering the ten-step shortcut. Both changes leave exactly three thousand real moves to recover.

We also kept the static geometry and introduced random perpendicular slips. Finally, in blocking, we paused model writes after the switch while allowing direct learning to continue. That separates experiencing a change from being able to store it. Member 2 will show how the planners use each observation.

## Member 2 · Mechanism and experiments E1–E3 · 3:30–8:00

### Slide 5 · 3:30–4:45 · Planners and reliability gating

Every agent starts with exactly the same direct Q-learning rule. Dyna-Q then samples previously observed pairs uniformly and replays the last successor and reward. Dyna-Q+ also represents untried actions and adds a simulated reward that grows with time since a real visit.

Prioritized sweeping, or PS, asks which cached transition currently disagrees most with its Q-value. It queues that pair, updates it, and rechecks its predecessors. It stops when the queue empties or reaches its cap.

Our Adaptive planner adds the agreement check on the right. Confidence starts at one. After a revisit it moves one quarter of the distance toward one for a match, or toward zero for a mismatch. Below 0.75 the planner skips the pair. Above or at the cutoff, confidence scales both the priority and the simulated step size. Adaptive+ adds untried actions and caps the recency bonus at 0.05. Count PS provides a different reference. It retains successor counts and uses their frequencies when calculating a target.

### Slide 6 · 4:45–5:45 · Static efficiency frontier

[Point to panel D, at the bottom right.] Every point here gets four thousand real moves. Its horizontal position is how many backups actually ran. At cap fifty, uniform Dyna-Q spends the full two hundred thousand backups. PS and Adaptive stop at about twenty-four thousand. Their confidence stays at one in this exact model, and their results coincide seed by seed.

Look at the vertical positions. Selective replay earns 183.07 goals against 184.53. The paired difference is minus 1.47, with a 95 percent interval from minus 3.90 to plus 0.50. The evidence supports a large work saving at similar observed performance. Adding the bonus keeps almost the entire queue budget busy. Adaptive+ earns a slightly higher mean cumulative reward, yet thirty percentage points fewer runs finish with a shortest greedy route. Those outcomes answer different questions.

### Slide 7 · 5:45–7:00 · Two-stage recovery

We started a clock when the environment changed. Stage one ends on the first real attempt whose outcome differs between the old and new maps. Stage two ends after three consecutive shortest-route checks following that discovery. Checks are twenty-five real steps apart. A conditional time always needs its attainment count.

[Point to the middle column.] In blocking, Adaptive+ discovered the change after only 6.4 moves. Propagation took much longer. After discovery it took 435.3 moves to confirm the route, versus 772.3 for Dyna-Q+. Both confirmed on all thirty seeds.

In shortcut, an agent can keep collecting rewards on the old route. At cap fifty, Dyna-Q, PS and Adaptive each confirmed on zero seeds. Adaptive+ took 444.2 moves on average to discover the changed outcome, then 113.3 to confirm, versus 297.7 for Dyna-Q+ in that second stage. Both plus planners again confirmed all thirty. Compared with its own bonus-free version, Adaptive+ earned 68.63 additional post-change goals and spent roughly 147 thousand extra backups.

### Slide 8 · 7:00–8:00 · Slip and stale models

Now compare Dyna-Q with itself. Going from five to fifty backups adds 13.80 goals with deterministic motion. At twenty percent slip the same change costs 14.53 goals. The planning cap stayed the same across mazes. What changed was how representative a single observation could be.

A rare slip can produce a large residual. Last-sample PS can then give that transition priority as though it were the usual outcome. PS earned 27.73 goals. Adaptive earned 60.10. Count PS kept the alternative successors and reached 129.40.

Freezing an outdated model gives a different picture. Across a six-hundred-step freeze, Adaptive cut wrong backups from 4,888 to 225. The post-change goal difference was only half a goal, with a wide interval spanning zero. Member 3 will separate the effect of the gate from the effect of priority ranking.

## Member 3 · Ablations, interpretation and close · 8:00–12:00

### Slide 9 · 8:00–9:10 · Ablations and failure modes

If the confidence gate helps, do we still need to rank surviving pairs by residual? We kept the confidence and residual rules and replaced the priority proposal with a uniform draw. At twenty percent slip, the uniform version earned 91.17 goals against Adaptive’s 60.10, a paired gain of 31.07. It applied about thirty-nine thousand backups against ninety-three thousand. It still had to sample candidates that failed the gate, so applied backups alone do not establish a wall-clock saving.

[Point to the bottom two heatmaps.] Changing the residual threshold changes which disagreements are worth acting on. At a threshold of 0.05 and a confidence cutoff of zero, Adaptive earned 99.47 goals with only 3,784 backups. A zero cutoff still lets confidence scale the priority and step size. At a threshold of one, all planning stops, and all cutoffs reproduce Q-learning’s 6.10 goals. The sensitivity grid is exploratory. The confirmed default remained 0.001 and 0.75.

### Slide 10 · 9:10–10:15 · Choosing a planning rule

Start with what prevents the next improvement. On the static map, the important information is already stored. Once it has propagated, the queue can empty. That is where we saw the largest savings with similar goals.

On a blocked route, the learner soon discovers trouble and then must update decisions farther from the gate. On a shortcut, the old route is still attractive. Allocating effort to discovery is what gives the queue a useful new transition to propagate.

The last row covers two different model errors. With stochastic motion, collecting several possible outcomes for each pair can make each backup more representative. With a genuinely outdated map, the correct successor may be absent altogether. Gating reduced the number of wrong backups, but it could not write the missing route during the freeze. To decide how much to plan, we need to know which of these situations we face.

### Slide 11 · 10:15–11:10 · Limits and scientific lessons

Our experiment uses one grid family, one perpendicular-slip rule, and one-step tabular updates. There is no learned representation that must generalize to a new state. The freeze deliberately prevents all writes for a known experimental window. It is a way to isolate a mechanism, and its size need not match the delay in a deployed learner.

The connection to Lecture 8 is the decision about how much to trust model-generated data. MBPO starts short model rollouts at real states to limit reliance on predicted trajectories. Here the agent can amplify error even with one-step backups because value estimates propagate through repeated replay. A direct follow-up would vary rollout length while holding real interactions fixed, and compare the resulting policy return with measured model error.

### Slide 12 · 11:10–12:00 · Takeaways and reproducibility

We would spend the budget in three different ways. On an exact static map, stop when useful residuals run out. When a shortcut can stay hidden, pay for real discovery and then propagate what changed. When actions genuinely have several outcomes, use their observed frequencies.

The project-root command on screen reproduces the thirty-seed suite. The recorded run took 19.07 seconds on eight CPU workers, including tests, analysis and figures. A one-worker run uses the same command with the worker count set to one.

Our proposed division assigns the testbeds and evaluation to Member 1, the planning kernel and runs to Member 2, and the paired analysis, figures and presentation to Member 3. Thank you. We welcome questions.

## Slide 13 · Untimed Q&A backup

Use the pilot row for disjoint-seed questions and the final table for hyperparameters, censoring, exact slip evaluation and verification. Figures and headline results use main seeds 0–29. The five-seed pilot values appear only in the backup.

### 1. Why does single-sample prioritized sweeping collapse under slip?

A rare successor can create a large Bellman residual. The last-sample model temporarily assigns that successor all the probability, and priority replay can spread its value through predecessors. At 20% slip, PS earned 27.73 goals. Count PS averaged over observed successors and earned 129.40. That comparison supports the outlier explanation.

### 2. Why did uniform gated replay beat priority replay?

Both planners used the same gate. Uniform proposals gave each observed pair a chance without deliberately selecting the largest residual, which can follow a rare slip. Uniform gained 31.07 goals, with a paired 95% interval of 18.53 to 44.30. It applied fewer backups, although rejected proposals still cost work.

### 3. Why did cutting wrong backups by more than 21-fold gain only half a goal?

During the 600-step freeze, Adaptive could reject a contradicted transition, but the model could not store its replacement. It even made more total backups during that window. The paired post-change advantage was +0.50 goals, with a 95% interval from −19.00 to +19.43. Correctly withholding an update cannot teach an unseen route.

### 4. What did Count PS buy, and what did it cost?

Count PS backed up an empirical expectation over successors. At 20% slip it earned 129.40 goals while storing about 347 outcome entries. Its 75,111 backups used roughly 148,400 successor terms. Thus one counted backup can involve several terms. We measured logical work and storage rather than per-method time or bytes.

### 5. Why can the bonus hurt final shortest-route attainment on the static maze?

Time since the last real visit increases an action’s simulated reward, even with a fully predictable map. That can keep alternative actions competitive. Adaptive+ used 199,344 backups and finished on a shortest route in 20 of 30 seeds, versus 29 of 30 for Adaptive. Cumulative training goals and the final greedy route measure different effects.

### 6. How does one-step tabular Dyna relate to Lecture 8 and MBPO?

Both ask how much synthetic experience a learner should trust. MBPO limits the length of learned-model rollouts starting from real states. Our tabular results isolate another way error can spread. Even at one step, increasing the number of replays per observation reversed Dyna-Q’s goal advantage at 20% slip.

### 7. Did you cherry-pick a seed or a threshold, and how did you handle failures?

Pilot seeds 1000–1004 exercised the full grid. All main configurations used all thirty fresh seeds. We report paired whole-seed intervals and label the sensitivity grid exploratory. For recovery, conditional times include attaining seeds only. We also report attainment and a restricted time that assigns unrecovered seeds the full 3,000-step window.
