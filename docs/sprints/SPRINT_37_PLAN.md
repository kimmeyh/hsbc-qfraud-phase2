# Sprint 37 Plan: S on a Later Month, Six Device Blocks, a Non-Convex Problem, and a Free Gate Simulator Suite

**Sprint**: 37 | **Branch**: `feature/20261209_Sprint_37`
**Planned**: 2026-12-09 | **Status**: APPROVED 2026-12-11 (team lead: "Sprint plan approved as amended (with any comments I provided), proceed with execution. All Sprint tasks and sub-tasks are approved."). Draft PR #173; issues #174 to #191 (Tasks A to R). Each device block still stops for its own approval (Criterion H).
**Scope** (team lead, 2026-12-09, D1 as written): F238, F205 (run
whatever F238 finds), F240, F239, F237, F242, F221, F224, F231, F207,
F204, F206, F208, F161, F143, and two new cards, F244 (the free
full-gate simulator suite) and F245 (a full-gate optimizer and the QML
packages compared); the learning-document update, a standing step.
F193 moves to priority 30, targeted at Sprint 38 (D3 option 1). F116
and F117's simulator part leave HOLD for Sprint 38 (D4). F228 is not
selected.
**Metered seconds**: six Dirac-3S blocks, about 2,040-2,740 s in all,
each shown for approval before its first call (Criterion H): F205
210-310, F204 210-310, F206 840-1,240, F161 210-310, F143 at least 450
(a floor: 987 variables is above the cost model's largest anchor), F208
10 calls with a 120 s cap (no anchor near 27 variables). The balance
read 8,363 s on 2026-11-30, less F218's 43 s; it is re-read before the
first block. **qBraid credits**: zero (F244 sends only to simulators
listed at 0 credits, D5).

## Objective

**Learn whether Experiment 5b's segment S holds on a month the proxy
never saw, and run the CVQBoost and QSVM device lanes as experiments;
find a selection problem where Dirac-3S could matter; and stand up a
free full-gate simulator suite with an optimizer in front of it.**

- The team lead on F205 (2026-12-09): "Run regardless of results in
  F238 - need to run as an experiment."
- The team lead on F244 (2026-12-09): "Take all the full-gate hardware
  simulators off of HOLD ... OK with running the same problem on all
  the simulators."

Work:
- Experiment 5: F238 (S on a later month, cluster intervals, drivers),
  then F205 (the IEEE-CIS device lane, scored on S as well).
- Device lanes (F157 parts): F204 (ULB), F206 (SPECTRA, four
  datasets), F207 then F208 (QSVM, emulator then device), F161 (B4 on
  Dirac-3S), F143 (telecom_churn at 987 variables).
- Experiment 3: F240 (a non-convex selection, checked before device
  time), then F221 (the emulator improved on held-out instances).
- Learning runs: F224 (Riemannian QML, simulated), F231 (selection over
  overlapping windows).
- Full-gate: F244 (the free simulator suite), F245 (the optimizer and
  the QML packages).
- Research intake: F239 (tabular foundation models).
- Tooling: F237 (a hook refuses recursive grep), F242 (document guards
  run once, in CI).

## Decisions and open items

- **D1** (2026-12-09): the scope as written above.
- **D2** (2026-12-10): option 2, no card; Sprint 36 D8's rule stands.
- **D3** (2026-12-10): option 1, F193 at priority 30 for Sprint 38.
- **D4** (2026-12-10): option 1, and F116 and F117's simulator part
  leave HOLD now, at priorities 44 and 46, for Sprint 38. F117's paid
  hardware step stays HOLD.
- **D5** (2026-12-10): option 1; the key is in the gitignored `.env`.
- **D6** (2026-12-11): option 2; document guards need a red proof only
  for the three learning documents, submission-like documents and
  figure guards. Written in Task F.
- Full text: `docs/sprints/SPRINT_37_DECISIONS.md`.

The tasks below follow D2 to D6 as answered (D6
option 2).

## Pre-kickoff (Phase 2)

- Sprint 36 merged to `develop` (PR #170, 85f5037) and released to
  `main` (PR #172, ef80374). No sprint issue is open.
- The working tree was clean at the refinement commit 1cc8b71, whose
  parent is `origin/develop`.
- Local suite, 2026-12-09: `pytest experiments/src -m "not proof and
  not slow" -n auto` stopped in collection with a MemoryError (32
  workers, each loading Qiskit Aer); no test ran. Rerun with the
  checklist's Phase 5 form at 12 workers (`-m "not proof and not
  serial" -n 12 --dist loadfile`, then the serial files): the result is
  recorded in the Pre-kickoff note of the approval reply. The `-n auto`
  crash is a finding for F242 (it measures where tests run).
- Dependency scan, 2026-12-09: `pip-audit` on the lock file finds no
  known vulnerability. F244 adds `qbraid`; F245 adds `pytket` and
  `pytket-qiskit` (bumps with dated lock-header lines). `eqc-models` is
  0.22.1.

## Plan-to-branch-state verification (3.2.2.1)

Checked 2026-12-09. Read-only, zero metered, not evidence.

- **F238: confirmed.** IEEE-CIS months 5 and 6 are labeled
  (`docs/phase2/F171_MISSED_IEEE.md` reports recall on both);
  `docs/phase2/EXP5B_ROUTER.md` holds 5b's result.
- **F205, F204: confirmed.** `IEEE_CVQBOOST_PROXY.md`,
  `ULB_CVQBOOST_PROXY.md` and both comparison pages exist;
  `experiments/src/qpu_cost_model.py` quotes; the send path is
  `experiments/phase2/src/run_dirac3s_units.py` (ledger, lock, intent
  before send, one attempt per unit), reused, not rewritten.
- **F206, F161: confirmed, one overlap.** Both include oilgas_gasturbine
  and telecom_churn, with different configurations (F157's proxy
  configuration against B4's covariates plus phases), so both run; the
  shared datasets are noted in each result.
- **F207, F208: confirmed.** `eqc_models.ml.classifierqsvm` has
  `QSVMClassifier` (0.22.1); `experiments/src/run_hardware_b5.py`
  exists.
- **F143: confirmed.** The hold condition was met (F155, 1,350
  variables accepted); the quote at 987 is a floor.
- **F240, F221: confirmed.** F218's samples are stored
  (`experiments/phase2/results/device_samples/f218_*`); the next
  amendment is P2-A18.
- **F224: confirmed.** `qiskit` 2.4.2 and `qiskit-aer` 0.18.4 are
  installed (F236), so part 2 needs no dependency bump.
- **F231: confirmed.** F176's builder is
  `experiments/phase2/src/f176_below_greedy.py`.
- **F239: confirmed.** EvidenceBasedDB holds the article
  (`mancilla-2026-bar-quantum-credit-models-substack`) and eight
  assertions, all dated 2026-12-04; the team lead confirmed the read
  on 2026-12-10, so F239 runs in this sprint.
- **F244: confirmed, read-only source.** The qbraid repository's free
  probe, price list and refusals are on its branch
  `feature/20261201_Sprint_2`; `qbraid` is not installed here.
- **F245: confirmed.** `pytket` 2.18.5 and `pytket-qiskit` 0.79.0 are
  on PyPI; neither is installed.
- **F237, F242: confirmed.** No `block_recursive_grep.py` exists;
  `select_proofs.py` has the `ALWAYS` guards F242 changes.

### Show each rule can fire (Sprint 25 IMP-2, Sprint 28 IMP-5)

- **F238's held-out edge and its 99% cluster interval**: no later-month
  score is on disk. The reference is a within-family comparison, two
  seeds of the champion on S, run first in Task A; if that "edge" also
  clears the rule, the rule is redesigned before the proxy is scored.
- **F240's non-convexity check**: F218's six instances are the
  reference where it must NOT fire (smallest eigenvalue of J about 2.0,
  strictly convex); the cardinality form must make it fire.
- **F221's keep rule (a change is kept only if it reduces the held-out
  gap)**: the reference is a change that copies the device's answers on
  the fitted instances; it must not reduce the held-out gap.
- **F224, F231**: exploratory learning runs; their learning questions
  are committed before any run. F224's loss-decrease check is shown on
  the 3-qubit exact case.
- **F244's fidelity check (at least 1 - 1e-10)**: F236 showed a 0.01
  change in one angle moves fidelity by about 2.5e-5, so the check
  separates a wrong circuit from rounding. The free-only refusal's
  reference is the qbraid repository's probe file, where QPUs were
  listed at 0 credits.
- **F245's equivalence refusal**: one optimizer pass with a deliberately
  dropped gate must be refused.
- **Device lanes (F204-F208, F161, F143)**: each entry states its
  primary metric and margin before the first call; the reference is
  the proxy beside itself on two seeds.
- **Each new refusal** is in a named `require_*` or `check_*` function
  with its own test, proven red (Sprint 34 i1).

## Tasks

| Task | Card | What | Est | Runtime | Depends on |
|---|---|---|---|---|---|
| A | F238 | Entry first; S on months 5 and 6; seed and cluster intervals; matched control; drivers; the 0.5% budget | 150 | first seed timed; cap 30 | - |
| B | F205 | Entry; **block shown for approval**; 10 fits on Dirac-3S; scored on month 4 and on A's month, S included | 90 | 10 calls, 210-310 metered s | A (scoring month) |
| C | F240 | Entry; device output resolution; the cardinality form on F218's six instances; convexity and classical gap; F218 figures recomputed | 120 | exact solves capped at 20 | - |
| D | F239 | The store's assertions by tag; TFM research from primary sources; proposed cards as decisions | 90 | - | - |
| E | F237 | `block_recursive_grep.py`; one test per refused form and per look-alike, each proven red | 40 | - | - |
| F | F242 | Measure Sprint 36's double runs; document guards out of the local gate; checklist Phase 4 and 5; D6's rule written | 80 | - | - |
| G | F221 | Per-instance gaps; emulator changes fitted on some instances, checked on the rest | 90 | - | C |
| H | F224 | Entry; part 1 simulated training, 5 seeds; part 2 Aer cross-check and gate counts | 150 | one seed timed first; cap 40 | - |
| I | F231 | Entry; windowed instance builder; exact, greedy, emulator; scored on the next month | 90 | cap 20 | - |
| J | F207 | 5-minute spike timing one emulator QSVM fit; entry; ten seeds | 150 | set by the spike; cap 45 | - |
| K | F208 | Entry; **block shown for approval**; 10 calls on Dirac-3S | 60 | 10 calls, cap 120 metered s | J |
| L | F204 | Entry; **block shown for approval**; 10 fits on Dirac-3S, ULB | 90 | 10 calls, 210-310 metered s | - |
| M | F206 | Entry; **block shown for approval**; 40 fits on Dirac-3S, SPECTRA | 120 | 40 calls, 840-1,240 metered s | - |
| N | F161 | Entry; **block shown for approval**; B4's ten cells on Dirac-3S | 60 | 10 calls, 210-310 metered s | - |
| O | F143 | Re-quote; entry; **block shown for approval**; 5 fits at 987 variables | 60 | 5 calls, at least 450 metered s | - |
| P | F244 | Pre-flight; the suite module and its refusals; F106's circuit on every simulator; F116, F117, F187, F191 rewritten | 180 | exact runs seconds; cloud jobs queue-bound, cap 30 | - |
| Q | F245 | Optimizer module and refusal; QML package document | 180 | compile times seconds | - |
| R | standing | Learning documents' next versions | 30 | - | A, B, C, P |

**Derived total: 1,830 minutes of work** (150 + 90 + 120 + 90 + 40 +
80 + 90 + 150 + 90 + 150 + 60 + 90 + 120 + 60 + 60 + 180 + 180 + 30),
all `[no-history]` except R (Sprint 36 measured 39 against 30). Sprint
36 ran at 0.65 of its estimates, so about 1,190 minutes, **about 19.8
hours against the 1-2 hour target**: several sessions. Device queue
time and approval waits are not in these figures.

### Task order

1. **E** (F237) and **F** (F242): short tooling, first, so the rest of
   the sprint uses them.
2. **A** (F238), then **C** (F240); **J**'s spike.
3. **The device stop.** The entries for B, K (after J), L, M, N and O
   are committed, each block's cost re-quoted and the balance re-read;
   **all six blocks are shown together, each approved on its own**
   (Criterion H). While waiting: **D**, **G**, **H**, **I**, **P**,
   **Q**.
4. Approved blocks run one at a time, every response stored
   (`device_store`), one attempt per unit; each result beside its proxy
   or emulator lane.
5. Phase 5: the suite through the checklist's Phase 5 form, the
   inventory, the plan's criteria walked, a fresh-eyes review of A's, B's
   and C's results before their write-ups.
6. **R**, in parallel with the reviews.

## Acceptance criteria

- **Every experiment** (A, B, C, G, H, I, J, K, L, M, N, O): an
  amendment entry with its learning question committed before its first
  run; outcome blocks at 0.1%, 0.5% and 5% where held-out rows are
  scored; one result with provenance; labeled exploratory where P2-A10's
  rule says so.
- **A**: the held-out S edge with the seed interval and the 99% cluster
  interval; the matched control; the drivers; the 0.5% budget figure.
- **Every device block** (B, K, L, M, N, O): shown and approved before
  its first call; calls and seconds within the approved block; every
  response stored; the result beside its proxy or emulator lane.
- **C**: the convexity check and classical gap per instance; refusal:
  a device design that skips the convexity check -> its test, proven
  red; the F218 figures recomputed with provenance; the recommendation.
- **D**: the store's assertions listed with their tags; outside claims
  cited with source and date; proposed cards stored in full as
  decisions.
- **E**: refusal: each recursive-grep form -> one test each; each
  look-alike passed -> one test each; each proven red; the settings
  entry.
- **F**: the measurement reported; the gate's selection rule changed
  with its test, proven red; `SPRINT_CHECKLIST.md` Phase 4 and 5 say
  where each kind of test runs; D6's answer written in the checklist,
  the F180 proofs document and CLAUDE.md.
- **G**: each emulator change with its held-out gap before and after;
  none kept that does not reduce it.
- **P**: refusals: not a 0-credit simulator -> its test; a balance
  change stops sends -> its test; each proven red; the exact simulators
  at fidelity at least 1 - 1e-10 against the reference; all results
  labeled simulated; F116, F117, F187 and F191 rewritten.
- **Q**: refusal: an optimized circuit under fidelity 1 - 1e-10 is not
  kept -> its test, proven red; the result file; the package document;
  the lock-header line.
- **R**: the learning documents at their next versions,
  `test_learning_docs.py` green.

## Risks

- **Device time (Criterion H).** About 2,040-2,740 s over six blocks,
  each approved on its own; F143's figure is a floor. The balance
  (about 8,320 s) covers it. Paid calls are never repeated.
- **Device queue.** QCi's queue was empty at night in Sprint 36; a
  daytime block may wait. Blocks run one at a time while other tasks
  proceed.
- **qBraid account (D5).** The key is in the repository root's `.env`,
  which git ignores; the repository is public, so the key is never
  printed, logged or stored. The free-only and balance-change refusals
  are tested before the first cloud job.
- **Dependency bumps.** `qbraid`, `pytket`, `pytket-qiskit` on Python
  3.12 and Windows. If one does not install, its task reports it and
  continues with what does.
- **Memory under parallel tests.** `-n auto` (32 workers) ran out of
  memory in collection on 2026-12-09; Phase 5 uses a fixed worker
  count.
- **Exploratory results read as claims.** P2-A10's label goes wherever
  each is cited; simulated results are never called device evidence.
- **Sprint length.** About 19.6 hours, several sessions. If time runs
  short, the team lead decides what moves (Class 3).
