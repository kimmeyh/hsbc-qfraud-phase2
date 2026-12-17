# F204: the ULB proxy pool on Dirac-3S, with the resolution screen reported

Sprint 37 Task L (#185). Module `experiments/phase2/src/f157_device_lanes.py`
(card F204); result `experiments/phase2/results/f204_device.json`, beside
the proxy lane's exact solve in
`experiments/phase2/results/f166_ulb_algorithms.json`. **Measured [HW]**,
Dirac-3S, 10 calls, 328 metered seconds. Seeds 42-50 ran on 2026-12-12
under a 340 s cap (D11); seed 51 ran on 2026-12-14 under a 390 s cap
(D15, amendment P2-A30). Amendments P2-A24, P2-A29 and P2-A30. Labeled
exploratory.

## BLUF

- **The device reproduces the exact solve on all 10 seeds.** Mean test
  AUPRC of device minus exact: -0.00013 (95% t-interval -0.00019 to
  -0.00007), inside P2-A24's +/-0.005 margin. Each device answer lies
  within 2e-7 per weight of the exact optimum.
- **The resolution screen is too strict for the continuous mode.** Every
  unit failed A31's screen: the off-diagonal spread of J was 0.005 to
  0.014 of the step the screen assumes the device resolves (pass needs
  at least 1). The device still returned the exact optimum. This answers
  P2-A29's second question, and it agrees with F221.
- **Seed 51 changed nothing.** On 9 seeds the interval was -0.00020 to
  -0.00006; with seed 51 (-0.000117) it is -0.00019 to -0.00007.

## Results

| Seed | Screen spread | Weight gap to exact | Exact AUPRC | Device AUPRC | Difference | Recall at 0.5% |
|---|---|---|---|---|---|---|
| 42 | 0.0141 | 2.0e-07 | 0.824489 | 0.824458 | -0.000031 | 0.853 |
| 43 | 0.0070 | 9.9e-08 | 0.782858 | 0.782784 | -0.000074 | 0.800 |
| 44 | 0.0070 | 9.9e-08 | 0.764102 | 0.764110 | +0.000008 | 0.842 |
| 45 | 0.0063 | 9.9e-08 | 0.808864 | 0.808772 | -0.000092 | 0.821 |
| 46 | 0.0063 | 9.9e-08 | 0.770086 | 0.769850 | -0.000235 | 0.863 |
| 47 | 0.0047 | 9.9e-08 | 0.793899 | 0.793703 | -0.000195 | 0.821 |
| 48 | 0.0063 | 9.9e-08 | 0.856703 | 0.856550 | -0.000154 | 0.895 |
| 49 | 0.0078 | 9.9e-08 | 0.797614 | 0.797471 | -0.000143 | 0.811 |
| 50 | 0.0086 | 9.9e-08 | 0.764757 | 0.764481 | -0.000276 | 0.800 |
| 51 | 0.0102 | 9.9e-08 | 0.762093 | 0.761976 | -0.000117 | 0.800 |

Each call cost 31 to 34 metered seconds (the block was quoted at 21 to
31 s per call by `qpu_cost_model.quote`).

## Why seed 51 ran later

The module checks, before each call, that the seconds spent plus a
per-call high figure stay inside the cap. That figure comes from
`f218_device.price`, a fixed line through F142's three measured points,
which gives 46.6 s high at 833 variables before every call; it does not
read the ledger. The block had been sized with a different estimator
(`qpu_cost_model.quote`), and the calls cost more than its high figure.
After nine calls (296 s), 296 + 46.6 passes 340, so on 2026-12-12 seed
51 was not sent. The team lead approved the one call with the cap
raised to 390 s (D15 option 1, 2026-12-13), amendment P2-A30 was
committed first, and the call cost 32 s. P2-A31 corrects P2-A30's
account of the cause (PR 173 review). The module's dry-run block now
shows the cap check's own figure.

## Limits

- The AUPRC differences are not zero although the weights match to
  1e-7: a weight gap that small reorders a few tied or nearly tied test
  scores. Inferred, not checked row by row.
- The proxy's problem is strictly convex (F240 found the smallest
  eigenvalue of J at 2.0 on F218's instances; Unverified for this pool).
  A device that solves a convex problem exactly matches a classical
  solver; this run shows correctness, not an advantage.
