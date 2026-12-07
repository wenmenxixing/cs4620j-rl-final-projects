# When Helpful Priors Turn Misleading

**CS4620J: Reinforcement Learning · Fall 2026**  
12-minute presentation and three-minute Q&A.

## Running order

| Presenter | Slides | Clock | Handoff |
|---|---|---|---|
| Member 1 | 1–4 | 0:00–3:30 | At the maze diagram, hand the wall-collision example to Member 2. |
| Member 2 | 5–8 | 3:30–8:00 | At the changing-maze results, hand the mechanism test to Member 3. |
| Member 3 | 9–12 | 8:00–12:00 | Finish on the reproduction command. Keep slide 13 in reserve. |

Allow time to point at the named panel or trace the route. Words in italics are presenter cues. Timings include those pauses.

## Member 1 · Question and experimental design

### 1 · Title · 0:00–0:35

Imagine the goal is on the other side of a wall. The shortest route begins by taking several steps away from it. If we reward a learner for being near the goal, how much of its training budget might it spend at that wall? We studied that question in a setting where we know exactly which path is optimal and can count every collision. Our measure of success is how many times the agent actually reaches the goal while it learns.

### 2 · Motivation · 0:35–1:30

The original task pays one on entering the goal and zero everywhere else. Until the first success, an agent sees the same task reward for entering a useful corridor as for walking into a wall. Distance feedback gives our Lecture 3 TD learner something to update immediately. Potential-based shaping has a particularly attractive property. With the proper terminal treatment, it preserves the optimal policy of the discounted task.

But we have a deadline. Each collision still uses one of our training steps, and the shaping signal affects which action the learner tries next. Lecture 4 adds another complication. If a familiar route closes, the learner brings its old action values to the new layout. We measure original goals during training and evaluate the frozen greedy route separately.

### 3 · Hypotheses · 1:30–2:25

Our first prediction concerned geometry. Holding the weight fixed, we expected a sufficiently deep detour to turn a benefit into a loss. The comparison is the difference in original goals between fixed shaping and sparse control on the same seeds. A smaller positive difference still counts as a benefit.

Our second prediction was that weakening the prior during a long stretch without a goal would help the agent earn more goals at a high initial weight and discover a replacement gate more often. Our third prediction starts where that protection can go wrong. If a shortcut opens and distance becomes useful again, restoring some weight after a success should increase both the goal count and stable use of the new route. We test all three predictions on paired seeds and count only original task rewards.

### 4 · Testbeds · 2:25–3:30

*Trace the top row from left to right. Point to S, the orange pocket and the initial westward segment in the last maze.* Each static maze has the same number of walkable cells, the same two-cell blind branch and a unique twenty-step solution. At depth eight, the correct route starts with eight steps west, all of which increase Manhattan distance. Each learner gets ten thousand interactions. That gives us a controlled way to vary how often a good move looks bad to the heuristic.

*Point to the before-and-after pairs below.* BlockingMaze closes the old gate after one thousand steps. ShortcutMaze opens a shorter route after three thousand, and a learner can still earn goals on its familiar route. That distinction will matter when we interpret recovery. **Member 2, what happens to one action value when the learner first hits a wall?**

## Member 2 · Mechanism, safeguard and main results

### 5 · Wall collisions · 3:30–4:40

Consider a fresh state where every action has value Q-zero. A collision leaves the state and its Manhattan distance unchanged. The potential is negative distance divided by the maximum distance, so discounting the successor potential leaves a positive shaping term even for standing still. Subtract the current action value from the bootstrapped target and the TD error is one minus gamma times the bracket shown here. The actual Q update multiplies that error by alpha. When weighted normalized distance exceeds Q-zero, the first collision increases the estimated value of the wall action.

Dense shaping has a different failure. Beside the goal on the deep maze at weight two, the dense bonus pays 0.095 on every wall bump. Discount that repeated payment at 0.95 and the return is 1.90. Entering the goal ends the episode at 1.10 including the bonus. This example gives a concrete action preference under the shaped objective.

### 6 · Strict dynamic PBRS · 4:40–5:50

Our safeguard starts with a simple trigger. After a full window of 250 steps with no goal, halve the guidance. Another uninterrupted window causes another reduction. A timeout preserves the counter and a goal clears it. The optional recovery rule restores five percent of the gap to the starting weight after each goal.

