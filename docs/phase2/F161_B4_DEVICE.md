# F161 and F143: B4's in-segment cells on Dirac-3S

Sprint 37 Tasks N (#187) and O (#188). Module
`experiments/phase2/src/f161_b4_device.py`; results
`experiments/phase2/results/f161_b4_device.json` (F161, 10 calls, 296
metered seconds, cap 340 s, D13) and
`experiments/phase2/results/f143_b4_device.json` (F143, 5 calls, 210
metered seconds, cap 600 s, D14). **Measured [HW]**, Dirac-3S. Amendments
P2-A27, P2-A28 and P2-A29. Labeled exploratory.

## BLUF

- **F161: Dirac-3S does not change B4's reading.** The device fit matches
  the classical optimum on every unit (weight cosine at least 0.999986).
  The in-segment edge against the matched random control is negative on
  all 8 units that could be scored: -0.03 to -0.14 AUPRC on
  telecom_churn, -0.17 to -0.22 on oilgas_gasturbine. Two telecom seeds
  (42 and 45) have under 50 in-segment positives and are unscoreable by
  B4's rule.
- **So the SPECTRA in-segment lane closes for the device on both
  generations.** B4 on Dirac-3 read null or negative; Dirac-3S reads
  negative. F162 and F157 predicted this.
- **F143: the dropped feature did not cause the negative edges.** With
  `age` restored (18 features, 969 variables) the telecom edges are
  -0.138, -0.043 and -0.080 against -0.143, -0.033 and -0.062 without
  it, on the same 3 scoreable seeds.

## Results

In-segment edge (device minus matched random control) on test AUPRC:

| Cell | Seed | Variables | Weight cosine | Edge, AUPRC | Edge, ROC AUC |
|---|---|---|---|---|---|
| telecom_churn | 42 | 816 | 0.999986 | unscoreable (46 positives) | |
| telecom_churn | 43 | 816 | 0.999998 | -0.143 | -0.134 |
| telecom_churn | 44 | 816 | 0.999997 | -0.033 | -0.105 |
| telecom_churn | 45 | 816 | 0.999997 | unscoreable (49 positives) | |
| telecom_churn | 46 | 816 | 0.999998 | -0.062 | -0.052 |
| oilgas_gasturbine | 42 | 560 | 0.999993 | -0.183 | -0.255 |
| oilgas_gasturbine | 43 | 560 | 1.0 | -0.186 | -0.263 |
| oilgas_gasturbine | 44 | 560 | 1.0 | -0.223 | -0.305 |
| oilgas_gasturbine | 45 | 560 | 0.999998 | -0.186 | -0.269 |
| oilgas_gasturbine | 46 | 560 | 0.999998 | -0.171 | -0.254 |
| telecom_churn, all 18 (F143) | 43 | 969 | 0.999998 | -0.138 | -0.135 |
| telecom_churn, all 18 (F143) | 44 | 969 | 0.999985 | -0.043 | -0.110 |
| telecom_churn, all 18 (F143) | 46 | 969 | 0.999996 | -0.080 | -0.061 |

F143's seeds 42 and 45 are unscoreable for the same reason as F161's.

## Cost

Telecom calls cost 37 s (816 variables) and 41 to 45 s (969); oilgas
calls 21 to 23 s (560). The quote was 21 to 31 s per call. F161 ended at
296 s against a quoted 210 to 310 s; F143 at 210 s against a quoted 105
to 155 s, whose high end was stated as a floor. The quote model has
since learned from these calls.

## Limits

- The test sets are small: at the 0.5% budget the telecom test set flags
  about 3 rows, so the outcome blocks' recall at that budget says little.
- The device matched the classical optimum, so the negative edges are
  the formulation's, not the device's. This run cannot separate the two
  further.
