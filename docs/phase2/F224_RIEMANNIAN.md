# F224: Riemannian, measurement-free QML on IEEE-CIS, simulated

Sprint 37 Task H (#181), under amendment P2-A22. Module
`experiments/phase2/src/f224_riemannian.py`; result
`experiments/phase2/results/f224_riemannian.json`. **Simulated exactly,
not device evidence.** Zero metered seconds. Labeled exploratory. Run
time 828 s.

## BLUF

- **The shape-free model learned less than F106's circuit.** Mean test
  AUPRC on month 4, seeds 42-46: 0.128 (encoding A) and 0.126 (encoding
  B), against the circuit's 0.175 and logistic regression's 0.129 on the
  same seeds, rows and features (F157). Every one of F157's lanes but
  logistic regression is higher.
- **It is undertrained, so the learning question is not settled.** The
  loss fell at every step on every seed (the paper's monotone claim held
  here), but only from 0.50 to between 0.433 and 0.464 in 60 steps. The
  loss was still falling at the end. **Inferred**: at this step size and
  step count the unitary is close to the identity, so the result says
  "60 Riemannian steps are not enough", not "the 8 features are the
  limit".
- **The second encoding changed nothing**: the RZZ ring moves mean AUPRC
  by 0.002.
- **The compiled step grows fast with the number of steps k** (part 2).
  At k = 1, gates and depth grow about in proportion to the batch size
  (depth 5,029 for 4 rows, 10,037 for 8). At k = 2 the depth is 90,273
  for 4 rows and 340,769 for 8, because each oracle nests the whole
  previous step. The product formula stays accurate (state fidelity to
  the exact update between 0.9977 and 0.99991), and one shot-based pass
  matched the exact label probability within 1.8 standard errors.
  **Inferred**: training this way on a device is limited by depth after
  one or two steps, as the paper's own discussion expects.

## Results, part 1

| Seed | A AUPRC | B AUPRC | Circuit (F157) | LR (F157) | HGB (F157) | A final loss |
|---|---|---|---|---|---|---|
| 42 | 0.1605 | 0.1579 | 0.1921 | 0.1816 | 0.2144 | 0.434775 |
| 43 | 0.1351 | 0.1432 | 0.1653 | 0.1299 | 0.2075 | 0.436955 |
| 44 | 0.0814 | 0.0825 | 0.1969 | 0.1179 | 0.1943 | 0.433255 |
| 45 | 0.0926 | 0.0902 | 0.1716 | 0.1411 | 0.2012 | 0.463576 |
| 46 | 0.1707 | 0.1582 | 0.1487 | 0.0747 | 0.1784 | 0.447151 |

Mean test ROC AUC: 0.630 (A) and 0.627 (B). The step size chosen by
the entry's rule (seed 42, encoding A, the largest of 1, 0.3, 0.1 and
0.03 that lowers the loss on each of the first 5 steps) was 1.0, the
largest in the grid. Recall at the 0.5% alert budget is in each row's
outcome block.

## Results, part 2

| Batch | k | Gates | CX | Depth | Fidelity to exact |
|---|---|---|---|---|---|
| 4 | 1 | 7,073 | 2,592 | 5,029 | 0.99892 |
| 4 | 2 | 126,877 | 46,656 | 90,273 | 0.99774 |
| 8 | 1 | 14,105 | 5,184 | 10,037 | 0.99991 |
| 8 | 2 | 478,717 | 176,256 | 340,769 | 0.99979 |

Basis cx, rz, sx, x after Qiskit level 1. Shot pass (batch 4, k = 1,
8,192 shots on Aer): label-1 probability 0.4291 against the exact
0.4194.

## Departures from the entry and notes

- **The sign.** The first draft of the module used the opposite
  commutator order from the entry. The finite-difference test
  (`test_the_gradient_matches_a_finite_difference`, with a red proof)
  caught it before any run, and the module uses the entry's order.
- **The step in part 2 is larger than in part 1.** Part 1's weights
  c_i are about 1/590 for a positive row and 1/12,000 for a negative
  one; a batch of 4 balanced rows has c_i = 1/4. With s = 1.0 each
  factor's angle a = sqrt(s c_i) is 0.5 for 4 rows and 0.35 for 8, so
  part 2 tests the product formula at angles far larger than training
  used. The fidelities above are therefore a hard case, not a typical
  one.
- The step size was chosen once (seed 42, encoding A) and used for
  every seed and both encodings, as the entry fixed.

## What this changes

- No further quantum-classifier lane on these 8 encoded features is
  justified by this result. A longer run (more steps, or a step size
  above the grid) is the one open question; it is cheap (simulation,
  about 3 minutes per seed at 60 steps) and is a candidate card, not
  part of this one.
