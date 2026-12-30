# What We Have Learned About Quantum Advantage for Fraud Detection: Machine Learning Expert Version

**Version 1.11**, 2026-12-30 (Sprint 38, card F178). For readers with
undergraduate-or-above or professional machine learning and data-science
experience. Acronyms and common terms link to the
[plain-terms version](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md),
which owns them; the appendix here holds only what that version lacks.
The [quantum computing expert version](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20QC%20Expert.md)
covers the [devices](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#def-device) in more depth.

## Change list

Each entry says what the work did and what it found or changed; the
card (F...) and sprint beside it point to the full record.

- **1.11, 2026-12-30**: runs on a computer, a search of published
  results and one [Dirac-3S](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3s) block (6 calls, 264 metered seconds). Local tabular foundation models are
  below LightGBM on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month 4, and TabICL is level with the proxy
  within seed [noise](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-noise). Under Han and Wu's random split our LightGBM and
  the proxy beat every figure they publish, with a leakage caveat for
  our entity-key [features](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-feature); on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) under Uddin's split CatBoost is not
  separated from the published best, but on their random split of the
  first dataset our LightGBM is 0.098 below theirs. QCi's QBoost tie with XGBoost does
  not [repeat](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#def-repeat), and neither does the tuned [CVQBoost](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-cvqboost) pocket lead. F106's
  entangling terms reliably beat a product circuit, but only to the
  level of a [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam). F224's model was not converged after 600 steps. An
  exact solver closes every selection gap, but selections of equal
  energy predict very differently.
  (Tabular foundation models F246, published protocols F253, QCi note F256, pockets F193,
  [entanglement](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-entanglement) F116, training to convergence F252, exact
  selection F250; Sprint 38.)
- **1.10, 2026-12-14**: five device blocks on [Dirac-3S](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3s), 75 calls,
  1,958 metered seconds, each approved first. Fitted on the device, the
  proxy's pool reproduces the exact solve on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) and on four [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra)
  datasets, so the proxy rows stand for the device; A31's resolution
  screen failed every [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) unit the device still solved exactly. B5's
  [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) on Dirac-3S equals the exact solve, above B5's [Dirac-3](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3) rows.
  B4's in-segment edges stay negative on Dirac-3S, with or without the
  dropped [feature](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-feature), so that lane closes. Sections 5 and 6 give the
  tagged claims. (Proxy pools F204 and F206, [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) F208, in-segment
  cells F161 and F143; Sprint 37.)
- **1.9, 2026-12-11**: eight runs and one intake, no metered device
  time. Experiment 5b's segment S acceptance does not hold on months 5
  and 6: the cluster interval crosses zero on month 5 and the edge
  reverses on month 6, so routing S to the proxy is closed. B5's
  [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) with the device replaced by the emulator scores above B5's
  device rows, with no reliable gap, and its optimum is a one-feature
  vertex. A Riemannian, measurement-free [QML](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qml) model was undertrained and
  below F106's circuit. The non-convex selection form leaves a gap
  below greedy that cheap classical search closes. Free simulators
  agree with our reference, no exact optimizer removes a two-qubit
  gate, and most [QML](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qml) packages wait on the NumPy pin. An intake of a
  tabular foundation model article is in section 3. (Held-out check
  F238, emulated B5 F207, Riemannian model F224, non-convex form F240,
  windows F231, simulators F244, optimizers and packages F245, intake
  F239; Sprint 37.)
- **1.8, 2026-12-02**: Experiment 5b ran on the stored scores, with no
  device time. The proxy is accepted on segment S and nowhere else;
  the entry predicted no acceptance, so the run is exploratory and is
  not claimed as a benefit. An independent review's three caveats are
  in section 5, and a held-out check is carded. The device arm of
  Experiment 3 also ran (detail in the quantum computing expert
  version): its confirmatory test failed. (Experiment 5b F197, device
  arm F218, held-out check F238; Sprint 36.)
- **1.7, 2026-11-29**: two rule changes and one run, no device time.
  Every new scored result also records [recall](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-recall) at a 5% [alert budget](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-alert-budget): the
  wider pool a fraud team filters and re-ranks with its own tools.
  Experiments now run for what they teach: each states its learning
  question first, and a failed release rule marks a run exploratory
  instead of blocking it. The learner-selection experiment's device
  formulation ran on the emulator and its selections were scored on
  the next [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month for the first time. The emulator's picks are
  worse than greedy's in the objective; at 5%, in 10 of 24 selections
  most rows tie at the score floor and every row is flagged, so that
  budget gave no reading
  (section 7). (Budget F217, rule F220, emulator arm F25; Sprint 35.)
- **1.6, 2026-11-23**: three pieces of work after filing, none needing
  device time. Experiment 5 had found no segment worth routing to the
  [quantum-inspired](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-quantum-inspired) model, but its measure ([recall](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-recall) at the budget within
  a segment) was already at its maximum for the champion on four of
  five segments, so no challenger could win. Experiment 5b keeps the
  design and measures average [precision](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-precision) within each segment instead;
  a check on the champion's scores alone shows that measure has room
  on every segment (section 5). Its run waits for approval. Every new
  scored result now also records recall at a 0.1% [alert budget](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-alert-budget). The
  device arm's release rule passed on one instance by a margin too
  small to matter for detection, so that arm stays on hold (section 7).
  (Experiment 5b F197, budget F201, release rule F200; Sprint 34.)
- **1.5, 2026-11-18**: no new experiment. Section 7 states the release
  rule for the device arm of the learner-selection experiment. On
  F176's six [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) selection instances, with every
  coefficient rounded to the device's 200:1 resolution, the support the
  rounded problem ranks best must beat greedy's support by more than
  1e-6 in the real objective, both sets of weights solved on the
  rounded problem, on at least one instance. Until then the device arm
  stays on hold. The rule is computed once, right after the
  [preregistration](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#def-preregistration) is filed, with no device time.
  (Device arm F25; Sprint 33, decisions D6 and D12.)
- **1.4, 2026-11-16**: no new experiment. Section 7 records that the
  Phase 2 [preregistration](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#def-preregistration) is ready to file: each
  experiment has a state at filing (run, partly run, to run) and its
  result document, and it is filed without the program's brief on
  stated assumptions. The rounding test's entry gains the team lead's
  decision that the device arm stays on hold until a test shows room
  for the device to win. (Sprint 33; decision Sprint 32 D4.)
- **1.3, 2026-11-10**: two zero-device experiments. First, a
  cost-weighted [alert budget](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-alert-budget): at the 0.5% budget's alert count, ranking
  by score times amount in place of score alone, on the stored
  [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) CatBoost and [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) LightGBM scores over ten seeds.
  On [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) it caught about four times the fraud dollars on every
  seed; on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) the interval includes zero; frauds caught fall on
  both. Hoppner's threshold rule, the second reading, is not a staffing
  figure on uncalibrated scores. Section 2. (F185.) Second, the rounding
  test, which scores no model: rounding the six selection instances to
  200:1 made every rounded problem's best support worse than greedy in
  the real objective (detail in the quantum computing expert version).
  The cost-weighted idea leaves section 8. (F188; both Sprint 32.)
- **1.2, 2026-11-06**: the team lead's review, and the changes it asked
  for. Each numbered section opens with an "In short" summary; each
  dataset is named in full once, linked to the plain-terms version's
  Appendix F; "device" means a quantum device and a customer's phone or
  computer is a "customer device". New material: what the 0.5% alert
  budget optimizes ([recall](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-recall) at a fixed review load) and what it does not;
  the card-testing pattern (a very small payment, then a large one
  within a day, on one card) and which dataset can show it; the data a
  bank could add; the [quantum circuit](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-quantum-circuit)'s three properties
  ([superposition](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-superposition), [entanglement](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-entanglement), [interference](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-interference)); the scope of the
  training-cost slope (one pool-build step, measured on one dataset);
  and the team lead's backlog proposals in section 8. (Sprint 31,
  decision D18.)
- **1.1, 2026-11-05**: six results added, all from Sprint 31.
  (1) A plug-in estimate of the irreducible error on real data: the
  shuffled-label check failed at learning rate 0.1 and passed at 0.05,
  giving [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) 0.0254 against an achieved error of 0.0293, with a
  calibration warning; the [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) figure is not a usable ceiling (F114).
  (2) The quantum neural network on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) is dequantized: its
  additive and gradient-boosted [classical twins](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-classical-twin) are no worse within the
  0.005 margin (F157). (3) On the four [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra) datasets boosted
  trees rank first by test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) on every one and the
  [CVQBoost](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-cvqboost) proxy fifth or sixth of seven (F157). (4) Routing a product
  segment to the proxy is accepted on no segment; recall at the budget
  saturates on four of five (Experiment 5). (5) [Dirac-3S](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3s) accepts a
  1,350-variable job (6.0 metered seconds; no accuracy read; F155).
  (6) Relaxation schedule 4 shows no change in solver gap, in a weak
  test (F95).
