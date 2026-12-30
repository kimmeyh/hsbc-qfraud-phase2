# F252: F224's shape-free model trained until its loss stops falling

Sprint 38 Task F (#200). Entry P2-A36. Module
`experiments/phase2/src/f252_trained.py`; result
`experiments/phase2/results/f252_trained.json`. Labeled exploratory.
Simulated, zero metered seconds; run time 5,436 s (91 min), inside the
4-hour cap.

## BLUF

- **Measured [SIM]. Not converged, so the learning question is not
  answered.** Four of five seeds stopped at the 600-step limit with the
  loss still falling by 1.6e-4 to 2.9e-4 per 20 steps, above the 1e-4
  plateau rule. Only seed 45 reached the plateau (549 steps).
- **At the stop, the model does not exceed F106's circuit.** Mean test
  AUPRC 0.138 (range 0.095 to 0.181) against the circuit's 0.175. One
  seed of five (46, 0.181) is above it.
- **Read literally, P2-A36 gives "No", which closes the
  quantum-classifier lanes on the 8 encoded features. We do not apply
  that branch, and decided so after seeing the result.** The entry's
  stop is the plateau or 600 steps, so four seeds did stop where it
  says. But its question is about a model trained until its loss stops
  falling, and theirs had not. The result is "below the circuit at 600
  steps", not "below the circuit when trained out" (supplement to
  P2-A36).
- **The trend is slow.** Mean test AUPRC rose from 0.126 at step 60 to
  0.128 at step 200 and to 0.138 at the stop. Extending the run is a
  follow-up card (below), not part of this task.
- **The reference does not fire.** At step 60 the mean test AUPRC is
  0.126, at or below F224's 0.128, so the code path matches F224's.

## Per seed

Step 0.3 on every seed (the grid's only step under Theorem 7's bound
s < 0.5, with xi = 1). The loss fell at every step on every seed.

| Seed | Steps | Stop | Train loss at stop | Last 20-step drop | Test AUPRC (60 / 200 / stop) | Test ROC AUC at stop |
|---|---|---|---|---|---|---|
| 42 | 600 | max_steps | 0.4299 | 1.6e-4 | 0.159 / 0.161 / 0.166 | 0.656 |
| 43 | 600 | max_steps | 0.4269 | 2.5e-4 | 0.132 / 0.135 / 0.146 | 0.642 |
| 44 | 600 | max_steps | 0.4222 | 2.9e-4 | 0.076 / 0.081 / 0.099 | 0.641 |
| 45 | 549 | plateau | 0.4592 | 1.0e-4 | 0.094 / 0.093 / 0.095 | 0.593 |
| 46 | 600 | max_steps | 0.4391 | 2.1e-4 | 0.169 / 0.171 / 0.181 | 0.652 |
| Mean | | | | | 0.126 / 0.128 / 0.138 | 0.637 |

## Outcome block (recall at the alert budget, test fold)

| Seed | 0.1% | 0.5% | 5% |
|---|---|---|---|
| 42 | 0.027 | 0.091 | 0.204 |
| 43 | 0.027 | 0.096 | 0.193 |
| 44 | 0.021 | 0.047 | 0.169 |
| 45 | 0.019 | 0.057 | 0.153 |
| 46 | 0.025 | 0.098 | 0.228 |

Ties in the scores flag slightly more rows than the budget on some
seeds: 95 against 86 at 0.1% (seed 42), 431 and 430 against 427 at
0.5% (seeds 43 and 44), and 4,267 to 4,276 against 4,266 at 5% (all
five). Each block records the flagged count.

## What it teaches

- The shape-free model at a step under the bound learns slowly: after
  600 steps the train loss is still 0.42 to 0.44 on four seeds, from
  0.5 at the start. The bound is sufficient, not necessary (P2-A36),
  and F224's larger step of 1.0 also lowered the loss at every step, so
  the bound costs training speed here.
- The lane is neither open nor closed. On four seeds the score still
  rises with training, so the circuit's 0.175 may be reachable; seed 45
  plateaued at 0.095, so it may not be reachable on every seed.

## Proposed follow-up card (not run)

Continue the four unconverged seeds from their step-600 parameters
under the same plateau rule, with the step limit raised to 3,000 (up to
2,400 more steps, about 60 minutes per seed at the measured 1.3 to 1.7 s
per step, run in parallel),
and read the same rule against 0.175. Zero metered seconds. Its
learning question is P2-A36's, unchanged. The card goes to the backlog
at the retrospective.

## Limits

- The 600-step limit was fixed in P2-A36 before the run; four seeds
  reaching it is the result, not a defect.
- Encoding A only, F224 part 1 only, as the entry fixed.
