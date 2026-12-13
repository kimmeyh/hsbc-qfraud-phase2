# F206: the SPECTRA proxy pools on Dirac-3S

Sprint 37 Task M (#186). Module `experiments/phase2/src/f157_device_lanes.py`
(card F206); result `experiments/phase2/results/f206_device.json`, beside
the proxy lane's exact solve in
`experiments/phase2/results/f157_spectra_algorithms.json`. **Measured
[HW]**, Dirac-3S, 40 calls, 1,112 metered seconds (cap 1,300 s, quoted 840
to 1,150 s, approved as D12 on 2026-12-12). Amendment P2-A25. Labeled
exploratory.

## BLUF

- **The device reproduces the exact solve on all four datasets.** Per
  dataset, the 95% t-interval of the mean device-minus-exact test AUPRC
  over 10 seeds lies far inside P2-A25's +/-0.005 margin. The largest
  single-seed difference is 0.000277 (telecom_churn).
- **Pool size does not change the device's fidelity** across 298, 575 and
  833 learners: the largest per-weight gap to the exact optimum is 1.0e-04
  or less on every unit.
- **So the SPECTRA comparison pages' proxy rows stand for the device.**
  With F204 (ULB) and F218, this is the third dataset family where
  Dirac-3S returns the proxy's exact optimum. It shows correctness on a
  convex problem, not an advantage over a classical solver.

## Results

| Dataset | Learners | Mean exact AUPRC | Mean device minus exact | 95% t-interval | Largest weight gap | Metered seconds |
|---|---|---|---|---|---|---|
| energy_steel | 833 | 0.9186 | +0.000006 | -0.000010 to +0.000021 | 3.4e-05 | 362 |
| maintenance_ai4i | 298 | 0.5387 | +0.000011 | -0.000012 to +0.000033 | 2.8e-05 | 143 |
| oilgas_gasturbine | 575 | 0.8394 | +0.000002 | about 0 to +0.000004 | 1.0e-04 | 224 |
| telecom_churn | 833 | 0.7254 | +0.000036 | -0.000061 to +0.000133 | 4.3e-05 | 383 |

Every unit passed A31's resolution screen (F206 enforces it, P2-A29).
Calls cost 14 to 15 s at 298 learners, 22 to 23 s at 575 and 34 to 40 s
at 833.

## Limits

- The proxy's problem is a convex quadratic program; a device that solves
  it exactly can only match a classical solver.
- The device's cost per call at 833 learners (34 to 40 s) is above the
  quote this sprint started with (21 to 31 s); the quote model has since
  learned from these calls.