- **1.0, 2026-11-05**: first version, covering Phase 1 (filed
  2026-09-12) and Phase 2 through Sprint 30. Its finding: tuned
  [gradient boosting](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-gradient-boosting) is the bar and no quantum or [quantum-inspired](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-quantum-inspired)
  method cleared it. Sprint 31's runs had placeholders in "Experiments
  planned". (Sprint 31.)

## Bottom line

- **Tuned [gradient boosting](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-gradient-boosting) is the bar, and nothing quantum cleared it.**
  On the [credit card dataset of the Universite Libre de Bruxelles](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)
  ([ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)) the four boosting libraries lead and their order is not
  established; on the [fraud detection dataset of the Institute of Electrical and Electronics Engineers Computational Intelligence Society](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)
  ([IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)), split by month, LightGBM is reliably first.
  The [CVQBoost](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-cvqboost) proxy sits below the boosting libraries and above the
  linear models on both.
- **The Phase 1 device null is a formulation result, not a solver
  result.** The continuous CVQBoost objective is convex; the device
  reproduced the exact solve, so the solver could not add anything. The
  one gain at scale came from the weak-learner pool, and an exact
  classical solve of the same pool reproduces it.
- **Comparator hygiene decided more readings than any model did.** An
  unregularized [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) default made one [quantum-inspired](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-quantum-inspired) lane look better
  than it was; [deterministic lanes](#ml2-deterministic-lane) on fixed month folds make paired
  seed tests look stronger than they are; a 0.5% budget on a 3.47% fraud
  rate measures capacity, not models.
- **The frauds models miss look legitimate in the given [features](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-feature).**
  Every model family misses the same frauds, and their nearest
  neighbors are legitimate. More model variety will not catch them; new
  fields might.
- **Outside literature agrees**: no stored result shows a quantum model
  beating a tuned classical model on tabular, imbalanced data, and the
  positive quantum fraud results run on tiny or rebalanced subsets
  against untuned comparators.

## How to read this version

- The evidence tiers, tags and claim rule are those of the plain-terms
  version: our results first, under "What our experiments showed", each
  bullet ending with its tracked source path; outside results second,
  with their EvidenceBasedDB grade. `experiments/src/test_learning_docs.py`
  checks every link, acronym, path and decimal figure.
- Unless stated otherwise: [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) is step-wise average [precision](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-precision) on the
  [test fold](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-test-fold); "reliable" means the entry's preset test rejects at its
  Bonferroni level; seeds are 42 to 51 (10) or 42 to 46 (5).

## 1. Evaluation protocol

**In short:** fixed splits written before any score, step-wise
[AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) and the share of frauds caught within a 0.5% [alert budget](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-alert-budget), paired per-seed tests with a
Bonferroni family, and preset margins for "no worse". Nothing
is weighted by amount or review cost yet.

- **Splits**: [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) is deduplicated (1,081 exact duplicates removed) and
  split 60/20/20 stratified, one split per seed. [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) uses
  rolling-origin month folds: train on all earlier months, choose
  settings on the last training month, test on the next. On [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) the
  split is fixed, so the seed moves only the model
  (`docs/paper/proposal.md`; `experiments/phase2/PREREGISTRATION_DRAFT.md`).
- **Metrics**: test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) (never trapezoidal), [recall](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-recall) at a 0.5% alert
  budget with ties at the cut all flagged, [floor normalization](#ml2-floor-normalization) where fraud
  rates differ, and [TP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tp), [FP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-fp), [TN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tn) and [FN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-fn) at that
  budget for every scored result (the outcome rule in `CLAUDE.md`).
- **Inference**: per-seed paired differences, an exact Wilcoxon
  signed-rank test with 8 or more seeds, a [Bonferroni correction](#ml2-bonferroni-correction) within
  each experiment's family, and equivalence against a preset margin where the
  question is "no worse". Every entry is written before its first score
  (`experiments/phase2/PREREGISTRATION_DRAFT.md`, sections 2, 2a and 2b).
- **What the budget optimizes**: models are trained on log loss and
  ranked; the budget counts frauds in the top 0.5%. At a fixed alert
  count, each extra true positive is one fewer false positive, so
  maximizing [TP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tp) and minimizing [FP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-fp) are the same objective there. No
  result weights rows by amount or by investigation cost. Both
  datasets carry the amount, so a cost-weighted budget is possible;
  it is proposed in section 8.
- **Caveat stated in Phase 1**: seed intervals measure split dispersion,
  not sampling error, because the resplits share rows
  (`docs/paper/proposal.md`, section 2).

## 2. Credit card fraud as a learning problem

**In short:** the frauds every model misses are legitimate-looking in
the given features, and on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) the budget, not the model, sets
most of the misses. The next gain is in new fields (card, customer,
merchant, customer device, product) and in sequences such as card
testing, not in a new learner.

### What it is and what a bank needs

- The scope is [CNP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-cnp) fraud as binary classification in batch evaluation
  (`docs/requirements-matrix.md`, D16).
- The decision runs under a fixed review budget and asymmetric cost; the
  filed proposal names the missing features (merchant, customer device,
  account age), [label](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-label) latency (chargebacks arrive weeks late, so recent rows are
  censored), unmeasured scoring latency, uncalibrated scores and absent
  fairness testing as the gaps between a benchmark and a trial
  (`docs/paper/proposal.md`, sections 1 and 3).
- Explainability was the team's stated deployment bar in Phase 1: a
  weighted vote over small inspectable learners is easier to explain
  than a large boosted model (`docs/RESULTS_MEMO.md`, decision item 4).
  That is a stated position, not a measured result.

- Fields a bank could add (the team lead, 2026-11-06), with what
  [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) already holds: a card key and its history (masked card1 to
  card6; a card-holder key built from them lifted one model, below);
  customer identifiers, the customer's other cards, advertising
  identifiers and their histories (absent); customer address (two
  masked address and two distance fields); product model, quantity,
  price and description (one product code only); merchant identity,
  registry number, parent and channel (absent; email domains only);
  richer customer device data (a type, a description and masked
  identity fields for some rows); and social media text for
  generative models (absent; lawful use not checked). [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) has none of
  these fields.
- Card testing (a small charge, such as $0.50, then $100 or more
  within a day on the same card) is a sequence pattern. It needs a
  card key and time; [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) cannot show it, and [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)'s masked card
  fields can. Not yet tested; proposed in section 8.

### What our experiments showed

- [SIM] [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) missed-by-all frauds sit among legitimate rows: 36 frauds
  missed by all 12 on-split families in every seed against 370 caught in
  every seed; median legitimate share of the 10 nearest training rows 1.0
  against 0.1; 16.2% of caught frauds have mostly legitimate neighbors;
  Mann-Whitney U rejects (p below 1e-20). The simulator check fired first,
  so the comparison can detect a known information limit
  (`docs/phase2/F170_MISSED_NEIGHBORS.md`).
- [SIM] On [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) the missed-by-all share at 0.5% is 81.5% against
  [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)'s 11.2%, but 4 [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) families are compared with 12 [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)
  families, and at 0.5% the [capacity floor](#ml2-capacity-floor) alone is 42.3%. At three times
  each fold's fraud rate the shares are 18.2% and 11.2%. Not shown as a
  feature-richness effect (`docs/phase2/F171_MISSED_IEEE.md`).
- [SIM] Profile of [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) missed rows at 0.5%: ProductCD W 53.0% of
  missed against 7.5% of caught; DeviceType missing 55.4% against 8.5%.
  The groups overlap across seeds, so this is descriptive only
  (`docs/phase2/F171_MISSED_IEEE.md`).
- [SIM] On F108's [fraud simulator](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-simulator), a per-type cascade (one detector per fraud
  type, max of the two probabilities) recalled less within 0.5% than one
  model: mean -0.069, 95% interval -0.126 to -0.013, over 8 seeds
  (`experiments/phase2/results/f158_fraud_types.json`).
- [SIM] The real-data step of that test did not run, because its
  condition was a cascade above one model
  (`docs/sprints/SPRINT_29_VALIDATION.md`).
- [SIM] On the simulator the Bayes classifier's [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) is 0.296 to 0.318:
  scenario 2 (a compromised terminal) is invisible in the observed
  features (`docs/phase2/F108_CEILING_VALIDATION.md`).
- [SIM] Temporal validity on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) (floor-normalized [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc), 5 seeds):
  XGBoost beats [logistic regression](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-logistic-regression) on month 4 by +0.106 [+0.089,
  +0.123] and on month 5 by +0.359; logistic regression falls from 0.337
  to 0.122 while every tree lane holds; XGBoost's month 4 to 5 change,
  +0.038, mixes [drift](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-drift) with one more month of training rows. The
  adversarial control stopped at its cap with early against late [AUC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auc)
  still 0.94 and 0.89 (`docs/phase2/F152_EXP2_RESULT.md`).
