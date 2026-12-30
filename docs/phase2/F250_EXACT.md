# F250: an exact solve of the selection form, and the ULB selection at matched wall time

Sprint 38 Task E (#199). Entry P2-A34 and its supplements. Module
`experiments/phase2/src/f250_exact.py`; result
`experiments/phase2/results/f250_exact.json`. Labeled exploratory.
Simulated, zero metered seconds. Part A 875 s, Part B 3,423 s.

## BLUF

- **Measured [SIM]. No certified gap remains, so a device has nothing
  to close.** SCIP proves the optimum on all six of F240's IEEE-CIS
  instances (gaps under 1e-6) and on all ten ULB problems (gaps under
  1e-8). F240's heuristics had already found the optimum on all six, and
  on ULB every solver reaches the same energy, -0.92. By P2-A34, the
  device lane on selection stays closed.
- **On ULB the energy does not say which selection predicts well.** All
  solvers tie on energy, but SCIP's optimal selection scores mean test
  AUPRC 0.473 against annealing's 0.772, and is lower on every seed.
  The problem has many equal optima, and SCIP returns an arbitrary
  one: on all ten seeds, the last 25 learners in the list.
- **No solver predicts better than annealing.** At exactly the 0.5%
  budget, mean recall is 0.820 for annealing, 0.816 for swap descent,
  0.793 for the emulator's integer mode and 0.589 for SCIP.
- **What it changes**: for this pool, a better solver cannot help. The
  objective itself is flat, so the open lever is an objective that
  separates the learners, not a device or a longer search.

## Part A: F240's six instances (IEEE-CIS)

| Instance | n | m | Certified gap | Solve s | SCIP below F240 by |
|---|---|---|---|---|---|
| 42 free | 60 | 10 | 8.6e-8 | 0 | 0 |
| 42 mid | 136 | 25 | 8.2e-7 | 1 | 0 |
| 43 free | 60 | 10 | 6.3e-7 | 0 | 0 |
| 43 mid | 136 | 25 | 1.9e-7 | 2 | 0 |
| 44 free | 60 | 10 | 8.0e-9 | 0 | 0 |
| 44 mid | 136 | 25 | 9.1e-8 | 3 | 0 |

The reference (SCIP must close 42 mid, 43 mid and 44 free) holds with
the convex form. It did not hold with the first form, which was stopped
and replaced (supplement to P2-A34).

## Part B: F204's ten ULB problems (833 learners, m = 25, seeds 42-51)

Recall at exactly each budget, the group tied at the cutoff broken at
random. The difference is to annealing, with a 95% t interval.

| Solver | Mean test AUPRC | Recall 0.1% | Recall 0.5% | Recall 5% | 0.5% minus annealing |
|---|---|---|---|---|---|
| Annealing | 0.772 | 0.573 | 0.820 | 0.841 | |
| Swap descent | 0.769 | 0.571 | 0.816 | 0.837 | -0.004 (-0.009 to 0.000) |
| Emulator, integer mode | 0.716 | 0.557 | 0.793 | 0.832 | -0.027 (-0.044 to -0.011) |
| SCIP, cold and warm | 0.473 | 0.442 | 0.589 | 0.725 | -0.231 (-0.274 to -0.189) |

**The entry's own reading** (recall at the stored 0.5% cutoff, minus
annealing's) gives -0.004, -0.026 and -0.228 in the same order. It is
not a fair comparison: a vote of 25 learners ties many rows, and the
stored cutoff flags every tied row, about 950 for annealing and 350 for
SCIP against a budget of 284. The tie-aware reading was chosen after
the stored recalls were seen (supplement to P2-A34). Both give the same
order.

## Limits

- SCIP closed each ULB problem in seconds, so the 60 s wall limit never
  bound it, and its warm start changed nothing.
- **The emulator's integer mode did not receive this problem.** The
  run's log warns that after its 200:1 rounding the data kept correlation
  0.000 with its unrounded values and one distinct coefficient was left
  (the result file does not store this). Its selections come from a
  problem with no information in it beyond the count of 25. Its
  energy is still -0.92 because every selection is within about 1e-4 of
  that. Its row says nothing about a device.
- One pool per dataset. The flat landscape is a property of this ULB
  pool, whose learners agree on almost every training row.
- The commit named in the result file is the one that added the tie-aware
  recall. The run that solved both parts was earlier, and the file does
  not name its commit (PR 194 review). No stored row was changed.
