# F240: a non-convex selection form, checked before any device time

Sprint 37 Task C (#176). Entry P2-A19 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed before the
module and the run. Result: `experiments/phase2/results/f240_nonconvex.json`.
Labeled exploratory. Zero metered seconds; run time 743 s, under the
20-minute cap. Instances: Experiment 3's six (seeds 42-44, free n=60
m=10 and mid n=136 m=25, lam 2.0), the same six F218 sent to Dirac-3S.

## BLUF

- **Part 1, measured [SIM] from F218's stored device output.** The
  convex form F218 sent is strongly convex: the smallest eigenvalue of J
  is 2.000 on every instance (lam = 2.0). Every device sample lies within
  **0.00037** per weight of the unrounded optimum, closer than to the
  optimum of the rounded problem (0.0023 to 0.0025), and far inside the
  rounding step (0.015). The samples are stored to 7 decimals, so 1e-7 is the serialization
  precision, not a measured device resolution (Unverified). The
  device's reading equals the convex optimum's reading on **6 of 6**
  instances. These replace F218's Unverified figures.
- **Part 2, measured [SIM].** The equal-weight cardinality form (binary
  x, exactly m learners) is non-convex on **3 of 6** instances (2 or 3
  local minima under 1-swap moves from 100 starts; a multimodality
  heuristic that counts distinct supports, so equal-energy ties count
  separately: on 42 free two of the three have the same energy). On those 3, P2-A19's rule is met: the
  best energy found is below greedy's and the rounded relaxation's by
  more than 1e-6.
- **But the gap is small, and classical methods close it.** On those 3
  the best beats greedy by 1.7e-6 to 6.1e-5 in an energy near -0.70 or
  -0.82 (44 free, which does not meet the rule, has the largest greedy
  gap, 6.4e-5). The best is reached in seconds, but not by every method:
  on 42 free and 43 free annealing reaches it and swap descent from
  greedy stays at greedy's energy; on 44 mid only annealing seed 0 and
  swap descent reach it, and 44 mid clears the 1e-6 margin by 0.7e-6
  with the same recall (Corrected 2026-12-11, Sprint 37 review). The fraud value of the difference is up to +0.017
  recall at 0.5% (seed 43 free: 0.189 against greedy's 0.172), and 0
  elsewhere.
- **Not known.** Whether the best found is the global optimum: the
  relaxation bound sits 0.05 to 0.16 below it, too loose to say.
- **Decision D8** asks what follows: an exact check first (zero
  metered), or a device card now.

## Part 1: F218's figures, recomputed

| Seed | Instance | Smallest eigenvalue of J | Largest distance, unrounded optimum | Largest distance, rounded optimum | Reading matches |
|---|---|---|---|---|---|
| 42 | free | 2.000041 | 0.00037 | 0.00243 | Yes |
| 42 | mid | 2.000000 | 0.00000 | 0.00237 | Yes |
| 43 | free | 2.000125 | 0.00037 | 0.00235 | Yes |
| 43 | mid | 2.000038 | 0.00000 | 0.00243 | Yes |
| 44 | free | 2.000189 | 0.00037 | 0.00230 | Yes |
| 44 | mid | 2.000089 | 0.00019 | 0.00252 | Yes |

Reading: the device returned the convex problem's own optimum, at a
resolution finer than the rounding step this repository assumed. On a
strongly convex form a device can only match the classical optimum; it
cannot beat it. That is why F240 looked for a non-convex form.

## Part 2: the cardinality form

| Seed | Instance | Local minima | Best by | Best minus greedy | Best minus rounded relaxation | Best minus bound | Rule met |
|---|---|---|---|---|---|---|---|
| 42 | free | 3 | annealing | -6.1e-5 | -9.5e-5 | 0.154 | Yes |
| 42 | mid | 1 | greedy | 0 | -4.2e-4 | 0.054 | No |
| 43 | free | 2 | annealing | -1.9e-5 | -1.0e-3 | 0.157 | Yes |
| 43 | mid | 1 | greedy | 0 | -6.9e-4 | 0.055 | No |
| 44 | free | 1 | swap descent | -6.4e-5 | -1.7e-4 | 0.157 | No (one local minimum found) |
| 44 | mid | 2 | swap descent | -1.7e-6 | -1.0e-3 | 0.055 | Yes |

Recall at the 0.5% budget on the next month (month 5), best against
greedy: 42 free 0.143 against 0.137; 43 free 0.189 against 0.172; 44
mid 0.127 against 0.127. On the convex instances the rounded relaxation
scores at or above the best energy's selection (for example 43 mid,
0.138 against 0.126): a lower energy does not always mean more fraud
caught.

## What this teaches

- The convex form gives a device nothing to win. F218's device matched
  its optimum exactly.
- The cardinality form is non-convex on half the instances, but the
  landscape is shallow: a few local minima within 1e-4 of each other,
  all found by cheap classical search.
- A device result could only matter if the classical best is not the
  global optimum. An exact solve of the cardinality form (a mixed-integer
  quadratic program; SCIP is already in the lock) answers that at zero
  metered cost.

## Limits

- 100 random starts count local minima; more starts could find more.
- Three annealing seeds of 20,000 steps; the bound is the continuous
  relaxation, which is loose here.
- Six instances from one dataset and one month.

## Decision (team lead, 2026-12-12)

Sprint 37 D8 was answered option 3: no exact-solve card and no device card. The device lane on this selection closes with this write-up. Whether the best found is the global optimum stays unknown.
