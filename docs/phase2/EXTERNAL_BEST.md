# F253: the best published results on ULB and IEEE-CIS, and our lanes under their protocols

Sprint 38 Task B (#196). Entry: P2-A33 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`. Module
`experiments/phase2/src/f253_external_best.py`. Results
`experiments/phase2/results/f253_<protocol>.json` and
`f253_reference.json`. Zero metered seconds. Labeled exploratory.
Sources were opened 2026-12-29 and 2026-12-30.

Legend: **verified** means the primary source was opened and the figure
read there; **partial** means the source was opened but a protocol
detail is not stated or not readable; **unverified** means the source
was not opened.

## BLUF

- **No published result meets all of this repository's leakage rules**
  (duplicates removed before the split, every transform fitted on
  training rows, tuning and thresholds on validation only, several
  seeds, AUPRC as step-wise average precision). The bars below are
  therefore read per protocol: "beats" is claimed only when our lane
  runs under the published protocol, with its intervals.
- **ULB.** The highest figure found is a vendor's: TabPFN-4, 5-fold CV
  AUPRC 0.8884 (verified; duplicates kept; hosted model). The best
  peer-reviewed figure is Uddin et al.'s XGBoost, PR-AUC 0.874 over
  three 80/20 splits (partial; duplicates kept).
- **IEEE-CIS.** On a random split, Uddin et al.'s LightGBM reaches
  PR-AUC 0.874 (partial), far above Han and Wu's 0.6480 (verified),
  which our documents cited as the reference. On a time-ordered split
  the same paper gives 0.553 (partial). Our month-4 LightGBM (0.5785,
  F174) is time-ordered too, but the splits differ.
- **Our results** (details in "Our lanes" below): under Han and Wu's
  protocol our LightGBM (0.777, 8 seeds) and even our CVQBoost proxy
  (0.709) beat every figure they publish, with a stated caveat about our
  entity-key features on a random split. **Under Uddin's IEEE-CIS
  protocol our LightGBM (0.776, 10 seeds) is below their 0.874 by about
  0.10**, so the best random-split figure is theirs, not ours. Under
  Uddin's ULB protocol our CatBoost (0.859, 6 seeds) is not separated
  from the published best.

## Published figures

### ULB (Kaggle credit card fraud, 284,807 rows, 492 frauds)

- **TabPFN-4, Prior Labs cookbook** (undated page, TabPFN-4 pinned;
  https://docs.priorlabs.ai/cookbook/credit_card_fraud_detection).
  Verified. 5-fold stratified CV AUPRC 0.8884 (SD 0.0245); a single
  80/20 test split 0.9045, ROC-AUC 0.9864. XGBoost on the same page:
  0.8296 (a Kaggle configuration) and 0.7813 (defaults) on the split.
  Protocol: all 30 features, no tuning for TabPFN, seed 42; duplicates
  not mentioned and kept by the counts (98 test frauds). Vendor source,
  not peer-reviewed; a hosted model whose pretraining data is not
  disclosed.
- **Uddin et al., Risks 14(12):274, published 2026-11-23**
  (doi:10.3390/risks14120274). Partial. XGBoost PR-AUC 0.874 +- 0.022,
  ROC-AUC 0.978; LightGBM 0.855; CatBoost 0.853. Three stratified 80/20
  splits (seeds 42-44), 10 random-search trials per model chosen on
  validation PR-AUC, tuned once on repetition 0. Duplicates not
  addressed (kept, by the counts). Code on request only.
- **Becerra-Suarez et al., Frontiers in AI 9, 2026**
  (doi:10.3389/frai.2026.1871972). Partial. XGBoost AUPRC 0.8207 with
  duplicates removed (283,726 rows, 473 frauds), stratified 60/20/20,
  one seed; the best augmentation per classifier appears to be chosen
  on test. Its ablation table disagrees with its main results.
- **Phase 1's own figure**, for comparison: 0.8296 (deduplicated,
  60/20/20, ten seeds). It is the only figure found that meets every
  rule above, and it is ours.

### IEEE-CIS (Kaggle 2019, 590,540 training rows, 3.5% fraud)

- **Uddin et al. 2026** (citation above). Partial. Random stratified
  80/20 with 10% of training as validation: LightGBM PR-AUC
  0.874 +- 0.002, XGBoost 0.866 +- 0.002; 432 features, no UID
  aggregates. Time-ordered 80/20 (one run): LightGBM 0.553, XGBoost
  0.530.
- **Han and Wu, arXiv 2606.10393v1, 2026-06-09.** Verified. Stratified
  random 60/20/20, one split: LightGBM AUPRC 0.6480, XGBoost 0.6402,
  fusion (DEF WtScore) 0.6699. Seed, AP method and code not stated.
- **Kaggle first place** (McDonald and Deotte, NVIDIA blog,
  2021-01-26). Verified for the ensemble: ROC-AUC 0.9459 private
  leaderboard, time-forward test with a gap. ROC-AUC only, so not
  comparable with any AUPRC here.

**Inferred**: the gap between Uddin's random (0.874) and time-ordered
(0.553) figures on the same features suggests a random split lets a
model recognize the same cards or clients on both sides. A random-split
IEEE-CIS AUPRC is optimistic for deployment. The paper does not state
this; it is our reading.

## Errors found in our own documents

- `docs/research-ulb-baseline-protocols.md` (lines 24 and 103) calls
  AutoXGB's AP 0.782 and 0.776 the most protocol-comparable external
  number on ULB. AutoXGB used the Fraud-Detection-Handbook's simulated
  data, not ULB (its README; verified). The figures are not ULB figures.
- `docs/research-baselines-best-practices.md` lines 49-52 (single-model
  leaderboard scores and the Fraud Dataset Benchmark's "temporal 95/5"
  split) are not confirmed by the sources opened. **Unverified**; the
  Kaggle write-up and the benchmark's README would settle them.
- Both documents are corrected in a later edit, not here.

## Our lanes under each protocol

`ieee_uddin` ran all ten planned seeds. The other two stopped at the
7.5-hour cap (P2-A33) with 8 and 6; the rule's intervals use the seeds
run.

### IEEE-CIS, Han and Wu's protocol (`ieee_hw`, 8 seeds, 42-49)

Results `experiments/phase2/results/f253_ieee_hw.json`. Stratified
random 60/20/20, exact duplicates removed (3 rows), our F174 features.

- **Measured [SIM]. Our LightGBM beats every published figure under
  this protocol.** Mean test AUPRC 0.777 (range 0.726 to 0.808).
  Against Han and Wu's LightGBM 0.6480: +0.129 (95% t interval +0.110
  to +0.149); against their fusion 0.6699: +0.108 (+0.088 to +0.127).
