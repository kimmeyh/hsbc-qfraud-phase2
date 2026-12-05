# Sprint 36 Manual Validation

**Sprint**: 36
**Branch**: `feature/20261130_Sprint_36` | **PR**: draft
**Scope**: F222 (A), F229 (B), F233 (C), F223 (D), F218 (E), F227 (F),
F197 (G), F210 (H), F236 (I), F178 (J). K out (i1 b, F237). Issues
#160-#169, all closed.
**Metered seconds**: 43.0 (F218's block, approved as D3; 6 calls).

This file is the durable copy. The same items are listed to the screen at
handover: a pointer to a file is not a handover.

## Actions for the team lead

- **A1. Review F218's result and its reading.** Read P2-A17 in
  `D:\Data\Harold\github\hsbc-qfraud-phase2\experiments\phase2\PREREGISTRATION_AMENDMENTS.md`
  and the write-up
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F218_DEVICE.md`.
  Is the reading fair: the confirmatory test failed, and on this form
  the device returned the optimum of a strictly convex problem that a
  classical solver also finds, so the run could not show an advantage?
- **A2. Review Experiment 5b's write-up.** Read
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\EXP5B_ROUTER.md`
  (and P2-A16 in the amendments file above). Are the exploratory label
  and the three caveats stated fairly, and is card F238 the right
  follow-up?
- **A3. Review F236's page.** Read
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F236_SIMULATORS.md`.
  Is the shot-noise reading fair: recall at the budget barely moves, but
  the circuit's rank among its twins changes on 4 of 8 seeds at 1,024
  shots?
- **A4. Answer D6: whether F218's result is published with absolute
  local paths.** Full entry is shown at handover, pasted from
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\sprints\SPRINT_36_DECISIONS.md`.
  Pushes are held until it is answered.
- **A5. Judge the learning-document entries.** The newest change-list
  entry (2026-12-02) near the end of
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\learning\ML QML and QC Understandings about Quantum Advantage - Laymen terms.md`
  and the newest entries near the top of the two expert versions in the
  same folder. Is each detailed enough for its reader?

## Answers (team lead, 2026-12-02)

- **A4, D6: option 2.** 29967ee rebuilt before the first push with the
  six `stored` fields relative and a dated `corrected` note; the 13
  commits after it replayed with no other change (the rebuilt line
  differs from the old one only in `f218_device.json`); the guard
  `test_no_absolute_paths_in_results.py` added with no allowance, its
  three red proofs passing. A local branch `backup/sprint36-pre-d6`
  keeps the old line and is never pushed.
- **A2: ok** (2026-12-04, "a2. OK").
- **A3: ok** (2026-12-04, "a3. ok").
- **A5: approved** (2026-12-04, "a5. approved").
- **A1: asked back** (2026-12-04): "so F218_DEVICE.md indicates that the
  Dirac-3S is solving the problem to within miniscule differences for
  convex problems and we should find non-convex problems in order to
  determine if Dirac-3S is better at non-convex problems (or roughly
  equal or worse)?" Answered on screen; the follow-up is D7 in
  `SPRINT_36_DECISIONS.md`. D7 answered option 1 ("d7. 1"): F240
  carded.
- **A1: ok** (2026-12-05, "a1. ok"). Manual Validation is complete.

## For information (no action needed)

## V1. Results

Result files: `f218_device.json`, `f223_forms.json`,
`f229_dynamic_range.json`, `f236_simulators.json`, `f236_shots.json` and
`exp5b_router.json`, in `experiments/phase2/results/`.

- **F218** (HW, 43.0 s): confirmatory test not met (42/mid: device
  3.84e-4 worse than greedy); below greedy and the best classical answer
  on all six instances. The device output shows no 200:1 rounding; the
  problem is strictly convex (the review's figures, Unverified until
  F240). Reviewed fresh-eyes before the write-up
  (13 observations).
- **F223** (SIM): the continuous sum-constrained form keeps correlation
  of at least 0.880 after the rounding; both integer forms keep 0. The
  emulator reaches the rounded problem's exact optimum on all six.
- **Experiment 5b** (SIM, exploratory): the proxy is accepted on S only;
  HGB nowhere; W not scored. Reviewed fresh-eyes (no verdict changed;
  three caveats).
- **F236** (SIM): three simulators agree to fidelity 1 - 6.4e-15; shot
  noise moves rank, not recall at the budget. F187 re-estimated: one
  20-qubit fit is about 17.7 hours on this laptop.
- **F229** (SIM): CVQBoost problems 4.8-9.6 dB; B5 QSVM 20.8-42.3 dB,
  11 of 12 over 23 dB.

## V2. Phase 5 checks

- **Acceptance criteria, walked with evidence**:
  - A (F222): `budget_met` and precision in every new budget entry; the
    guard and its red proofs (6dfa972).
  - B (F229): every stored device problem ranged, result with clean
    provenance (9eeca7e). F218's six new responses had no send-time
    record, so the Phase 5 suite failed; they are now ranged from their
    stored arrays, 5.0-5.4 dB (a9276bb, e7afccb).
  - C (F233): `run()` wiring, `emulator_arm` and `instance_row` tested
    with red proofs; the decisions guard exempts (file, id) pairs
    (bae3a06).
  - D (F223): P2-A13 (778edc4) before the module (361ace0) and result
    (449ecf6). On the continuous form, "greedy on the same integer grid"
    maps to greedy's selection evaluated on the rounded problem beside
    `exact_rounded` and the best classical answer (CHECKLIST-Phase2).
  - E (F218): the block shown as D3 and approved before the first call;
    6 calls, 43.0 s within the 120 s cap; every response stored through
    `device_store` (29967ee); the result beside F223 per instance with
    provenance; the verdict as P2-A17 (d238f83). The integer probes did
    not apply (P2-A13 chose the continuous form).
  - F (F227): the existing proofs pass in memory with no file-writing
    fallback; the hook test proves the mutation is applied in memory
    (646f542).
  - G (F197): one result with provenance and outcome blocks, labeled
    exploratory under D5 (4f09b58).
  - H (F210): untested and tested refusals each checked, red proofs
    (5443190, b386c95).
  - I (F236): fidelity test with red proofs; F106's scores reproduced;
    part 2 as shot noise under D4, result with provenance, labeled
    simulated (54b1b34, ec0ac0a).
  - J (F178): learning documents at their next versions,
    `test_learning_docs.py` green; the F178 card closed (d7edc13,
    b26e956, 4b4d55f).
- **Suite (local)**: `select_proofs.py --tests --base origin/develop`
  on the committed tree at 125f6e3 exited 0 (log kept in the session
  scratchpad). The first run failed and is the process note in V3. CI's
  full job waits for the first push, which waits for D6.
- **Refusals**: CI's diff-coverage step found 10 untested refusals over
  two pushes (f950670: 8; 6296e42: 2); each now has a test and a red
  proof (65ce6ae, b386c95). CI was green on b386c95.
- **Inventory**: three new rows (`test_f229_dynamic_range.py`,
  `test_f236_simulators.py`, `test_f236_shots.py`) with blank time
  cells; a full regeneration needs a run of every proof and was not
  made this sprint.
- **Fresh-eyes reviews**: Experiment 5b and F218, each before its
  write-up.

## V3. Process notes for the retrospective

- F218's convexity was findable before any metered second: a
  zero-metered check of the problem's smallest eigenvalue would have
  shown one optimum.
- The F218 runner wrote absolute paths into a public result; no guard
  checks for them (D6).
- CI found 10 refusals the local gate missed, across two pushes, before
  F210's `--refusals` existed.
- The 20-qubit timing came after part 2 was planned at 150 minutes;
  sizing before planning would have saved the replan (D4).
- `ClassifierBase.__init__` in eqc-models raises (`super(self)`); the
  runner sets attributes directly.
- The Phase 5 suite found two things the task commits missed: F229's
  result no longer covered the device store after F218's run, and four
  documents quoted 38 figures the figure guard could not resolve. Each
  was written without running `test_phase2_figures_resolve.py`; every
  figure was then checked against its stored value and registered.