- [SIM] Card-holder aggregation helps every [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) lane: [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) rose
  from 0.758 to 0.816 after it (`docs/phase2/F109_TIER1_LADDER.md`).
- [SIM] Cost-weighted budget (F185): at the 0.5% budget's alert count
  (427 on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month 4, 284 on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)), ranking the stored champion
  scores (LightGBM and CatBoost, ten seeds each) by expected loss, score
  times amount, instead of by score: on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) $140,832 caught (95% t
  interval $136,567 to $145,098) against $34,675 ($32,485 to $36,865) of
  $493,821; paired gain $106,157 ($101,562 to $110,753), positive on
  every seed. Frauds caught fall on every seed of both datasets
  ([IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) 400 to 416 by score, 246 to 373 by expected loss). [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)'s
  paired gain is 755 units (-50 to 1,561). Month 4 is one fixed test
  set, so the intervals cover training seeds only; the scores are
  uncalibrated, and a nonlinear calibration changes the expected-loss
  order; TransactionAmt read as dollars is unverified
  (`docs/phase2/F185_COST_BUDGET.md`).

### What outside research says

- The best published [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) test scores in one study ([AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.6699)
  come from a stratified random split, not a temporal one
  (EvidenceBasedDB `han-ieee-cis-best-test-scores-random-split`, low).
- [SMOTE](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-smote) before the split produced near-perfect XGBoost scores, which the
  authors attribute to leakage (EvidenceBasedDB
  `kabane-presplit-inflation`, low).
- With a fixed threshold of 0.5, balancing helped every classifier; with
  an optimized threshold it helped only weak ones, and [SMOTE](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-smote)-like methods
  were not better than random oversampling (EvidenceBasedDB
  `elor-fixed-threshold-balancing-helps-all`, low).
- With a fixed investigation cost, the cost-optimal rule flags a row when
  its score exceeds that cost over the amount (EvidenceBasedDB
  `hoppner-instance-threshold`, high).
- A fraud evaluation set undersampled to about 43% fraud does not carry
  over to real rates (EvidenceBasedDB
  `fraudtransformer-evaluation-set-undersampled`, high).
- The dataset authors' handbook asks for temporal splits with a label
  delay and step-wise average precision
  ([handbook, validation strategies](https://fraud-detection-handbook.github.io/fraud-detection-handbook/Chapter_5_ModelValidationAndSelection/ValidationStrategies.html)).

## 3. Classical machine learning results

**In short:** boosted trees lead on every dataset; the quantum-inspired
proxy sits between them and the linear models; at the 0.5% budget
the seven models are close on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb); one unregularized default and
deterministic lanes decided more readings than any model choice.

### What our experiments showed

- [SIM] [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), 10 seeds, F166's grids: CatBoost 0.8329 (95% t interval
  0.8131 to 0.8527), LightGBM 0.8270, XGBoost 0.8229, [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) 0.8124,
  CVQBoost proxy 0.7925, linear [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) 0.7419, logistic regression 0.7270.
  Of six adjacent pairs, two reject at Bonferroni 0.05 / 6 (exact
  Wilcoxon p 0.0039 each): proxy above [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm), [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) above logistic
  regression (`docs/phase2/algorithms/ULB_COMPARISON.md`).
- [SIM] [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) recall at 0.5% spans only 0.8305 to 0.8589 across the seven;
  the proxy's train-test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) gap is the largest (0.2075), and its tied
  scores flag up to 297 rows against a budget of 284
  (`docs/phase2/algorithms/ULB_COMPARISON.md`).
- [SIM] [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis), 10 seeds, month-4 test: LightGBM 0.5785, [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) 0.5211,
  CatBoost 0.5114, XGBoost 0.4960, proxy 0.4862, [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) 0.3612, logistic
  regression 0.3564. LightGBM above [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) is the one reliable pair with two
  stochastic lanes; XGBoost, [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) and logistic regression are deterministic
  lanes, the same on every seed, so three other "reliable" pairs compare seeds
  with one fixed value (`docs/phase2/algorithms/IEEE_COMPARISON.md`).
- [SIM] [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) recall at the test month's 0.5% budget is 0.1215 to
  0.1389: 427 alerts for 2,962 frauds (`docs/phase2/algorithms/IEEE_COMPARISON.md`).
- [SIM] The adversarial drift control stopped at 20 rounds with [AUC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auc)
  0.9906 on the tuning fold and 0.9450 on the scored fold, so the months
  stay distinguishable after it (`docs/phase2/algorithms/IEEE_COMPARISON.md`).
- [SIM] [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb)'s default `l2_regularization=0` is unstable at 0.17%
  prevalence: mean [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.375, [SD](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-sd) 0.170; 1.0 alone gives 0.804, [SD](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-sd)
  0.022. The default's early stopping halted at 10 or 11 iterations;
  with the L2 term it ran 35-89. F130's "proxy beats [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb)" came from that
  comparator (`docs/phase2/F151_HGB_COMPARATOR.md`).
- [SIM] In 132 primary tests (66 model pairs, 2 subsets) on the stored
  [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) predictions, no interaction interval excludes zero; in every pair
  both models flag at least 776 of 950 test frauds
  (`docs/phase2/F154_WHERE_MODELS_WIN.md`).
- [SIM] An oracle choosing per row between the best proxy and the best
  XGBoost recalls 5.0 points more than XGBoost at 0.5%; the same oracle
  between two XGBoost configurations gives 3.6. Of the gap, frauds
  contribute 0.1 points and legitimate rows 4.4; label-free combinations
  (83.7% and 85.3%) are below XGBoost alone (85.6%)
  (`docs/phase2/F113_ORACLE_GAP.md`).
- [SIM] Protocol replication of the published CVQBoost-[KNN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-knn) 0.8108: our
  lane's mean is 0.760 under the source protocol; the protocol does not
  measurably change it (A minus B -0.014, 95% interval [-0.046,
  +0.019]); stable [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) beats it by 0.082 and 0.033
  (`docs/phase2/F111_LOKE_PROTOCOL.md`).
- [SIM] In Phase 1, fit-time class weighting on matched 6-feature pools
  gave +0.0319 on 10 of 10 seeds, and the optimizer's own contribution
  was +0.0047, below the [MDE](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-mde) of 0.0268 (`docs/paper/proposal.md`).
- [SIM] At a 0.1% review budget in Phase 1, CatBoost caught 59.3% of
  fraud against CVQBoost's 56.5% (`docs/paper/proposal.md`).
- [SIM] [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) rolling-origin [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) for LightGBM was 0.9139 in Phase 1;
  the challenge statement's 0.9459 is a leaderboard figure
  (`docs/paper/proposal.md`).
- [SIM] [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra), 10 seeds per dataset: boosted trees first by mean
  test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) on all four datasets, the proxy fifth or sixth of
  seven. The [RBF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rbf) [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) is reliably above the proxy on
  oilgas_gasturbine (0.8532 against 0.8394) and telecom_churn (0.8441
  against 0.7254); exact Wilcoxon on adjacent pairs, Bonferroni 0.05 / 6
  (`experiments/phase2/results/f157_spectra_algorithms_rbf.json`).
- [SIM] F246 (Sprint 38, exploratory): TabICLv2 and TabPFN v2, run
  locally, on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month 4. TabICL's context (2,000 or 5,000 rows)
  and feature count (top 50 or 100 by mutual information) were chosen on
  month 3; TabPFN v2 ran one fixed setting on a weighted 10,000-row
  sample of month 4. Mean month-4 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) over seeds 42-44: TabICL 0.491,
  TabPFN v2 0.332, against LightGBM's 0.5785 (F174). TabICL reaches the
  proxy (0.4862) by P2-A35's margin rule, but its seeds 42 and 43 differ
  by 0.011, more than the 0.005 margin, so the margin cannot separate
  them. TabICL chose the grid's edge on every seed. Recall at 0.5%:
  0.132, against LightGBM's 0.1389 (`docs/phase2/F246_TFM.md`,
  `experiments/phase2/results/f246_tfm.json`).