- **Our CVQBoost proxy also beats them**: mean 0.709, +0.039 over the
  fusion (+0.018 to +0.061). It stays below our LightGBM by 0.068
  (-0.092 to -0.044).
- **Caveat, inferred and not tested here.** Our features include
  entity-key aggregates (F174) that Han and Wu's do not. On a random
  split, such aggregates may let a model recognize the same card or
  client on both sides of the split, the effect the Uddin random and
  time-ordered figures suggest above. Part of the margin may be that
  effect, not a better model. Our time-ordered month-4 LightGBM
  (0.5785) is the deployment-like figure.

### IEEE-CIS, Uddin et al.'s protocol (`ieee_uddin`, 10 seeds, 42-51)

Results `experiments/phase2/results/f253_ieee_uddin.json`. Stratified
random 72/8/20, exact duplicates removed (3 rows), our F174 features.

- **Measured [SIM]. Both our lanes are below the published figures.**
  LightGBM mean test AUPRC 0.776 (range 0.739 to 0.808): -0.098 against
  Uddin's LightGBM 0.874 (95% t interval -0.112 to -0.084) and -0.090
  against their XGBoost 0.866 (-0.104 to -0.076). By P2-A33, 0.874 is
  the bar for later lanes under this protocol.
- The proxy (0.708) is below both too, and below our LightGBM by 0.068
  (-0.080 to -0.056).
- **What may explain the gap, inferred and not tested here.**
  - Our tuning grid was too small. All ten seeds chose its largest tree
    size (63 leaves) and its highest learning rate (0.1), and on seed 42
    validation AUPRC was still rising there (0.657 at 15 leaves, 0.772
    at 63, both at rate 0.1).
  - The features differ: 180 to 187 of ours after F174's controls,
    against their 432 columns.
- The same grid limits the other two protocols, so our scores there may
  be low as well.

### ULB, Uddin et al.'s protocol (`ulb_uddin`, 6 seeds, 42-47)

Results `experiments/phase2/results/f253_ulb_uddin.json`. Stratified
random 72/8/20, duplicates kept as the paper's counts imply; 308 to 355
test rows per seed have an exact copy in the training rows.

- **Measured [SIM]. No lane beats the published best; CatBoost is not
  separated from it.**
  CatBoost mean test AUPRC 0.859 (0.812 to 0.896): against Uddin's
  XGBoost 0.874, -0.015 (-0.045 to +0.015), not separated; against the
  vendor's TabPFN-4 0.8884, -0.029 (-0.059 to +0.001), not separated.
- Our XGBoost (0.848) is below the vendor figure (-0.041, -0.068 to
  -0.013) and not separated from Uddin's. The proxy (0.805) is below
  Uddin's XGBoost and the vendor figure, and below our CatBoost by
  0.054 (-0.083 to -0.025).
- Six seeds give wide intervals; the published figures are from three
  splits (Uddin) and one 5-fold CV (vendor), so their own spread is
  not in the comparison.

### What this changes

- Han and Wu's 0.6480, which our documents cited as the IEEE-CIS
  reference, is not a bar for our pipeline under its own protocol. The
  higher published random-split figure, Uddin's 0.874, is a bar we do not
  reach (-0.098).
- On ULB, the best published figures are not separated from our best lane
  over six seeds; our mean is lower than both.

## Limits

- Each published protocol is followed as far as its paper states it;
  where it is silent (Uddin's removed columns, Han and Wu's seed), our
  default fills the gap and the result says so.
- The `beats` rule's reference (LightGBM against itself on the same two
  splits) did not fire (`f253_reference.json`), but with two seeds its
  interval is wide (-0.161 to +0.158), so it shows the rule does not fire
  by accident; it does not show the rule is sensitive.
