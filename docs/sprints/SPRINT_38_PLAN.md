# Sprint 38 Plan: The External Bars, an Exact Solve, and QCi's Fraud Note Repeated

**Sprint**: 38 | **Branch**: `feature/20261226_Sprint_38`
**Planned**: 2026-12-27 | **Status**: APPROVED 2026-12-29 (team lead: "Sprint plan approved as amended ... proceed with execution"); issues #195 to #204 (A to J).
**Scope** (team lead, 2026-12-27, D1 as written): F255, F253, F246,
F249, F250, F252, F193, F116, and a new card, F256 (QCi's
QBoost-against-XGBoost fraud note repeated); the learning-document
update, a standing step. D2 option 3: F205 closed, and F157's index
with it. D3 option 2: F199 to HOLD. Not selected: F117's simulator
part, F232 and the F146 update.
**Metered seconds**: zero, unless the team lead approves F256's
optional Dirac-3S block (10 calls, re-quoted from its variable count
and shown for approval before any call; Criterion H). The balance read
6,362 s on 2026-12-14; it is re-read before any block. **qBraid
credits**: zero (F116 sends only to simulators listed at 0 credits,
through F244's `require_free`).

## Objective

**Measure the bars a fraud model must beat outside this project (the
best published results under their own protocols, a tabular foundation
model with no tuning, and QCi's own QBoost note), and learn whether
the selection problem leaves any room for a device.**

- The team lead's goal: better predictions than the best known result
  outside our work, by any method; a quantum win is a separate,
  device-evidenced goal (Sprint 37 D16 and D18).
- EvidenceBasedDB `mancilla-quantum-baseline-incomplete-without-tfm`
  (low): a quantum claim without a tabular foundation model in its
  baseline set is incomplete.

Work:
- External bars: F253 (published best, own protocols), F246 then F249
  (a local tabular foundation model and its guard), F256 (QCi's note).
- Experiment 3: F250 (an exact solve of the selection form; a certified
  gap or none).
- Learning runs: F252 (F224's model trained to convergence), F193
  (CVQBoost in the SPECTRA pocket, the FourierWall2 configuration),
  F116 (the entanglement ablation on the free simulators).
- Tooling: F255 (red proofs in a disposable copy).

## Decisions and open items

- **D1** (2026-12-27): the scope as written above, with F256 added.
- **D2** (2026-12-27): option 3, F205 closed.
- **D3** (2026-12-27): option 2, F199 to HOLD.
- No open decision. F256's optional device block is asked at its stop,
  with its quote (Criterion H).
- Full text: `docs/sprints/SPRINT_38_DECISIONS.md`.

## Pre-kickoff (Phase 2)

- Sprint 37 merged to `develop` (PR #173, 199b02b) and released to
  `main` (PR #193, 2c79471). No issue is open.
- The branch was cut from the Sprint 37 branch (6.6) and fast-forwarded
  to `origin/develop`. The working tree was clean at 23b480c.
- Suite: `origin/develop`'s tree is identical to 39ebb43 (`git diff
  --stat 39ebb43 origin/develop` is empty), and CI's `test` job (every
  non-proof test) passed on 39ebb43. The refinement commit changed
  documents only; its pre-push gate passed (2026-12-26).
- Dependency scan, 2026-12-27: `uv pip list --outdated`. Of note:
  `eqc-models` 0.22.1 (0.22.3 available), `numpy` 1.26.4 (pinned below
  2.0, F245), `pyscipopt` 6.2.1 (6.4.0 available). No bump is planned
  except F246's. `pip-audit` is not installed, so no vulnerability scan
  was run.

## Plan-to-branch-state verification (3.2.2.1)

Checked 2026-12-27. Read-only, zero metered, not evidence.

- **F255: confirmed.** `experiments/src/injection.py` holds the
  mutations; a detached worktree at a short temp path was made in 16 s
  on 2026-12-16 (the scratchpad path is too long for the device-sample
  file names).
- **F253: confirmed.** `docs/research-baselines-best-practices.md` holds
  the IEEE-CIS leakage-free 60/20/20 stratified study (LightGBM ROC-AUC
  0.9343, AUPRC 0.6480) and the ULB rows; those figures are from
  September 2026 research and are re-searched in the task.
- **F246: confirmed, one risk.** `torch`, `tabpfn` and `tabicl` are not
  installed. On PyPI (2026-12-27): `tabpfn` 10.5.0 (Apache-2.0 code;
  requires torch 2.5 or later), `tabicl` 2.2.1 (BSD-3-Clause), `torch`
  2.16.0. Neither requires NumPy 2. Unverified: whether the installed
  `tabpfn` still loads the TabPFN v2 weights (Apache 2.0) without a
  gated download; newer TabPFN weights are under a different license.
  The task's 5-minute pre-flight checks it first; if the v2 weights do
  not load, the task runs TabICLv2 alone and says so.
- **F249: confirmed.** No TFM guard exists.
- **F250: confirmed.** `pyscipopt` 6.2.1 is installed;
  `experiments/phase2/results/f240_nonconvex.json` and F204's stored
  problems (`experiments/phase2/results/device_samples/f204_*`) are on
  disk; `dirac3_emulator.solve_integer` exists.
- **F252: confirmed.** `experiments/phase2/src/f224_riemannian.py` and
  its result exist; P2-A22 marks Theorem 2's step bound Unverified, so
  the entry re-reads it first.
- **F193: confirmed.** `experiments/src/spectra_segment.py` holds
  FourierWall2's configuration (`weak_cls_schedule` 3, `num_samples` 8,
  `relaxation_schedule` 2) and its leak-free contract; `xgboost` 3.4.1
  is installed; F162's module and result exist.
- **F116: confirmed.** `experiments/phase2/src/f244_suite.py` lists the
  free simulators (`mimiq-sv` included) and `require_free`; `qiskit_aer`
  and `pennylane` are installed.
- **F256: confirmed.** The note's PDF is in EvidenceBasedDB's
  references and was read 2026-12-27. Its objective and constraint are
  the ones `experiments/src/qubo_proxy.py` implements (J = HH^T +
  lambda I, C = -2Hy, sum of weights 1). eqc-models 0.22.1's
  `QBoostClassifier` builds `lg`, `dct`, `nb` and `gp` weak
  classifiers, the note's four types. ULB holds 492 frauds (473 after
  deduplication, `docs/research-ulb-baseline-protocols.md`), so the
  note's "balanced ... about 3000 samples" cannot both hold; the entry
  runs two readings. Our ULB XGBoost reaches mean test ROC-AUC 0.9744
  (`docs/phase2/algorithms/ULB_XGBOOST.md`), against the note's 0.87.
- **Amendments**: the next entry is P2-A33.

### Show each rule can fire (Sprint 25 IMP-2, Sprint 28 IMP-5)

No result for these rules is on disk yet; each task runs its reference
first and records it in its entry.
- **F253's "beats the published best"**: the reference is our best
  classical lane against itself on two seeds under the same protocol;
  its interval must cover zero, or the rule is redesigned.
- **F246's "reaches LightGBM or the proxy"** (within 0.005 AUPRC, the
  preregistration's equivalence margin): the reference is the same TFM
  on two context-sample seeds; if that pair differs by more than the
  margin, the margin cannot separate the models and the result says so.
- **F250's certified gap**: on F240's instances where the cardinality
  form is convex, SCIP's gap must close to zero; a reported gap there
  means the gap measure is wrong.
- **F252's comparison with F106's circuit (0.175)**: the reference is
  F224's 60-step result (encoding A mean 0.128) over the same seeds; the
  loss-falls check is kept on at every step.
- **F193's "reliably above"** (paired Wilcoxon at F162's family level):
  F162's ten-seed result is the reference where it must not fire (no
  reliable lead found there).
- **F116's entangling gap** (paired bootstrap interval): the reference
  is the entangling circuit against itself on a second shot seed; its
  interval must cover zero.
- **F256's equality rule** (a tie is at most 0.01 ROC-AUC): the
  reference is XGBoost against XGBoost on two seeds of the same
  subsample; if that pair differs by more than 0.01, the rule cannot
  separate a tie from noise and is widened in the entry before the
  QBoost run.
- **Each new refusal** is in a named `require_*` or `check_*` function
  with its own test, proven red (Sprint 34 i1).

## Tasks

| Task | Card | What | Est | Runtime | Depends on |
|---|---|---|---|---|---|
| A | F255 | The copy at a short temp path; the `.proof_copy` refusal in `injection.py`; every proof run in the copy | 120 | one proof pass in the copy, about 16 s setup | - |
| B | F253 | Entry; primary-source search; our best classical lane and the proxy under each documented protocol, seeds 42-51; `docs/phase2/EXTERNAL_BEST.md` | 150 | IEEE-CIS proxy pool 8-14 min per seed (measured, Sprint 37): 80-140 min, in the background | - |
| C | F246 | Pre-flight (the weights load); entry; TabICLv2 and TabPFN v2 locally, seeds 42-51; the lock's optional group | 150 | `[unbounded]`: one seed timed first, then the cap | - |
| D | F249 | The TFM guard; each check proven red | 45 | - | C |
| E | F250 | Entry; SCIP on F240's six instances; F204's ULB problems at matched wall time by four solvers; every selection scored | 120 | wall time per solver fixed in the entry; about 60 min (best guess: 4 solvers x 16 problems x 60 s) | - |
| F | F252 | Entry (Theorem 2 re-read); encoding A, seeds 42-46, to convergence | 60 | up to 30 min per seed, seeds in parallel (best guess, F224's 3 min per 60 steps) | - |
| G | F193 | Entry; step 1 one seed timed; steps 2-5 by their confirm and refute | 240 `[extrapolated]` | step 1 sets the cap (F162: 28.5 min for ten seeds on three cells, `dct`) | - |
| H | F116 | Entry; entangling on and off, exact states and 1,024 shots on Aer and `mimiq-sv` | 180 | exact runs in seconds; cloud jobs queue-bound | - |
| I | F256 | Entry (both readings, the equality rule); QBoost (four weak types) and XGBoost, seeds 42-51; the real-rate scoring; the optional block's quote | 120 | minutes (about 3,000 rows); `gp` timed on one seed first | - |
| J | standing | Learning documents' next versions | 45 | - | B, C, E, F, G, H, I |

**Derived total: 1,230 minutes of work** (120 + 150 + 150 + 45 + 120
+ 60 + 240 + 180 + 120 + 45), all `[no-history]` except G
`[extrapolated]` and J (Sprint 37 measured 18 against 45). Sprint 37's
tasks with no device block ran at 0.25 of their estimates (342 of
1,365), so about 310 minutes, **about 5.1 hours against the 1-2 hour
target**; at Sprint 37's all-task ratio (0.46), about 9.4 hours. Run
times (B, C, E, F, G) are separate and run in the background. Each run
has the zero-metered cap: the larger of 4 hours and 3 times its
estimate (P2-A32).

### Task order

1. **A** (F255) first, so every later proof runs in the copy.
2. Long runs started early, each in the background after its entry is
   committed: **B**, **C** (after its pre-flight), **E**, **F**, **G**'s
   step 1.
3. While they run: **D** (after C's module), **H**, **I**.
4. **I**'s optional Dirac-3S block: re-quoted and shown for approval
   (Criterion H); the sprint continues while it waits.
5. Phase 5: the suite through the checklist's Phase 5 form, the plan's
   criteria walked, a fresh-eyes review of B's, C's and I's results
   before their write-ups.
6. **J**, after every result task, in parallel with the reviews;
   reopened if a result lands later (Sprint 37 i3).

## Acceptance criteria

- **Every experiment** (B, C, E, F, G, H, I): an amendment entry with
  its learning question committed before its first run; outcome blocks
  at 0.1%, 0.5% and 5% where held-out rows are scored; one result with
  provenance; labeled exploratory where P2-A10's rule says so.
- **A**: refusal: `injection.py` writes in a tree with no `.proof_copy`
  marker -> its test, proven red; every proof passes in the copy, or
  each failure is fixed or listed; the copy's setup time recorded.
- **B**: each published figure with its source, date and protocol
  (split, duplicates, metric method, tuning); our lanes under each
  documented protocol with intervals; `docs/phase2/EXTERNAL_BEST.md`
  written; "beats" read only under the published protocol.
- **C**: the pre-flight result recorded (which weights loaded, their
  license); each TFM's AUPRC and recall at 0.5% beside LightGBM's
  0.5785 and the proxy's 0.4862; refusal: a context subsample that
  reaches into month 4 -> its test, proven red; the lock file's dated
  optional group.
- **D**: refusals: a TFM result missing the model name, the weight
  version or its SHA-256 -> one test each; a TFM module that imports an
  API client (`tabpfn_client`, a Neuralk or NIM endpoint) -> its test,
  listing each import form named in Sprint 32 i3 (direct, aliased,
  `from` import); each proven red.
- **E**: SCIP's objective and dual bound per instance; the certified
  gap per problem; each solver's selection scored on held-out rows;
  the recommendation (a device block proposed as its own decision, or
  the lane closed).
- **F**: the loss trace per seed, the stopping step, test AUPRC beside
  F106's 0.175; any grid step above Theorem 2's bound dropped and
  recorded.
- **G**: each step's reading against its stated confirm and refute; no
  device step unless step 2 or 4 shows a reliable lead, and then only
  as its own Criterion H decision.
- **H**: the gap with its paired bootstrap interval; the exact states
  at fidelity at least 1 - 1e-10 against the reference; zero credits
  spent (balance read before and after).
- **I**: both readings' results under the note's metrics (accuracy,
  precision, recall, F1, ROC-AUC) with AUPRC beside them; the real-rate
  outcome blocks; refusal: a subsample asking for more frauds than the
  training pool holds -> its test, proven red; the optional block
  quoted, and run only if approved.
- **J**: the learning documents at their next versions;
  `test_learning_docs.py` green.

## Risks

- **TFM weights (C).** The TabPFN v2 weights may need a gated download
  or carry a new license. Mitigation: the pre-flight; TabICLv2 alone
  if they do not load. Inference only, local; no applicant-like data
  leaves the machine (F249).
- **Dependency bump (C).** `torch` is large and new to this
  repository. It goes in an optional dated group of the lock file, so
  CI's job does not install it; C's tests use stand-ins where `torch`
  is absent.
- **Run times (B, C, G).** IEEE-CIS pool builds take 8-14 minutes each;
  C's inference time is unmeasured. Each runs in the background with a
  heartbeat and the P2-A32 cap.
- **Protocol gaps (B, I).** Published protocols are often partly
  undocumented; QCi's note cannot be followed exactly. Each gap is
  named in the entry before the run, and a result under a guessed
  protocol says so.
- **Device time (I, Criterion H).** Zero unless the optional block is
  approved; F204's measured 31-34 s per call at 833 variables bounds it.
- **Exploratory results read as claims.** P2-A10's label goes wherever
  each is cited; simulated results are never called device evidence.
- **Sprint length.** About 5.1 hours of work at Sprint 37's ratio, over
  the 1-2 hour target. If time runs short, the team lead decides what
  moves (Class 3).
