# F208: B5's QSVM on Dirac-3S

Sprint 37 Task K (#184). Module `experiments/phase2/src/f208_qsvm_device.py`;
result `experiments/phase2/results/f208_qsvm_device.json`, beside the
exact solve of the same problem (B5's features) in
`experiments/phase2/results/f207_qsvm_b5_features.json`, the module's
reference. **Measured [HW]**,
Dirac-3S, 10 calls, 12.0 metered seconds (cap 120 s, approved as D10 on
2026-12-12). Amendment P2-A26. Labeled exploratory.

## BLUF

- **Dirac-3S scores exactly like the exact solve on all 10 seeds.** Mean
  test AUPRC 0.300 (95% t-interval 0.203 to 0.397) for the device and
  for the exact solve; the per-seed difference is 0 on every seed.
- **So B5's shortfall was Dirac-3's, not the problem's.** B5's Dirac-3
  run scored 0.2213 on the same seeds
  (`experiments/phase2/results/f207_qsvm_b5_features.json`). On this
  27-variable problem the newer device returns the solution a classical solver also finds.
- **No advantage can follow from this.** The exact optimum is a vertex:
  one variable set to 1, so the model is a one-feature ranking. The
  device matching it shows the device solves this problem correctly; it
  does not show a benefit over a classical solver.

## Results

| Seed | Device AUPRC | Exact AUPRC | Recall at 0.5% |
|---|---|---|---|
| 42 | 0.1748 | 0.1748 | 0.485 |
| 43 | 0.5595 | 0.5595 | 0.717 |
| 44 | 0.1962 | 0.1962 | 0.505 |
| 45 | 0.2875 | 0.2875 | 0.495 |
| 46 | 0.5347 | 0.5347 | 0.697 |
| 47 | 0.2024 | 0.2024 | 0.465 |
| 48 | 0.2725 | 0.2725 | 0.444 |
| 49 | 0.2515 | 0.2515 | 0.505 |
| 50 | 0.2729 | 0.2729 | 0.495 |
| 51 | 0.2471 | 0.2471 | 0.515 |

Each call cost 1 or 2 metered seconds and took 12 to 15 seconds of wall
time including the queue.

## Limits

- The device chose the same variable as the exact solve on all 10 seeds
  (for example index 19 on seed 42). On seed 48 the device also set
  index 24 to about 1e-7, which does not change the ranking. (Corrected
  2026-12-15, PR 173 review: this bullet first compared the device with
  the exact solve in `f207_qsvm_emulated.json`, a different problem
  whose features differ from B5's on 9 of 10 seeds, and reported a
  difference on 7 seeds that the device does not have.)
- The problems' dynamic range is 21.2 to 42.7 dB, above the 23 dB design
  figure on 8 of 10 (`experiments/phase2/results/f229_dynamic_range.json`,
  rerun 2026-12-13). The device still returned the exact answer on all
  10, so on this problem a range over 23 dB did not cost accuracy.
- One sample per call, as B5. A device that sometimes misses the vertex
  would need more samples to show it.
