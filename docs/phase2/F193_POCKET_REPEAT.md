# F193: CVQBoost in the SPECTRA pocket, the FourierWall2 configuration repeated

Sprint 38 Task G (#201). Entry P2-A37. Module
`experiments/phase2/src/f193_pocket_repeat.py`; result
`experiments/phase2/results/f193_pocket_repeat.json`. Labeled
exploratory. Zero metered seconds: CVQBoost is the classical proxy (the
simplex QP solved exactly). Step 6, a device run, is not run.

## BLUF

- **Measured [SIM]. The single-run in-pocket lead does not repeat.**
  Step 1, on the original seed (20260804) and a 70/30 split, gives 2 ROC
  wins and 2 PR wins of 7 valid cells, against the published 5 of 7 and
  6 of 7. Step 1's refute branch applies: the published result depends
  on the device or on a split not on record.
- **Over ten seeds, the proxy is never reliably above XGBoost on
  in-pocket AUPRC** (step 2's primary metric). It is reliably below on
  4 of 7 cells (both oilgas labels, both maintenance labels), with no
  reliable difference on the other 3.
- **One cell holds a lead, and it does not keep its size: telecom_churn
  `target`.**
  Mean in-pocket AUPRC 0.807 for the proxy against 0.762 for XGBoost.
  At ten seeds the AUPRC test misses step 2's level (p 0.0098 against
  0.0071), and ROC-AUC passes it (p 0.0039). Step 4, the 20-seed test
  fixed for this cell, finds the proxy above XGBoost (+0.025, p 0.0064)
  and above tuned HGB (+0.021, p 0.0017), both inside the 0.025 level.
  Against tuned XGBoost (step 3) it misses (p 0.0039 against 0.0036).
  **The lead shrinks on the new seeds**: proxy minus XGBoost is +0.045
  on seeds 42-51 but +0.006 on seeds 52-61 (ahead on 7 of 10). On
  ROC-AUC it reverses there: +0.024 on the first ten seeds, -0.006 on
  the second (ahead on 4 of 10). The 20-seed result rests mostly on the
  first ten seeds.
- **Step 5 did not test its question.** At lambda = 20 x n_train the
  verdicts match step 2 cell by cell, but the proxy's in-pocket
  train-test AUPRC gap did not fall (0.178 at the default lambda, 0.181
  at 20 x; XGBoost 0.162). The larger lambda did not reduce memorizing,
  so step 5 says nothing about whether a lead needs the overfit.
- **What it changes**: the EvidenceBasedDB claim
  `cvqboost-tuned-in-segment-wins-single-run` has a measured counterpart
  here: not reproduced on the proxy over seeds. The telecom_churn
  `target` pocket is the one place where a CVQBoost lane leads; a device
  run there (step 6) is its own decision and is proposed as a card, not
  run.

## The reference

P2-A37's reference: step 2's sign on energy_steel `target` and oilgas
`target` should match F162's reliable "proxy below", which used `dct`
weak learners. Oilgas `target` matches (-0.025, reliable). Energy_steel
`target` does not (+0.004, no reliable difference). As the entry fixes,
that difference from F162 is reported as the weak-learner type (XGBoost
learners here, `dct` there), not as a fault in the code path.

## Step 2: in-pocket test AUPRC, ten seeds (42-51), 60/20/20

Means over seeds. The verdict is the proxy minus XGBoost at defaults,
exact two-sided Wilcoxon at 0.05 / 7.

| Cell | Proxy | XGBoost | Proxy, lambda 20x | XGBoost tuned | HGB tuned | Verdict (AUPRC) | Verdict (ROC) |
|---|---|---|---|---|---|---|---|
| energy_steel target | 0.963 | 0.959 | 0.957 | 0.960 | 0.955 | no reliable difference | no reliable difference |
| energy_steel target_real | 1.000 | 0.990 | 0.996 | 0.992 | 0.986 | no reliable difference | no reliable difference |
| oilgas target | 0.767 | 0.792 | 0.767 | 0.792 | 0.782 | below | below |
| oilgas target_real | 0.875 | 0.905 | 0.870 | 0.910 | 0.904 | below | below |
| maintenance target | 0.604 | 0.624 | 0.587 | 0.626 | 0.634 | below | no reliable difference |
| maintenance target_real | 0.607 | 0.784 | 0.608 | 0.801 | 0.841 | below | below |
| telecom_churn target | 0.807 | 0.762 | 0.798 | 0.767 | 0.777 | no reliable difference (p 0.0098) | above |

telecom_churn `target_real` has no two-class pocket on any seed and is
not scored, so m = 7.

## Step 3: against tuned baselines (0.05 / 14)

- Against tuned XGBoost: reliably below on oilgas (both labels) and
  maintenance `target_real`; no reliable difference elsewhere,
  telecom_churn `target` included (+0.040, p 0.0039).
- Against tuned HGB: reliably below on oilgas and maintenance (all four
  cells); above on telecom_churn `target` (+0.030, p 0.0020).

## Outcome blocks

Every lane on every row carries the outcome block (0.1%, 0.5%, 5%) on
its test rows, in the result file.

## For EvidenceBasedDB (a prompt for the team lead to paste there)

This repository does not write to EvidenceBasedDB. A suggested entry
for that session: "hsbc-qfraud-phase2 F193 (Sprint 38) repeated the
tuned CVQBoost FourierWall2 configuration on the classical proxy: on
seed 20260804 and a 70/30 split, 2 of 7 ROC and 2 of 7 PR in-pocket
wins (published 5 of 7 and 6 of 7); over ten seeds, no cell reliably
above XGBoost on in-pocket AUPRC and four cells reliably below; one
cell, telecom_churn target, above XGBoost and tuned HGB over 20 seeds
(+0.025 and +0.021 AUPRC), but against XGBoost +0.045 on the first ten
seeds and +0.006 on the second ten, and not reliably above tuned
XGBoost at ten seeds.
Source: docs/phase2/F193_POCKET_REPEAT.md."

## Proposed follow-up card (not run)

Step 6 on telecom_churn `target` only: CVQBoost on Dirac-3S for ten
seeds, against the proxy's exact solve, with its block quoted for
Criterion H approval. Its learning question: does the device hold the
proxy's pocket lead? Earlier device lanes reproduced the exact solve
(F204, F206), so the expected answer is yes, and the card's value is
low. The lead itself is weak: +0.006 on seeds 52-61 against +0.045 on
seeds 42-51. A classical check on more seeds would come before any
device time. It goes to the backlog at the retrospective with that
note.

## Limits

- The FourierWall2 split's stratification and test share are not on
  record; step 1's 70/30 stratified split is an inference from the
  recorded lambdas (P2-A37).
- The proxy solves the QP exactly; the published run used a device.
- Before the entry was written, a smoke run had scored one cell
  (maintenance `target_real`, seed 42) on its test rows (disclosure to
  P2-A37).