- [SIM] F253 (Sprint 38, exploratory): our lanes under published
  protocols (two stopped at the 7.5-hour cap). Han and Wu's stratified random
  60/20/20 split of [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis), 8 seeds: LightGBM mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.777,
  above their LightGBM (0.6480) by +0.129 (t interval +0.110 to +0.149)
  and above their fusion (0.6699) by +0.108 (+0.088 to +0.127); the
  proxy (0.709) is above the fusion too (+0.039, +0.018 to +0.061). Our
  F174 features include entity-key aggregates theirs lack; on a random
  split these may carry card identity across the split, so part of the
  margin may be that, not modeling (our inference, not tested). Uddin's
  stratified random 72/8/20 split of the same data, 10 seeds: LightGBM
  0.776, below their LightGBM (0.874) by 0.098 (-0.112 to -0.084); the
  proxy 0.708. Every seed chose our grid's edge (63 leaves, rate 0.1),
  and we keep 180 to 187 features against their 432, so tuning and
  features are both open causes. Uddin's 72/8/20 split of [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) with duplicates kept, 6 seeds: CatBoost 0.859,
  not separated from Uddin's XGBoost (0.874; -0.015, -0.045 to +0.015)
  or the vendor's TabPFN-4 figure (0.8884)
  (`docs/phase2/EXTERNAL_BEST.md`,
  `experiments/phase2/results/f253_ieee_hw.json`,
  `experiments/phase2/results/f253_ieee_uddin.json`,
  `experiments/phase2/results/f253_ulb_uddin.json`).

### What outside research says

- On nine tabular datasets, classical kernel [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm)s beat the best quantum
  kernel [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) on 8 of 9; with 16 paired seeds classical kernels were
  significantly better on 6 of 7 (EvidenceBasedDB
  `qksvm-classical-kernels-better-on-uci-tabular`, low).
- Under training-fold rebalancing, CVQBoost's [AUC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auc) on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) is below
  XGBoost's in every row but one (one oversampling method at ratio 1.0) in QCi's own fraud
  paper (EvidenceBasedDB `cvqboost-vs-xgboost-auc-under-balancing`, low).
- The same paper says the weighted features could explain decisions but
  did not examine it (EvidenceBasedDB `emami-explainability-not-examined`,
  high).
- A tabular foundation model ([TFM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tfm)) is pretrained once, typically on
  millions of synthetic tables, and returns probabilities for an unseen
  table in one forward pass, with no gradient steps and no
  hyperparameter search (EvidenceBasedDB `mancilla-tfm-definition`,
  high).
- One public credit benchmark gives every model the same 2,000
  training and 1,000 validation clients and scores once on a frozen
  4,500-client test set, with three seeds and
  [paired bootstrap intervals](#ml2-paired-bootstrap) against XGBoost (EvidenceBasedDB `mancilla-underwritebench-protocol`,
  high). Its author states that the [TFM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tfm) edge has not been measured at
  production training sizes (EvidenceBasedDB
  `mancilla-scale-not-measured`, low), and that a quantum credit claim
  without a [TFM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-tfm) baseline is incomplete (EvidenceBasedDB
  `mancilla-quantum-baseline-incomplete-without-tfm`, low). Our [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)
  training fold is about 410,600 rows, far above that regime (our
  reading, from `docs/phase2/F239_TFM_INTAKE.md`).

## 4. Ceilings: how much is left to find

**In short:** one estimator recovers the known lowest possible error on
the simulator. On [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) it puts the floor near 25 errors per 1,000
against the model's 29, under a calibration warning; on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) it is not
usable.

### What our experiments showed

- [SIM] On F108's simulator (known [Bayes error](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-bayes-error) 0.0060-0.0063), the
  default [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) plug-in overstated the Bayes error by 5-12% and recovered
  on 2 of 5 seeds; no method was validated
  (`docs/phase2/F108_CEILING_VALIDATION.md`).
- [SIM] [Isotonic calibration](#ml2-isotonic-calibration) did not move the main-arm estimate: the
  calibrated and uncalibrated plug-ins differ by less than 0.0002 on every
  seed (`docs/phase2/F114_CALIBRATED_PLUGIN.md`).
- [SIM] LightGBM with 4,095 bins and no early stopping recovers on 5 of 5
  seeds on the main arm (seed 42: 0.00609 against 0.0061); [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) without
  early stopping on 4 of 5. Recovering the Bayes error is not ranking like
  the Bayes classifier: LightGBM's test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) is 0.282 to 0.300 against a
  Bayes [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) of 0.296 to 0.318 (`docs/phase2/F169_PLUGIN_BINS.md`).
- [SIM] F169's plug-in, re-run at a lower learning rate, on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month 4:
  0.0254 (0.0232 to 0.0276) against an achieved error of 0.0293, with a
  calibration warning; the shuffled-label check passed. [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb): 0.00016,
  not a usable ceiling
  (`experiments/phase2/results/f114_real_ceiling_lr05.json`).

## 5. The quantum-inspired lane as a model

**In short:** the Phase 1 device null is a formulation result; the one
gain at scale comes from three-feature learners, which an exact
classical solve reproduces; no fix took the proxy above [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb); its
classical pool build is the cost that grows fastest.

### What our experiments showed

- [HW] Phase 1 confirmatory endpoint: CVQBoost on [Dirac-3](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3) 0.7671 minus
  matched-13 CatBoost 0.8070 is -0.0399 (interval -0.0571 to -0.0227), 9 of 10
  seeds negative (`docs/paper/proposal.md`).
- [HW] Device minus exact solve of the same objective: -0.0010 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc),
  weight cosine 0.975 to 0.999 (`docs/paper/proposal.md`).
- [HW] The 833-variable order-3 arm gained +0.0256 over the matched
  91-variable arm on 10 of 10 seeds (absolute 0.7928); feature count and
  order moved together, so it is confounded
  (`docs/paper/proposal.md`).
- [HW, SIM] An exact solve of a rebuilt pool of that arm differs from the
  device by +0.0002 (Wilcoxon p = 0.92; t-interval -0.0013 to +0.0018),
  so the device accounts for at most a small part of the gain; the step
  comes from schedule 3's three-feature learners
  (`docs/phase2/F144_PROXY_TWIN.md`).
- [SIM] F112 removes the confound on the [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) proxy, 10 seeds. P1 holds:
  order 2 to 3 at k=13 adds +0.0245 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc), 97.5% interval [+0.0184,
  +0.0304], exact Wilcoxon p = 0.00195. P2 holds: k 13 to 17 at order 2
  adds +0.0001, 97.5% interval [-0.0034, +0.0037], equivalent to zero
  within 0.005 (`experiments/phase2/PREREGISTRATION_DRAFT.md`,
  `docs/sprints/SPRINT_27_SUMMARY.md`).
- [SIM] On [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra) cells, [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) and [GA2M](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-ga2m) beat the proxy on 5 of 5 seeds
  each on all three cells (`docs/F100_CLASSICAL_BAR.md`).
- [SIM] Laplace-smoothed soft votes help on 15 of 15 cells (+0.074 on
  energy_steel) and bring the proxy to parity with [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) there only
  (+0.011); multi-sample ensembling adds +0.0014
  (`docs/phase2/F20_SOFT_VOTES_RESULT.md`).
- [SIM] `min_samples_leaf=20` lifts the proxy on energy_steel from 0.902
  to 0.973, level with [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb)'s 0.965; the later sweep found no leaf value
  that beats [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) with an interval excluding zero on any dataset
  (`docs/phase2/SPECTRA_IMPROVEMENT_RESEARCH.md`).
- [SIM] Inside [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra)'s pocket, over 10 seeds, XGBoost beats the proxy
  on energy_steel by 0.024 and on oilgas_gasturbine by 0.011; telecom's
  proxy lead over [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) (+0.013, p = 0.16) is not reliable
  (`docs/phase2/F162_IN_POCKET.md`).
