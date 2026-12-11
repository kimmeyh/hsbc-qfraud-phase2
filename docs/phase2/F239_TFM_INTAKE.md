# F239: tabular foundation models, intake of "The bar for quantum credit models moved"

Sprint 37 Task D (#177). Source: "The bar for quantum credit models
moved, and it is no longer XGBoost" (web article,
https://quantumfighter.substack.com/p/the-bar-for-quantum-credit-models),
read by EvidenceBasedDB as `mancilla-2026-bar-quantum-credit-models-substack`.
The store was queried read-only with `scripts/edb_query.py` on
2026-12-11; nothing was written there. Outside sources were accessed
2026-12-11. Zero metered seconds; no model was run.

## BLUF

- **Measured (the store).** The store holds **27 assertions** for this
  source, all updated 2026-12-04, not the eight the plan stated. Seven
  carry certainty high, twenty certainty low; every evidence tag is N/A.
- **Measured (the article).** The article measured tabular foundation
  models (TFMs) only at **2,000 training rows**, on ROC-AUC, on a credit
  set with a 22% default rate. It reports no AUPRC and no recall at any
  budget, and names 28 models but gives scores for 10.
- **Inferred.** Our regime differs on every axis the article fixes:
  about 410,600 training rows, 181 features after controls, 3.5% fraud,
  scored on AUPRC and alert budgets. The author states he has not
  measured the TFM edge at production size. That untested case is the
  experiment worth running here.
- **Proposed.** Four cards, stored as decision D7 in
  `docs/sprints/SPRINT_37_DECISIONS.md`. None is carded before the
  answer.

## The store's assertions (cited ones quoted)

Each with its tags [evidence tag, certainty]:
- `mancilla-scale-not-measured` [N/A, low]: "The author states that
  production credit models train on hundreds of thousands of loans and
  that he has not measured how the tabular foundation model edge behaves
  at that size."
- `mancilla-quantum-baseline-incomplete-without-tfm` [N/A, low]: "...from
  now on a quantum credit claim without TabPFN, Kumo-Tabular or Seldon
  in its baseline set is incomplete."
- `mancilla-what-would-close-the-gap` [N/A, low]: "...proposes three
  directions: benchmark against tabular foundation models by default,
  treat quantum as a component such as a quantum feature map feeding a
  foundation model or an ensemble with a quantum member, and look for
  data where tabular foundation models are weak."
- `mancilla-tfm-production-blockers` [N/A, low]: "...an API-served model
  sends applicant data to a third party which most lenders will not
  accept in production, and the vendor can update an API model unless
  the version is pinned."
- `mancilla-underwritebench-protocol` [N/A, high]: "every model gets the
  same 2,000 training clients and the same 1,000 validation clients ...
  scored once on the same frozen 4,500 test clients, with three seeds and
  paired bootstrap intervals against XGBoost."
- `mancilla-underwritebench-setup` [N/A, high]: "...public UCI Default of
  Credit Card Clients set of 30,000 clients with a 22% default rate."
- `mancilla-stated-limits-of-quantum-numbers` [N/A, high]: "...every
  quantum number comes from a simulator, on one public dataset with a
  random test split ... at a deliberately small training size where
  foundation models are strongest."
- `mancilla-tfm-definition` [N/A, high]: "...pretrained once, typically
  on millions of synthetic tables ... returning probabilities in one
  forward pass with no gradient steps, no hyperparameter search and no
  feature engineering."
- `mancilla-top-ten-within-two-points` [N/A, low]: "the top ten models
  sit within 2 points of each other ... the four best models are all
  tabular foundation models."

The other 18, by id. High: `quantum-all-simulated`,
`quantum-input-compression`. Low: `best-quantum-tfcaqfm`, `csqc-result`,
`dressed-qc-result`, `eu-ai-act-credit-high-risk`, `lightgbm-table-row`,
`no-quantum-prior-fitted-network`, `qkernel-picks-classical`,
`qmkl-result`, `quantum-interval-reaches-zero`,
`qubit-budget-limits-input`, `same-checklist-keeps-quantum-out`,
`seldon-tabpfn3-ranks`, `tfm-production-not-yet`,
`thinpfn-and-xgboost-ranks`, `thinpfn-v11-from-chart`,
`top-two-kumo-seldonplus` (each prefixed `mancilla-`).

## Outside findings (primary sources, accessed 2026-12-11)

- **TabPFN** (https://github.com/PriorLabs/TabPFN): the default model is
  TabPFN-3.5, "up to 1,000,000 rows and 20,000 features". On CPU the
  default cap is "5000 samples" for v3 and later (`TABPFN_ALLOW_CPU_LARGE_DATASET`
  overrides it); on GPU "~8GB VRAM work well; 16GB needed for some large
  datasets". Code Apache 2.0; the 2.5, 2.6, 3 and 3.5 weights are under
  non-commercial licenses; v2 weights are "Apache 2.0 with an additional
  attribution requirement".
- **TabPFN-2.5** (arXiv 2511.08667, 2025-11-06): built for 50,000 rows
  and 2,000 features; results reported to 100,000 rows.
- **TabPFN v2** (Nature, 2025): "up to 10,000 samples" per the repository
  notes. Its feature limit (500 in common citations) is **Unverified**:
  the journal page required a login.
- **TabICLv2** (https://github.com/soda-inria/tabicl, BSD-3-Clause):
  pretrained on 300 to 48K rows and 2 to 100 columns; "can degrade when
  going much beyond 100 features"; "can scale to even larger datasets
  (e.g., 500K samples) through CPU and disk offloading".
- **Kumo Tabular** (https://huggingface.co/nvidia/kumo-tabular; arXiv
  2611.23001): open weights under OpenMDW-1.1 (commercial use allowed),
  about 28M, 62M and 215M parameters. Row and feature limits
  **Unverified**.
- **Seldon** (https://huggingface.co/Neuralk-AI/seldon; arXiv
  2611.32257): gated download, 213.5M parameters; its license
  **Unverified**. Seldon+ is API-only.
- **Mitra** (https://huggingface.co/autogluon/mitra-classifier):
  Apache-2.0; no limits stated.
- **TabDPT** (https://github.com/layer6ai-labs/TabDPT-inference): code
  Apache-2.0; retrieval with `context_size` "remove[s] constraints on
  dataset size"; the weight license is not stated.

## What this means here

- The F174 test fold (train months 0-3, 410,600 rows, 181 features;
  month 4, 85,302 rows at 3.47% fraud) is far above every TFM's
  pretraining size, so a TFM runs on a subsampled context. Mean test
  AUPRC over 10 seeds: LightGBM 0.5785, HGB 0.5211, the proxy 0.4862
  (`experiments/phase2/results/f174_ieee_algorithms.json`).
- The virtual environment has no torch. The machine's GPU has 8 GB.
- The article's own production blockers (data sent to an API, an
  unpinned model) argue for local inference with pinned weights only.
- IEEE-CIS's Kaggle terms on off-machine use are **Unverified**; every
  proposed card runs locally.

## Proposed cards

Stored in full as decision D7 in `docs/sprints/SPRINT_37_DECISIONS.md`:
a local TFM beside the champion and the proxy on IEEE-CIS month 4; the
TFM edge against context size; a TFM lane on segment S or in the
selection pool (after F238); and a guard test that pins the weights and
refuses an API client.