*Point to the two beta subscripts.* The successor uses the weight that will apply at the next step. Multiply the next shaping term by gamma, and its negative current-state term cancels this positive successor term. Across a whole episode we keep just the two endpoints. The terminal potential is zero at a goal. A time limit leaves a real successor state, so our diagnostic retains that boundary term. Naive decay uses the old weight twice. The two rules can produce similar behavior even though only the strict expression guarantees this identity on every trajectory.

### 7 · Static results · 5:50–6:55

*Point to the figure’s bottom row. Each column is one shaping weight. Zero is the sparse baseline.* At a weight of one half, fixed shaping adds about 119 goals on the aligned maze. Its advantage drops to about 18 on the deepest maze. The decrease happens at every depth increment in that column. That is evidence that geometry matters.

At weight 0.75, fixed shaping earns fewer goals than sparse learning at every depth. We can bracket a reversal between two tested weights. H1 predicted a reversal across depths at a fixed weight, which never happened. Now look at the deep detour at weight one. Fixed shaping earns 0.33 goals in ten thousand steps. The same initial weight with strict adaptive decay earns 319.60. That comparison supports the static part of H2.

### 8 · Changing-maze results · 6:55–8:00

*Read the Blocking column of the table.* Fixed shaping obtains 0.37 goals after the gate moves. Strict gets 13.53 and finds the replacement gate on all thirty seeds. Yet sparse earns 67.87 goals, and none of the strict runs establishes stable shortest-route use. Lowering beta changes future rewards immediately. The old route’s Q-values remain in the table until new experience updates them. A Q-reset ablation would help isolate that explanation.

*Move to the Shortcut column.* Fixed earns 336.50 post-change goals and irreversible strict decay earns 267.97. A learner can still score on the old route, so the figure separately measures stable use of the new gate. **Member 3, what changed in the rescued learners’ trajectories?**

## Member 3 · Diagnostics, limits and conclusion

### 9 · Spatial diagnostics and ablation · 8:00–9:05

*Point to the top-left pair of maps, then to the residual panel.* The shading pools training visits over all seeds. The overlaid paths illustrate just seed zero. On the deep detour, the fixed learner spends over three thousand visits in the two-cell pocket. Strict decay reduces that to about seven hundred forty-two. Now compare two learners that both weaken a misleading potential. Strict averages 319.60 goals and naive decay 320.30. Fixed averages only 0.33.

The paired interval for strict minus naive runs from −2.77 to +1.20 goals. Both rules weaken the prior and rescue learning here. The strict residual is at roundoff, while the naive residual averages roughly 2.4 times ten to the minus seven. The default window matches the episode cap, so a weight change at the end of a timeout is heavily discounted. The strict formula guarantees cancellation for the same interaction budget.

### 10 · TD targets and safeguard stress tests · 9:05–10:15

*Point to the deep-detour panel in the top middle, then to the aligned-maze heatmap below on the left.* The deep-detour rescue survives changing the TD target. All three strict learners average over three hundred goals. Their relative ranking depends on the maze.

Now consider an aligned maze where the initial weight of one half is helpful. A 25-step trigger reduces the weight an average of 8.60 times before the first goal, compared with 0.33 times under the default window. The short-window run earns about 122 fewer goals. Absence of success early in training can be a poor signal of harmful advice.

*Point to the bottom row.* On ShortcutMaze, restoring some guidance after a goal adds 73.50 post-change goals on average. Every paired seed improves, and all thirty reach stable greedy use of the shorter route. This is a setting where an irreversible reduction discards information that becomes helpful later.

### 11 · Limits · 10:15–11:10

Three features of this experiment bound what we can conclude. First, on these cardinal grids, fixing the path length at twenty means start-to-goal distance equals twenty minus twice the detour depth. We vary depth and starting potential together. Second, blocking changes the world without erasing the action values. We measured the loss after the switch, but a separate intervention would be needed to assign a share of that loss to stale values.

Third, initialization mattered enough to change which methods found goals during the pilot. We kept the same initialization across methods in the full run. The five seeds that informed our design are also in the thirty-seed sweep, so this is exploratory evidence. A learned representation or replay buffer could change the outcome.

### 12 · Takeaways and reproduction · 11:10–12:00

For these learners the finite budget changes the practical question. Even with a preserved optimal policy, the weight determines whether distance feedback pays for itself during training. A stagnation trigger recovered much of the loss on the deep detour. The same trigger removed useful guidance too soon on the aligned maze, and lowering a weight left the learner’s old action values in place after blocking.