- [SIM] The pocket indicator is predictable from the phase features at
  [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) 0.93-0.99, so a router keyed on it is not independent of the
  specialist (`docs/F101_IN_POCKET_PROVENANCE.md`).
- [SIM] The pool build grows faster than linearly in rows: log-log
  slope 1.40 [1.35, 1.45] at 91 variables and 1.44 [1.38, 1.49] at 833;
  [Hamiltonian](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-hamiltonian) construction is about linear (0.93 and 0.95) and the solve
  is flat in rows. Scope: [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), the serial full-pair pool build, 17,023
  to 170,235 rows; a parallel build, other models and other datasets
  were not measured (`docs/phase2/F110_SCALING.md`).
- [SIM] Experiment 5: no ProductCD segment accepted for the proxy or for
  [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb); on C, R, H and S recall at the budget saturates, so the edge is
  0 or below by construction (`docs/phase2/EXP5_ROUTER.md`).
- [SIM] Experiment 5b's saturation check (F197, Sprint 34): on the
  champion's stored month-4 scores only, the old measure saturates on
  C, R, H and S on every seed, and in-segment average precision leaves
  room for the 0.01 minimum edge on every segment: the champion's
  highest in-segment value on any seed is 0.7555, below the 0.99 the
  edge needs. No proxy or [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) score was read and no edge was computed;
  the run waits for approval of its entry
  (`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`).
- [SIM] Experiment 5b's run (F197, Sprint 36, exploratory): the proxy
  is accepted on segment S only, with mean in-segment average-precision
  edge +0.183 over LightGBM and edge minus control +0.295, 99% interval
  [0.248, 0.341]; below the champion on C, R and H; [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) accepted
  nowhere. The entry predicted no acceptance, so its [falsifier](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#def-falsifier) fired and
  the run is exploratory. An independent review found that the control
  half of the rule passes [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) on C, R and H, that the 10 seeds share
  the same 86 S frauds (a cluster bootstrap, outside the entry, gives
  [-0.0013, 0.39]), and that the gain lies below the budget's top
  ranks (`docs/phase2/EXP5B_ROUTER.md`).
- [SIM] F238 (Sprint 37, exploratory): segment S on held-out months,
  under P2-A18's fixed rule (mean edge at least 0.01 and the 99% cluster
  interval's lower end above 0). Month 5 (2,925 S rows, 138 frauds, 579
  card-address clusters): mean in-segment [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) edge +0.0831, positive
  on 10 of 10 seeds (seed 99% interval 0.0586 to 0.1076), but the 99%
  cluster interval is -0.0394 to 0.2265, so the rule fails. Month 6
  (185 rows, 29 frauds): -0.1650, negative on every seed. Inside the
  global 0.5% budget on month 5 the champion catches a mean 29.1 S
  frauds to the proxy's 20.2, and it leads recall at 0.5% and 5% on
  both months. All 20 refits reproduced F174's month-4 scores exactly.
  Routing S to the proxy is closed (`docs/phase2/F238_S_HELDOUT.md`,
  `experiments/phase2/results/f238_s_heldout.json`).
- [SIM] F240 (Sprint 37, exploratory): Experiment 3's equal-weight
  cardinality form (binary x, exactly m learners) is non-convex on 3 of
  6 instances, and P2-A19's rule is met there, but there the best energy
  beats greedy by only 1.7e-6 to 6.1e-5, and annealing or swap descent from
  greedy reaches it in seconds. Month-5 recall at 0.5%, best against
  greedy: 0.143 against 0.137, 0.189 against 0.172, and 0.127 against
  0.127. On the convex instances the rounded relaxation's selection can
  score above the lowest-energy one (0.138 against 0.126), so a lower
  energy does not always catch more fraud
  (`docs/phase2/F240_NONCONVEX.md`).
- [SIM] F231 (Sprint 37, exploratory): averaging J and C over three
  overlapping windows (days 90-149) instead of the latest window (days
  120-149) changes every selected support on all six instances, for
  greedy, swap search and the emulator, but moves month-5 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) by
  under 0.001 on average (greedy 0.0009, swap search 0.0008, emulator
  0.0007), higher on 3 or 4 of 6 against a lead threshold of 5. No
  evidence either way; single-window selection stays
  (`docs/phase2/F231_WINDOWS.md`).
- [HW] F204 and F206 (Sprint 37, exploratory): the proxy's pool fitted
  on Dirac-3S instead of the exact solver. [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) (833 learners, seeds
  42-51): mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) of device minus exact -0.00013, 95% t-interval
  -0.00019 to -0.00007, inside the +/-0.005 margin, with every unit
  failing A31's resolution screen. [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra) (298 to 833 learners, four
  datasets, 10 seeds each): every interval far inside the margin, the
  largest single-seed difference 0.000277. So the comparison pages'
  proxy rows stand for the device on both families; this is
  correctness on a [convex problem](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-convex-problem), not a benefit
  (`docs/phase2/F204_DEVICE.md`, `docs/phase2/F206_DEVICE.md`).
- [HW] F161 and F143 (Sprint 37, exploratory): B4's in-segment cells on
  Dirac-3S. The device fit matches the classical optimum (weight cosine
  at least 0.999986), and the in-segment edge against the matched
  random control is negative on all 8 scoreable units: -0.03 to -0.14
  [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) on telecom_churn, -0.17 to -0.22 on oilgas_gasturbine.
  Restoring telecom's dropped feature `age` (969 variables) leaves the
  edges negative. The in-segment lane closes on both device
  generations (`docs/phase2/F161_B4_DEVICE.md`).
- [SIM] F250 (Sprint 38, exploratory): the equal-weight cardinality form
  solved to a certified optimum by [SCIP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-scip). On F240's six [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)
  instances every gap closes and F240's heuristics were already optimal.
  On ten [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) pools of 833 learners every solver reaches the same
  energy, -0.92, with different selections: mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.473 for
  [SCIP](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-scip)'s optimum (the last 25 learners in the list, on all ten seeds)
  against 0.772 for annealing's. Recall at exactly the 0.5% budget, ties
  broken at random: 0.589 against 0.820. The objective is flat, so which
  optimum a solver returns is arbitrary, and that choice decides the
  test score (`docs/phase2/F250_EXACT.md`,
  `experiments/phase2/results/f250_exact.json`).
- [HW, SIM] F256 (Sprint 38, exploratory): QCi's 2024 QBoost note (Dirac-3,
  [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), a balanced subsample, QBoost and XGBoost both [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) 0.87)
  repeated with the exact proxy on seeds 42-51, on two subsamples drawn
  from the training fold (every fraud plus as many non-frauds, 568 rows;
  and 3,000 rows), each scored under the note's 80/20 protocol and on the
  untouched real-rate test fold. QBoost minus XGBoost [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) (95% t
  interval over seeds) is below 0 for all 18 pool, subsample and test-set
  combinations. XGBoost's mean [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) under the note's protocol is 0.976
  and 0.983. At the real rate on the balanced
  subsample, not reliably, the union pool's mean [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) (0.695) is above XGBoost's (0.661): a description
  only, outside the entry's metric. On Dirac-3S (the logistic pool, 435
  variables, 6 of 10 seeds, stopped at its cap) the device equals the
  exact solve (largest weight gap 5.0e-5) and is below XGBoost on both
  test sets (`docs/phase2/F256_QCI_NOTE.md`,
  `experiments/phase2/results/f256_qci_note.json`,
  `experiments/phase2/results/f256_device.json`).
- [SIM] F193 (Sprint 38, exploratory): the tuned CVQBoost FourierWall2
  configuration on the [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-spectra) pockets (proxy, XGBoost [weak learners](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ml-weak-learner),
  schedule 3, lambda = 2 x n_train). On the published seed and a 70/30
  split: 2 of 7 in-pocket wins on [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) and on [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc), against the
  published 5 and 6 of 7. Over seeds 42-51 (60/20/20, exact Wilcoxon at
  0.05 / 7), no cell is reliably above XGBoost on in-pocket [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) and
  four are reliably below. telecom_churn `target` leads over 20 seeds
  (+0.025 against XGBoost, +0.021 against tuned [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb)), but by +0.006 on
  seeds 52-61 against +0.045 on 42-51. At lambda = 20 x n_train the
  proxy's in-pocket train-test gap did not fall (0.178 to 0.181), so
  that step did not test memorizing
  (`docs/phase2/F193_POCKET_REPEAT.md`,
  `experiments/phase2/results/f193_pocket_repeat.json`).

