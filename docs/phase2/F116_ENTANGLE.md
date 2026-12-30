# F116: F106's circuit with its entangling terms on and off

Sprint 38 Task H (#202). Entry P2-A38 and its supplement. Module
`experiments/phase2/src/f116_entangle.py`; result
`experiments/phase2/results/f116_entangle.json`. Labeled exploratory.
Simulated; zero metered seconds and zero credits.

## BLUF

- **Measured [SIM]. Entanglement helps this circuit, reliably.** ON
  (F106's circuit as trained) minus OFF (the same circuit trained with
  every two-qubit term held at 0) in test AUPRC: mean +0.037, 95%
  paired stratified bootstrap interval +0.016 to +0.055. ON is ahead on
  all 8 seeds (42-49). By P2-A38's rule: "entanglement helps".
- **The help lifts the circuit only to an additive classical model's
  level.** ON's mean test AUPRC is 0.699; OFF's is 0.662, level with
  F106's logistic regression (0.6619). F106's GAM, a sum of
  single-feature functions with no pairwise terms, already scores 0.7039,
  at or above ON; GA2M (0.7054) adds about 0.0015 to it, and HGB reaches
  0.7193 (`docs/phase2/F106_DEQUANTIZATION.md`). So entanglement lifts
  this circuit over its own product version, but not past what
  single-feature classical functions give.
- **What it changes**: by P2-A38's rule, the two-qubit terms carry
  signal this product circuit lacks, so the entangling design is kept
  over its product version. It does not open an advantage claim: a
  classical GAM matches it. The next useful test of this design is
  against GAM, not against the product circuit.
- **The reference does not fire**: ON rescored equals F106's stored
  AUPRC to 1e-9 on every seed, so the rows and the code match F106's.
- **Suite (F244)**: both circuits match the NumPy state on Qiskit Aer
  statevector and PennyLane `lightning.qubit` (fidelity within 1e-15 of
  1), and Aer's 1,024-shot counts are within the sampling bound. The
  qBraid `mimiq-sv` lane was not sent: qBraid refused the repository's
  key (supplement to P2-A38). The lane is reported, not required.

## Per seed

| Seed | ON test AUPRC | OFF test AUPRC | Gap | ON ROC AUC | OFF ROC AUC |
|---|---|---|---|---|---|
| 42 | 0.7053 | 0.6462 | +0.059 | 0.956 | 0.964 |
| 43 | 0.7172 | 0.6742 | +0.043 | 0.968 | 0.970 |
| 44 | 0.7214 | 0.7059 | +0.015 | 0.981 | 0.977 |
| 45 | 0.6345 | 0.6183 | +0.016 | 0.950 | 0.955 |
| 46 | 0.7407 | 0.6516 | +0.089 | 0.976 | 0.975 |
| 47 | 0.6491 | 0.6427 | +0.006 | 0.966 | 0.956 |
| 48 | 0.7365 | 0.6862 | +0.050 | 0.960 | 0.955 |
| 49 | 0.6869 | 0.6708 | +0.016 | 0.958 | 0.932 |

ROC AUC does not separate the two (ON ahead on 5 of 8 seeds). AUPRC
weights the top of the ranking more than ROC AUC does; mean recall is
0.010, 0.020 and 0.015 higher for ON at the three budgets.

## Outcome block (recall at the alert budget, test fold)

| Seed | ON 0.1% / 0.5% / 5% | OFF 0.1% / 0.5% / 5% |
|---|---|---|
| 42 | 0.485 / 0.828 / 0.909 | 0.465 / 0.859 / 0.929 |
| 43 | 0.485 / 0.808 / 0.889 | 0.465 / 0.788 / 0.889 |
| 44 | 0.485 / 0.889 / 0.929 | 0.485 / 0.859 / 0.919 |
| 45 | 0.455 / 0.778 / 0.879 | 0.485 / 0.778 / 0.869 |
| 46 | 0.485 / 0.828 / 0.929 | 0.465 / 0.818 / 0.919 |
| 47 | 0.465 / 0.808 / 0.909 | 0.444 / 0.758 / 0.869 |
| 48 | 0.505 / 0.828 / 0.889 | 0.495 / 0.778 / 0.848 |
| 49 | 0.475 / 0.808 / 0.879 | 0.455 / 0.778 / 0.848 |

## Limits

- One design (F106's 8-qubit circuit, ULB, 8 features). The result
  says nothing about other encodings or datasets.
- OFF is trained by the same code with the same budget (750 steps);
  a product circuit given a different budget or learning rate may
  score differently.
- The first full run stopped at the qBraid step and saved nothing; the
  rerun recomputed every row (supplement to P2-A38). Its per-seed
  scores equal the first run's printed scores.
