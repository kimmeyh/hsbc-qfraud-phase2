# F25 Part 1: The Emulator's Integer Mode on Experiment 3

**Card**: F25 part 1 (Sprint 35 Task C, #149) | **Entry**: amendment
P2-A11, result note P2-A12 | **Result**:
`experiments/phase2/results/f25_emulator.json` (generator 25d9533,
clean tree) | **Metered seconds**: 0 | **Label**: exploratory (P2-A10)

## Bottom line

- **Measured.** On all six of F176's IEEE-CIS instances, the integer
  formulation, solved by the emulator, picks learners whose objective is
  worse than greedy's: by 0.009-0.050 at 16 levels per variable, and by
  0.004-0.014 at the level counts that fit Dirac-3's documented 949
  total levels.
- **Measured.** P2-A11's formulation is wrong for the 25-learner
  instances at the only level count that fits the device (6 levels):
  25 learners cannot reach the required weight total, so every sample
  used 29-41 learners and the cut, not the energy, chose the selection.
- **Inferred.** The result cannot say whether the gap comes from the
  formulation (the grid, the resolution, the penalty) or from the
  emulator's search: greedy's selection was not scored on the same
  integer grid.
- **Measured.** The 5% alert budget gives no reading here: in 10 of 24
  scored selections, most test rows tie at the score floor, the tie rule flags
  every row, and recall reads 1.0.
- **What changes.** F218's device block is not sent with P2-A11's
  settings until the team lead decides (Sprint 35 D4). How the outcome
  block reports ties is Sprint 35 D3.

## What was run

- **The problem.** F176's six instances (seeds 42-44; `free`, 60
  learners choose 10; `mid`, 136 choose 25), ridge 2.0, built on fold
  0's evaluation month (April). The integer variables `x_i` in
  {0..U}, weights `x / T` with `T = 8m`, a sum penalty `P = 10`, and
  every coefficient rounded at 200:1.
- **The emulator.** 8 samples, each a randomized integer local search
  on the rounded problem. Each sample's learners (the m largest `x_i`)
  get weights solved again on the real problem.
- **Two level counts.** U = 15 (16 levels, as D10 asked) and the
  largest count that fits 949 levels: U = 14 for `free` (900 levels),
  U = 5 for `mid` (816).
- **The test score.** Every selection, with its weights, scored on the
  next month (May, 86,524 rows, 3.4% fraud), rows that built and chose
  nothing, with the outcome block at 0.5%, 0.1% and 5%.

## Results

### Question 1: is the emulator's search a fair stand-in?

- **Measured.** The best of 8 samples reached the exact integer optimum
  (by enumeration) on 20 of 20 small cases.
- **Inferred.** That check is weak for the instances: its cases have 4
  or 5 variables, random coefficients and no penalty term. On the
  instances the 8 samples spread widely (42/mid at 16 levels: -0.807
  to -0.706, median -0.761), which suggests the search is far from the
  integer optimum at 60 and 136 variables.

### Question 2: what does the integer formulation find?

Gap to greedy's objective (positive is worse), from `methods.*.gap_to_greedy`:

| Instance | Best classical | Emulator, 16 levels | Emulator, fits 949 |
|---|---|---|---|
| 42/free | -0.000018 | +0.00976 | +0.00976 (U 14) |
| 42/mid | -0.000003 | +0.01404 | +0.00534 (U 5) |
| 43/free | -0.000017 | +0.00907 | +0.00874 (U 14) |
| 43/mid | 0 | +0.04505 | +0.01183 (U 5) |
| 44/free | 0 | +0.01399 | +0.01376 (U 14) |
| 44/mid | 0 | +0.04981 | +0.00360 (U 5) |

- **Measured.** Worse than greedy on every instance and level count.
  The emulator's selections share 0-13 learners with greedy's, and
  cluster at high learner indices (cause not shown).
- **Measured.** At 16 levels on `mid`, the selections hold 23, 18 and
  17 learners, fewer than the 25 asked: part of why that arm is worst.
- **Measured.** Fewer levels did not cost objective: U = 5 beat U = 15
  on every `mid` instance, and U = 14 matched or beat U = 15 on `free`.
- **Measured.** "Samples reaching the best" is 1 in every arm, counted
  against the best of the same 8; no sample reaches greedy's value.
- **Inferred.** The best classical answer is a bound, not a proven
  optimum. On three instances it is greedy itself; on 42/free the two
  level counts return the same selection. Those are not separate
  results.

### The design error at 6 levels

`T = 8m = 200` and `U = 5`: 25 learners sum to at most 125, so the sum
penalty pushes every sample to 29-41 learners (Measured), and the cut
to the 25 largest decides the last learners. P2-A11 did not check that
`m U >= T`. On `free` at U = 14, `10 x 14 = 140 >= 80`, so it is not
affected.

### Question 4: does a better objective flag more fraud?

- **Measured.** No usable reading at 5%. In 10 of the 24 scored
  selections `n_flagged` is 86,524 (every row) against a budget of
  4,327: in each, about 96-99% of rows tie at the score floor of
  `clip((w'H + 1)/2, 0, 1)` (exactly 0 in 8 of the 10; in 2, a value
  just above 0 from floating-point error), and the tie rule flags tied
  rows together. (Corrected 2026-11-30, PR #145 review: this line said
  "93-98% of rows score exactly 0"; those lower shares came from
  selections that did not flag every row.)
- **Measured.** At 0.1% and 0.5% the flagged counts also differ by
  method (97-158 against 87; 433-647 against 433), so recalls differ
  partly by how many rows were flagged.
- **Inferred, a signal only.** On 43/mid the emulator's selection has
  the worst objective and the highest 0.1% and 0.5% recall (0.050 and
  0.157, against greedy's 0.027 and 0.126). One month, unequal flag
  counts, no interval.

## What this teaches, and what it changes

- **The formulation must fit the levels before any device call.** The
  sum target has to be reachable by m learners at the chosen U
  (`m U >= T`). F218's settings go to the team lead (D4).
- **The comparison needs greedy on the same grid.** Scoring greedy's
  selection on the integer grid separates the formulation's cost from
  the search's. It is cheap (zero metered).
- **The 5% figure needs a rule for ties.** A score with few distinct
  values cannot meet a 5% budget; the block should say when the budget
  is not met (D3).
- **The emulator is the right place to find these.** All three came out
  at zero metered seconds, before any device seconds were spent (the
  balance is in `experiments/results/allocation_reads.json`).

## Reviews

A fresh-eyes review read the result before this write-up (21
observations, all reflected above; Sprint 35 Phase 5).