## 6. Quantum machine learning

**In short:** every quantum learner we simulated was matched by a
classical copy, including a circuit with [superposition](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-superposition),
[entanglement](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-entanglement) and [interference](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-interference) together. Simulability turns on non-Clifford gates,
not on those three properties.

### What we know for sure

- A quantum learner gains only where its function class fits the data
  better than a classical model of the same order and size, or where it
  is cheaper at equal quality. Our tests compare each quantum lane with
  its [classical twins](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-classical-twin) on identical features and splits.

### What our experiments showed

- [SIM] An 8-qubit sandwich-encoded circuit on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) phase features, 8
  seeds: circuit 0.699, [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) 0.719, [GA2M](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-ga2m) 0.705, [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam) 0.704, [RFF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rff) 0.673,
  logistic regression 0.662, joint twin 0.625. [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) minus circuit +0.0203
  [-0.0110, +0.0487], p = 0.195; [RFF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rff), logistic regression and the joint
  twin are below it. Inconclusive at 99 test positives
  (`docs/phase2/F106_DEQUANTIZATION.md`).
- [SIM] That circuit needs about 10,000 [shots](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-shot) per row to stay within
  0.005 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) of exact; shot [noise](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-noise) reorders a few positives and moves
  [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) by several points (`docs/phase2/F107_SHOT_BUDGET.md`).
- [SIM] The [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra) Tier 1 screen reproduces on [UCI](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-uci) steel ([GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam) 0.914
  against 0.94) and says "candidate" on 32 of 35 runs, fraud included,
  so it does not refuse fraud (`docs/phase2/F103_TIER1_CHECK.md`,
  `docs/phase2/F109_TIER1_LADDER.md`).
- [HW] A [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) on Dirac-3 scored a mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) of 0.212 against
  CVQBoost's 0.767 on the same data (`docs/B4_B5_HARDWARE_RESULT.md`).
- [SIM] F106's circuit on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) month 4, eight seeds: dequantized.
  [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam) and [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) are no worse within the 0.005 margin on the test-row
  interval. A t interval over the eight per-seed deltas crosses the
  margin, so the outcome is not shown across training draws
  (`docs/phase2/F157_QNN_IEEE.md`).
- [SIM] That circuit has all three properties: data-dependent Y rotations
  (superposition), a ring of Z-Z couplings (entanglement) and a readout that depends
  on amplitude interference, with non-Clifford rotation angles. At 8
  [qubits](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-qubit) it is exactly simulable by statevector, and on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) it is
  dequantized (`experiments/phase2/src/f106_dequant.py`,
  `docs/phase2/F157_QNN_IEEE.md`).
- [HW, SIM] F207 (Sprint 37, exploratory, emulated): B5's [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm)
  (sign-augmented primal, 13 features, 27 variables) with the device
  replaced by the Dirac-3 emulator, seeds 42-51: mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.300
  (t95% 0.203 to 0.397), against 0.2213 for B5's device rows on the same
  seeds. The interval's lower end is below the device level and 6 of 10
  seeds beat their device row, so no reliable gap is claimed. The
  emulator equals the exact optimum on 10 of 10 seeds, and the optimum
  is a vertex: all weight on one negated feature (-V3 on 8 seeds, -V12
  on 2), a one-feature ranking with recall 0.267, 0.532 and 0.752 at the
  0.1%, 0.5% and 5% budgets. The recomputed mutual-information feature
  lists drifted from B5's on 7 of 10 seeds; rerun on B5's recorded
  lists, every score is identical
  (`docs/phase2/algorithms/ULB_QSVM_EMULATED.md`,
  `experiments/phase2/results/f207_qsvm_emulated.json`).
- [SIM] F224 (Sprint 37, exploratory): a Riemannian, measurement-free
  model on F157's 8 encoded [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) features, month 4, seeds 42-46:
  mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.128 (encoding A) and 0.126 (encoding B, with a
  Z-Z ring), against 0.175 for F106's circuit and 0.129 for logistic
  regression on the same rows; mean test [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) 0.630 and 0.627. The
  loss fell at every step, but only from 0.50 to between 0.433 and
  0.464 in 60 steps, and was still falling, with the chosen step size
  at the top of its grid (1.0). It is undertrained, so whether the 8
  features are the limit is not settled (`docs/phase2/F224_RIEMANNIAN.md`).
- [SIM] F244 (Sprint 37, simulated): five exact local simulators match
  the NumPy reference for F106's circuit at fidelity 1 within rounding,
  and seven noiseless cloud shot runs stay within a 5-standard-error
  sampling bound, all at zero cost. IonQ's simulator returns counts
  closer to exact than sampling allows (total variation distance 0.005
  at 8,192 shots, against Aer's 0.058); we infer it adds little or no
  shot noise, so it is not used where shot noise is the question
  (`docs/phase2/F244_SUITE.md`).
- [SIM] F245 (Sprint 37, simulated): no exact optimizer removes a
  two-qubit gate from F106's circuit (48 kept); Qiskit level 1 cuts the
  total gate count from 456 to 216 (53%), every removed gate a one-qubit
  gate. Qiskit Machine Learning, sQUlearn,
  PennyLane 0.45.1 and Qiskit 2.6.3 declare `numpy>=2.0`, so the
  repository's `numpy<2.0` pin blocks them; no [QML](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qml) framework was added
  (`docs/phase2/F245_OPTIMIZER.md`, `docs/phase2/F245_QML_PACKAGES.md`).
- [HW] F208 (Sprint 37, exploratory): B5's [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) on Dirac-3S, seeds
  42-51. Device test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) equals the exact solve's on every seed, mean
  0.300 (95% t-interval 0.203 to 0.397), against 0.2213 for B5's
  Dirac-3 rows on the same seeds. So B5's shortfall was the older
  device's. The optimum is a one-feature vertex, so the model is a
  one-feature ranking and the match is not a benefit
  (`docs/phase2/F208_QSVM_DEVICE.md`).
- [SIM] F116 (Sprint 38, exploratory): F106's 8-qubit circuit on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)
  with every ring angle of its two-qubit rotations held at 0 (a product
  state; the same code, seeds, batches and 750 steps), against the
  stored entangling circuit, seeds 42-49. Entangling minus product, test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc):
  +0.037 (paired stratified bootstrap 95% +0.016 to +0.055), ahead
  on 8 of 8, so P2-A38 reads "entanglement helps". The entangling circuit (0.699) is
  level with
  F106's [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam) (0.7039), which has no pairwise terms; the
  product circuit (0.662) is level with logistic regression (0.6619). [AUROC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auroc) does not separate the
  two (`docs/phase2/F116_ENTANGLE.md`,
  `experiments/phase2/results/f116_entangle.json`).
- [SIM] F252 (Sprint 38, exploratory): F224's shape-free model
  (encoding A, [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)) trained at the one grid step under Theorem 7's
  sufficient bound (s < 0.5 with xi = 1, so step 0.3) until the loss
  falls by less than 1e-4 over 20 steps, or 600 steps. Four of five
  seeds hit 600 steps with the loss still falling (1.6e-4 to 2.9e-4 per
  20 steps). Mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.138, against F106's circuit (0.175); one
  seed (0.181) is above it. The entry read
  literally gives "No"; its closing branch is not applied because the model
  had not converged, a choice made after the result (`docs/phase2/F252_TRAINED.md`,
  `experiments/phase2/results/f252_trained.json`).

### What outside research says

- No exponential [quantum advantage](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-quantum-advantage) is known for purely classical data
  (EvidenceBasedDB `cerezo-no-known-exponential-advantage-classical-data`,
  high).
- Quantum [PAC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-pac) sample complexity equals classical up to constants
  (EvidenceBasedDB `ciliberto-quantum-pac-sample-complexity-equivalent`,
  high).
- Generalization error is bounded by about sqrt(T log T / N) for T
  trainable gates and N points (EvidenceBasedDB
  `caro-generalization-error-sqrt-t-over-n`, low).
- Any variational model with a general encoding can be written as a
  matrix product state, a tensor network model (EvidenceBasedDB `vqml-is-mps-theorem`,
  high).
- Fidelity kernels with low-entangling circuits can be simulated
  classically (EvidenceBasedDB
  `fidelity-kernels-classically-simulable-limit`, high).