The command on screen runs all seven mazes with thirty paired seeds from the project root. The recorded single-process run took 35.54 seconds in total. The proposal assigned the maze and path checks to Member 1, the schedules and TD experiments to Member 2, and the seed-level analysis and figures to Member 3. Each reported comparison can be traced back to the raw runs. **Thank you. We welcome your questions.**

### 13 · Backup only

Leave slide 12 visible at the end of the talk. Advance to slide 13 if asked about initialization, hyperparameters or greedy evaluation. The pilot table reports **five-seed** means per 10,000 steps on the aligned maze at weight 1. In the final runs the three-checkpoint event occurs at the third successful check. An unreached event contributes the full observation window to restricted waiting time. Read the attainment fraction alongside that time.

## Three-minute Q&A

Each answer fits approximately 20 seconds. The presenters below take the first response. Use the remaining time for the question itself or a follow-up.

1. **Why initialize at 0.5 instead of zero?** *Member 1, slide 13.* At zero, the five-seed aligned pilot gave sparse 12.6 goals, fixed zero and strict 0.2. At 0.5 the same methods gave 304.8, 5.4 and 340.8. A common positive start made discovery feasible for more learners. The difference is large enough that we report initialization as a condition of the finding.

2. **Why didn’t increasing depth alone flip the sign?** *Member 1, slide 7.* At weight 0.5 the gain falls from 119.17 to 18.40 goals, so depth clearly affects its magnitude. The deepest tested detour still has a positive gain. Weight 0.75 loses at every tested depth. Depth also changes starting distance on these equal-length paths. We cannot infer an untested critical depth.

3. **Why did sparse beat adaptive shaping after blocking?** *Member 2, slide 8.* Sparse earned 67.87 post-change goals versus 13.53 for strict. A decay reduces future bonuses, but action values learned at the old gate survive. That could slow relearning. A matched comparison that resets or remaps values at the switch would test how much of the gap comes from stale values.

4. **Why did naive decay score as well as strict shaping?** *Member 3, slide 9.* Both weaken guidance once the learner stalls. At the default static window, a reduction lands at the end of a timeout, where the discount factor is gamma to the 249th power. Goal counts are nearly identical here. The residual still separates the rules, and only the strict formula guarantees endpoint cancellation.

5. **What does this add to Ng et al. and Devlin & Kudenko?** *Member 2, slide 6.* Ng and colleagues established fixed potential differences. Devlin and Kudenko gave the time-indexed construction. We use those results. Our contribution is the goal-free trigger and its finite-budget evaluation across controlled detours and switching layouts, including cases where it helps, costs goals or benefits from recovery.

6. **Would you expect this result with DQN or another function approximator?** *Member 3, slide 11.* Endpoint cancellation still follows if each stored transition uses its actual consecutive potentials. The empirical ranking is open. Shared parameters couple states, and replay can mix transitions generated under different weights. A direct test would log both weights, match environment budgets and compare original goals across paired runs.

7. **Why did recovery work on ShortcutMaze?** *Member 3, slide 10.* Training can still reach the old goal after the shortcut opens. Success therefore supplies a signal to restore guidance even before the learner uses the new route consistently. With recovery, stable shortcut use rose from 23 of 30 seeds to 30 of 30. The measured mean gain was 73.50 post-change goals.

## Sources for presenters

- Motivation and potential differences on slides 2, 5 and 6 draw on [Ng, Harada & Russell (1999)](https://people.eecs.berkeley.edu/~pabbeel/cs287-fa09/readings/NgHaradaRussell-shaping-ICML1999.pdf) and [Devlin & Kudenko (2012)](https://eprints.whiterose.ac.uk/id/eprint/75121/1/aamas2012.pdf).
- Lecture 3 supplies the TD-control context. Lecture 4 and the course NB4 environments supply the changing mazes, adapted from Sutton & Barto, examples 8.2–8.3. The local design and evaluation definitions are in the [project README](../README.md).
- Figures 0–4 are the project’s own figures. All main numerical comparisons come from the [30-seed summary](../results/summary.json) and [results tables](../results/summary_tables.md). Runtime comes from the [execution record](../results/execution.json).
- The backup uses the [original zero-initialization archive](../pilot/zero_init_raw/d0.npz) and the [second pilot summary](../pilot/results/summary.json).
