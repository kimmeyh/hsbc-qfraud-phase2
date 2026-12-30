# F256: QCi's QBoost-against-XGBoost fraud note, repeated

Sprint 38 Task I (#203). Entry P2-A39. Module
`experiments/phase2/src/f256_qci_note.py`; result
`experiments/phase2/results/f256_qci_note.json`. Labeled exploratory.
Zero metered seconds: QBoost is the classical proxy (the QUBO solved
exactly), not Dirac-3.

## BLUF

- **Measured [SIM]. The note's tie does not repeat. QBoost is below
  XGBoost in ROC-AUC on every pool, on both readings, under the note's
  protocol and at the real fraud rate** (18 of 18 intervals exclude 0
  on the low side). This is outcome (4) of P2-A39.
- **XGBoost is far above the note's 0.87.** Mean ROC-AUC 0.976 on the
  balanced subsample (reading a) and 0.983 on the 3,000-row subsample
  (reading b). This is also outcome (3): the note's XGBoost was
  under-configured or its split was unlucky, so its 0.87 is not a bar.
- **The gaps are small except for the Gaussian-process pool.** Best
  QBoost pools trail XGBoost by about 0.010 ROC-AUC (logistic pool on
  reading a, union on reading b). The Gaussian-process pool trails by
  0.074.
- **One result the rule does not read.** At the real fraud rate, on
  reading (a), QBoost's union pool has a higher mean test AUPRC than
  XGBoost (0.695 against 0.661). AUPRC is not P2-A39's equality metric,
  and no interval was fixed for it, so this is a description, not a
  finding. On reading (b), XGBoost is higher (0.744 against 0.679).
- **The reference does not fire.** XGBoost on reading (a) has mean
  ROC-AUC 0.976, at our own full-fold ULB XGBoost's 0.974
  (`docs/phase2/algorithms/ULB_XGBOOST.md`) and far above 0.87.
- **What it changes**: QCi's note is not evidence of a QBoost tie with
  a configured XGBoost. The proxy does not join F253's lanes as a
  contender on ULB.

## Setup

ULB with exact duplicates removed (473 frauds). Seeds 42-51, a 60/20/20
split stratified on the label. Subsamples come from the 60% training
fold only. Reading (a): every training-fold fraud plus as many
non-frauds (568 rows). Reading (b): every training-fold fraud plus
non-frauds to 3,000 rows. Each subsample is split 80/20 stratified (the
note's protocol). The real-rate test fold is the 20% test fold (56,746
rows, 95 frauds), never seen in training. QBoost: schedule 2, 435
learners per weak type. On reading (b) there is no Gaussian-process
pool (P2-A39 supplement, a memory limit set before any reading (b)
result).

## Equality rule: QBoost minus XGBoost ROC-AUC, 10 seeds, 95% t interval

| Reading | Pool | Note protocol | Real rate |
|---|---|---|---|
| a | logistic | -0.010 (-0.018 to -0.003) | -0.007 (-0.013 to -0.002) |
| a | decision tree | -0.012 (-0.022 to -0.002) | -0.010 (-0.016 to -0.004) |
| a | naive Bayes | -0.016 (-0.030 to -0.003) | -0.010 (-0.016 to -0.004) |
| a | Gaussian process | -0.074 (-0.098 to -0.050) | -0.062 (-0.069 to -0.056) |
| a | union | -0.011 (-0.021 to -0.000) | -0.010 (-0.016 to -0.005) |
| b | logistic | -0.039 (-0.051 to -0.028) | -0.037 (-0.046 to -0.028) |
| b | decision tree | -0.011 (-0.015 to -0.007) | -0.012 (-0.019 to -0.005) |
| b | naive Bayes | -0.032 (-0.042 to -0.022) | -0.033 (-0.042 to -0.024) |
| b | union | -0.011 (-0.015 to -0.007) | -0.012 (-0.019 to -0.005) |

Every interval is "below". The union on reading (a), note protocol, has
an upper end of -0.0001: below by the rule, but only just.

## Means over 10 seeds

Note protocol: accuracy, precision and recall at 0.5, and ROC-AUC.
Real rate: ROC-AUC, AUPRC and recall at the 0.1%, 0.5% and 5% alert
budgets (the outcome block).

| Reading | Lane | Acc | Prec | Rec | ROC | Real ROC | Real AUPRC | Recall 0.1 / 0.5 / 5% |
|---|---|---|---|---|---|---|---|---|
| a | QBoost logistic | 0.917 | 0.996 | 0.837 | 0.965 | 0.967 | 0.675 | 0.516 / 0.835 / 0.899 |
| a | QBoost tree | 0.918 | 0.988 | 0.846 | 0.964 | 0.964 | 0.665 | 0.504 / 0.806 / 0.875 |
| a | QBoost naive Bayes | 0.919 | 0.992 | 0.846 | 0.959 | 0.964 | 0.619 | 0.486 / 0.812 / 0.883 |
| a | QBoost Gaussian process | 0.581 | 0.737 | 0.253 | 0.902 | 0.912 | 0.238 | 0.245 / 0.260 / 0.267 |
| a | QBoost union | 0.914 | 0.994 | 0.833 | 0.965 | 0.964 | 0.695 | 0.502 / 0.812 / 0.875 |
| a | XGBoost | 0.929 | 0.967 | 0.889 | 0.976 | 0.974 | 0.661 | 0.485 / 0.823 / 0.908 |
| b | QBoost logistic | 0.979 | 0.996 | 0.786 | 0.943 | 0.936 | 0.679 | 0.516 / 0.829 / 0.874 |
| b | QBoost tree | 0.963 | 0.992 | 0.612 | 0.972 | 0.961 | 0.674 | 0.509 / 0.815 / 0.866 |
| b | QBoost naive Bayes | 0.979 | 0.960 | 0.812 | 0.950 | 0.940 | 0.643 | 0.497 / 0.812 / 0.869 |
| b | QBoost union | 0.966 | 0.992 | 0.647 | 0.972 | 0.961 | 0.679 | 0.507 / 0.820 / 0.868 |
| b | XGBoost | 0.985 | 0.976 | 0.863 | 0.983 | 0.973 | 0.744 | 0.528 / 0.848 / 0.919 |

The note reports QBoost precision 0.96 and recall 0.70, XGBoost 0.87
and 0.78. On reading (a), the logistic, tree, naive Bayes and union
pools repeat the pattern in kind: precision higher and recall lower
than XGBoost's, and every metric above the note's. The Gaussian-process
pool does not: its accuracy (0.581), precision (0.737) and recall
(0.253) are all below XGBoost's and below the note's.

## The optional Dirac-3S block

P2-A39 names an optional device block: 10 calls on the best pool under
the note's protocol. The best pool is the logistic pool on reading (a)
(435 variables) and the union on reading (b) (1,305 variables). The
block is a Criterion H decision (`docs/sprints/SPRINT_38_DECISIONS.md`)
and is not run without approval. The proxy solves the same QUBO
exactly, so a device run reaches the same objective at best. A worse
objective can score differently on test rows by chance, not by design,
so the block would test the device, not the note's comparison.

## Limits

- QBoost here is the proxy. The note ran Dirac-3; its selections may
  differ from the exact optimum, so the note's numbers are not
  reproduced in detail, only its comparison.
- The note gives no seed, split or XGBoost settings; this run uses ten
  seeds and XGBoost's library defaults.
- Reading (b) has no Gaussian-process pool (memory limit, above).