- A circuit of [Clifford gates](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-clifford-gate) only, which can use superposition,
  entanglement and interference, is classically simulable
  (EvidenceBasedDB `dz-lg-clifford-simulable`, low); simulation cost
  grows exponentially with the number of non-Clifford operations
  (EvidenceBasedDB `cited-nonclifford-cost-magic`, low).
- Kernel bandwidth was the most important hyperparameter in one study
  (EvidenceBasedDB `bandwidth-most-important-hyperparameter`, low).
- The fraud kernel study reporting a 15% average-precision separation at
  20 [qubits](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-qubit) used 500 subsampled transactions with 25 frauds
  (EvidenceBasedDB `quantum-kernel-ap-separation`, low;
  EvidenceBasedDB `dataset-and-simulation-setup`, high).

### Candidate algorithms

- [QUBO](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qubo) feature or [learner selection](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-learner-selection) built from statistics accumulated
  over the rows; the final model stays classical, and the [QUBO](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qubo)'s size
  does not grow with the data.
- Projected or landmark [quantum kernels](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qml-quantum-kernel), each beside a random Fourier
  feature and tensor-network surrogate.
- Small trained circuits on low-dimensional phase features, beside
  [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam), [GA2M](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-ga2m), the joint twin and [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb).

### Experiments that would show what quantum machine learning can do

- The circuit-against-twins test at a test-positive count large enough
  to decide equivalence at a 0.005 margin (Sprint 31's [QNN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qnn) run).
- An equal-feature ablation, so a quantum-selected subset is compared
  with classical lanes on the same subset.
- A selection problem with a gap below greedy larger than the device's
  resolution, then a device run against the best classical solver.
- A circuit with many non-Clifford gates, beyond exact simulation
  cost, against classical twins on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) and [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra)'s
  `target` label (proposed, section 8).

## 7. Experiments planned (Sprints 31 and 32)

**In short:** Sprint 31 ran all six. None found a quantum advantage;
F114 gave a first [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) ceiling with a calibration warning; the two
device runs tested size and a setting, not accuracy. Sprint 32 ran two
with no device time: F185 (a cost-weighted budget) and F188 (a rounding
test).

Sprint 31 ran these. Each entry is in `experiments/phase2/PREREGISTRATION_DRAFT.md`, written
before its run. Each result, dated, is under its entry. The
six-experiment frame is in `docs/phase2/PHASE2_POC_PLAN_DRAFT.md`.

- **F114, the ceiling on real data** (F108 entry, amendment of
  2026-11-05): F169's LightGBM plug-in on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) (F166's split) and [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)
  (F174's folds), seeds 42-51, with a shuffled-label arm first that must
  sit at the no-information level; if it fails, the real-data values are
  plug-in values only, never ceilings.
  - Result, 2026-11-05: the shuffled-label check failed (estimate 0.0011
    against a test fraud rate of 0.0017, margin 0.0005), and at learning
    rate 0.1 the estimator did not fit [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) on any of nine seeds (test
    [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.002 to 0.327). No ceiling is reported; the check may reflect
    the collapse rather than the method. The next step is Sprint 31 D11
    (`experiments/phase2/results/f114_real_ceiling.json`).
  - Result of the re-run at learning rate 0.05, 2026-11-05 (D11
    option 1): stage 1 recovered on 5 of 5 seeds on every arm; the
    shuffled-label check passed (0.00118 against 0.00167, margin
    0.0005). [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) plug-in 0.0254 (0.0232 to 0.0276)
    against an achieved error of 0.0293; [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) 0.00016 (0.00010
    to 0.00022) against 0.00111. Both carry the calibration warning;
    the [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) figure is not a usable ceiling, and three [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb)
    seeds still fit badly (train [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) 0.887, 0.624, 0.925)
    (`experiments/phase2/results/f114_real_ceiling_lr05.json`).
- **F157 [QNN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qnn) part** (F106 entry, amendment of 2026-11-05): the same
  circuit and six twins on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)'s month-4 fold, about 2,962 test
  positives, 295 training positives and 6,000 negatives, seeds 42-49. It
  can decide "dequantized"; "circuit ahead" may stay out of reach for the
  three widest twins.
  - Result, 2026-11-05: **dequantized.** [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam) (twin minus circuit
    +0.0047, 99.17% interval +0.0007 to +0.0092) and [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) (+0.0193,
    +0.0139 to +0.0247) are no worse within the 0.005 margin; the circuit
    is ahead of logistic regression, the joint 3-way twin and [RFF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rff). The interval
    resamples test rows; across seeds [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) is ahead on 5 of 8
    (Wilcoxon p 0.109) (`experiments/phase2/results/f157_qnn_ieee.json`).
- **F157 [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra) part**: F166's seven algorithms and grids on
  energy_steel, oilgas_gasturbine, telecom_churn and maintenance_ai4i,
  with in-pocket and out-of-pocket [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) as secondaries.
  - Result, 2026-11-05: boosted trees first by mean test [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc) on every
    dataset; the proxy fifth or sixth of seven. Reliable adjacent pairs
    (exact Wilcoxon, Bonferroni 0.05 / 6): the proxy above logistic
    regression on energy_steel, oilgas_gasturbine and telecom_churn; the
    [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) above the proxy on oilgas_gasturbine (0.8532 against 0.8394)
    and telecom_churn (0.8441 against 0.7254); LightGBM above the proxy
    on maintenance_ai4i (0.6148 against 0.5387). The [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm) lane is
    the [RBF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rbf) form the entry's rule kept on all four datasets, scored
    under the entry's amendment of 2026-11-05. On energy_steel seed 42 its
    scores carry no ranking on validation and do on test; not explained
    (`experiments/phase2/results/f157_spectra_algorithms_rbf.json`).
- **Experiment 5, segment routing**: on F174's stored month-4 scores, is
  any ProductCD segment accepted for the proxy (mean in-segment recall
  edge at least 0.01 and a 99% interval of segment minus matched-control
  edge above 0)? [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) is checked first in the proxy's place; the
  prediction is that no segment is accepted.
  - Result, 2026-11-05: no segment accepted for the proxy or for [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb).
    W cannot be matched; on C, R, H and S the champion's in-segment alerts
    are all frauds, so recall at the budget saturates and edges are 0 or
    below by construction. The minimum-edge clause, not the interval,
    kept [HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb) out on C and R (`docs/phase2/EXP5_ROUTER.md`).
- **F155, the [Dirac-3S](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#qc-dirac-3s) size limit**: one 1,350-variable job; accepted
  only if the solution has 1,350 entries. No accuracy is read.
  - Result, 2026-11-05: accepted; 1,350 entries returned, 6.0
    metered seconds. The pool failed the resolution screen, so the
    probe tests acceptance only, by design
    (`experiments/phase2/results/f155_variable_ceiling.json`).
- **F95, relaxation schedule 4**: four fits; the solver gap against the
  exact optimum. No accuracy is read.
  - Result, 2026-11-05: no change on the two fits with a schedule-2
    twin on the same device, whose pools fail the resolution screen,
    so the test is weak; the two 45-variable fits have only Dirac-3
    history and are not compared. 67.0 of 120 metered seconds
    (`docs/phase2/F95_SCHEDULE4.md`).

Sprint 32 ran two more, zero metered seconds, each entry written in the
same file before its run. No Sprint 33 run is preregistered yet.

- **F185, a cost-weighted budget**: at k = the 0.5% budget's count,
  ranking by s x A against ranking by s, on the stored [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) CatBoost (F166)
  and [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) LightGBM (F174) scores, ten seeds; review costs of 5, 10
  and 25 per alert for net savings; Hoppner's rule s > c / A as a
  second reading.
  - Result, 2026-11-09: on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) about four times the dollars caught,
    every seed; on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) an interval that includes zero. Frauds caught
    fall on both. Hoppner's rule raises far more alerts than the budget
    on [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) and fewer on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb); on uncalibrated scores that count is not
    a staffing figure (`docs/phase2/F185_COST_BUDGET.md`).
- **F188, the rounding test**: F176's six [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) selection instances
  rounded to the device's 200:1 resolution. No model is scored.
  - Result, 2026-11-09: the rounded problem's answer, scored on the
    real objective, is worse than greedy on all six; see the quantum
    computing expert version's section 3 (`docs/phase2/F188_ROUNDING.md`).
    The team lead decided (Sprint 32 D4, 2026-11-13; made testable by Sprint 33 D6, 2026-11-17): F25 stays on hold until, on F176's six instances at 200:1, the rounded problem's pick beats greedy's selection solved the same way (on the rounded problem, scored on the real one) by more than 1e-6 on at least one instance. On three of the six the pick is greedy's own selection, so only three can pass. The check needs no device time and runs after the preregistration is filed (Sprint 33 D12) (`docs/sprints/SPRINT_33_DECISIONS.md`).

**Sprint 33 (2026-11-16): the preregistration ready to file.** No
experiment ran. `experiments/phase2/PREREGISTRATION_DRAFT.md` now gives
each section 6 entry a state at filing (Run, Partly run, To run) and its
result document; Experiments 3 and 6 are partly run. It is filed without
the program's brief, on assumptions A1 to A12 in
`docs/phase2/PHASE2_POC_PLAN_DRAFT.md`; the filing date and venue are
not set. `experiments/src/test_phase2_prereg_draft.py` keeps it
consistent through review; the byte lock comes at filing.

**Sprint 34 (2026-11-22 to 2026-11-23): the first work after filing.**
Zero metered seconds. Each entry is in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, written before its
run; the filed text is locked, and the text sent on 2026-11-18 is kept
as `experiments/phase2/PREREGISTRATION_SUBMITTED_2026-11-18.md`.

- **[Outcome blocks](#ml2-outcome-block) at a tighter budget**: every new scored result now
  also records confusion counts and recall at a 0.1% alert budget,
  beside the 0.5% budget, as the filed section 2 required before the
  first scored result after filing.
- **Experiment 5b, segment routing with average precision** (entry
  P2-A3): Experiment 5's design with in-segment average precision in
  place of recall at the budget, which saturated; the same arms,
  control, router criterion and five-segment Bonferroni family. The
  prediction is that no segment is accepted.
  - Saturation check, 2026-11-22: room on every segment (section 5).
  - Run, 2026-12-01: S accepted for the proxy, so the prediction failed
    and the run is exploratory (section 5). A held-out check on a later
    month with an interval over fraud clusters is carded (F238).
- **Experiment 3's release rule and F198**: no model is scored; the
  rule is met on one instance by a difference of about 6 parts per
  million between two rounded solutions, and the device arm stays on
  hold (detail in the quantum computing expert version).

**Sprint 35 (2026-11-29): the 5% budget, the learning rule and the
emulator arm.** Zero metered seconds; entries P2-A9 to P2-A12 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`.

- **A 5% budget in every outcome block** (P2-A9): the candidate pool a
  fraud team re-ranks, beside 0.5% and 0.1%.
- **Experiments run for what they teach** (P2-A10): a learning question
  first; an unmet rule labels a run exploratory, and an exploratory
  result is never claimed as a benefit.
- **F25's emulator arm** (P2-A11, result P2-A12): each selection
  scored on the next month for the first time.
  - Result, 2026-11-29: worse than greedy in the objective on all six
    instances. Scores of the form clip((w'H + 1)/2) put most test rows
    at the floor of 0 (or just above it), so at 5% the tie rule flags every row in 10 of 24
    selections, and flagged counts differ by method at 0.1% and 0.5%.
    One month, no interval: no detection finding
    (`docs/phase2/F25_EMULATOR.md`). How the block reports such ties is
    Sprint 35 D3.

## 8. Experiments not yet planned

**In short:** ideas, not scheduled work: the store's ranked list, then
the team lead's review (2026-11-06), proposed for the backlog as
Sprint 31 D18.

From EvidenceBasedDB's memo `docs/spikes/F118_WHAT_THE_STORE_SAYS.md`
(in that repository), ranked there by cost and decisiveness; none is
scheduled here.

- Equal-feature ablation on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb) and [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis): give every classical lane
  the proxy's 17 features.
- A classical surrogate (random Fourier features, a matrix product state or a spectral
  tensor network) for any quantum kernel lane.
- Kernel concentration against qubit count (2 to 14) and bandwidth on
  fraud features, fidelity against projected kernels.
- A sample-count sweep with a tuned classical control.
- Production-scale timing at 1, 10 and 100 million rows, classical
  training and scoring beside a quantum lane's loading and shot cost.
- A streaming build of the selection [QUBO](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qubo) in one pass over the rows,
  checked against the in-memory build.

From the team lead's review:

- A study of the data fraud investigators use or could use, against
  the fields the public datasets lack.
- The cost-weighted budget ran in Sprint 32 (F185, section 7). Its
  open follow-ups: calibrated scores (Platt or isotonic), a review cost
  that grows with the amount, other test months, and a budget set in
  dollars rather than alerts.
- Card-testing sequences and velocity features on an [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis)
  card-holder key: small-then-large pairs within 24 hours, their fraud
  rate, and the lift of the features at the budget.
- A circuit with the three properties and many non-Clifford gates,
  simulated first on [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis) and [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra)'s `target` label
  against twins; gate-based hardware only if it beats every twin,
  under separate approval.

## 9. Index of what was tested

**In short:** the full list with sources is in the plain-terms
version; the datasets are described in its Appendix F.

The plain-terms version's section 9 lists every dataset, model and
platform with its source. In short: [ULB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ulb), [IEEE-CIS](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-ieee-cis), [SPECTRA](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#ds-spectra)'s four
datasets (Appendix F there), [UCI](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-uci) steel and the F108 simulator; XGBoost, LightGBM, CatBoost,
[HGB](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-hgb), logistic regression, linear and [RBF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rbf) [SVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-svm), [GAM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-gam), [GA2M](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-ga2m), the joint twin,
[RFF](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-rff), [KNN](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-knn) within CVQBoost, CVQBoost on device and proxy, [QSVM](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-qsvm) and an
8-qubit simulated circuit; Dirac-3, Dirac-3S, a NumPy statevector
simulator and a classical workstation.

## Appendix A. Terms the plain-terms version does not define

- <a id="ml2-floor-normalization"></a>**Floor normalization**: [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc)
  rescaled so the fraud rate (a random ranker's score) maps to 0 and a
  perfect ranker to 1, so folds with different fraud rates compare.
- <a id="ml2-wilcoxon-test"></a>**Exact Wilcoxon signed-rank test**: a
  paired test on per-seed differences, exact at small seed counts; our
  primary test with 8 or more seeds.
- <a id="ml2-bonferroni-correction"></a>**Bonferroni correction**:
  dividing the significance level by the number of tests in a family
  (for example 0.05 / 6 for six adjacent pairs).
- <a id="ml2-paired-bootstrap"></a>**Paired bootstrap interval**: an
  interval for a difference between two models from resampling the same
  test rows for both.
- <a id="ml2-rolling-origin"></a>**Rolling-origin evaluation**: train on
  all months before a cutoff, test on the next month, then move the
  cutoff forward.
- <a id="ml2-adversarial-validation"></a>**Adversarial validation**: a
  classifier trained to tell training rows from test rows; an [AUC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auc) near 1
  means the two still differ (drift). Our control drops the most
  telling features round by round, up to a cap.
- <a id="ml2-plug-in-estimator"></a>**Plug-in estimator**: an estimate of
  the Bayes error from a model's probabilities, the mean of min(p, 1 - p).
- <a id="ml2-isotonic-calibration"></a>**Isotonic calibration**: a
  monotone remapping of scores to probabilities, fitted on held-out rows.
- <a id="ml2-equivalence-margin"></a>**Equivalence margin**: the largest
  difference treated as "no difference"; our default is 0.005 [AUPRC](ML%20QML%20and%20QC%20Understandings%20about%20Quantum%20Advantage%20-%20Laymen%20terms.md#acr-auprc).
- <a id="ml2-outcome-block"></a>**Outcome block**: the confusion counts
  at the 0.5% budget and the per-row test scores with their hash that
  every scored Phase 2 result stores.
- <a id="ml2-oracle-gap"></a>**Oracle gap**: the recall a per-row chooser
  that sees the label would add over one model; an upper bound on any
  router.
- <a id="ml2-capacity-floor"></a>**Capacity floor**: the share of frauds
  that must be missed because the alert budget is smaller than the fraud
  count.
- <a id="ml2-shuffled-label-control"></a>**Shuffled-label control**: the
  same pipeline on permuted training labels; it must fall to chance.
- <a id="ml2-deterministic-lane"></a>**Deterministic lane**: a model whose
  result does not change with the seed on fixed folds, so its seeds are
  not independent evidence.
- <a id="ml2-matched-control"></a>**Matched random-segment control**: a
  random group of rows of the same size and fraud rate as a segment, used
  to tell a segment effect from a routing effect.
