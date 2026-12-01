# Sprint 35 Manual Validation

**Sprint**: 35
**Branch**: `feature/20261125_Sprint_35` | **PR**: #145 (draft)
**Scope**: F217 (A, A2), F220 (H), F25 part 1 (B, C, C2, C3), F203 (D), minor
items (F), F178 (E), F219 (G). Issues #146-#156, all closed.
**Metered seconds**: 0. One allocation read (an HTTP GET, no job).

This file is the durable copy. The same items are listed to the screen at
handover: a pointer to a file is not a handover.

## Actions for the team lead

- **A1. Review the F25 entry and its result.** Read P2-A11 (the plan,
  written before the run) and P2-A12 (the result and a correction to
  P2-A9) in
  `D:\Data\Harold\github\hsbc-qfraud-phase2\experiments\phase2\PREREGISTRATION_AMENDMENTS.md`,
  and the write-up
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F25_EMULATOR.md`.
  Is the reading fair: worse than greedy on all six instances, a design
  error at 6 levels, and no detection finding?
- **A2. Answer D3: how the outcome block reports a budget that ties
  make it miss.** Full entry below, pasted from
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\sprints\SPRINT_35_DECISIONS.md`.
- **A3. Answer D4: what F218 sends to Dirac-3S.** Full entry below,
  from the same file.
- **A4. Judge the learning-document entries.** The newest change-list entry (2026-11-29)
  near the end of
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\learning\ML QML and QC Understandings about Quantum Advantage - Laymen terms.md`
  and the newest entries near the top of the two expert versions in the
  same folder. Is each detailed enough for its reader?

## Answers (team lead, 2026-11-29)

- **A2, D3: option 1.** Card F222 (Sprint 36, priority 19).
- **A3, D4: option 1.** Card F223 (Sprint 36, priority 19, before
  F218); F218 now depends on it.
- **A1: ok** (2026-11-30, "a1. ok"). The reading of P2-A11, P2-A12
  and the F25 write-up is accepted as fair.
- **A4: ok** (2026-11-30, "a4. ok"). The three learning-document
  entries are accepted.
- Manual Validation complete (team lead, 2026-11-30).

## For information (no action needed)

## V1. Results

- **The 5% budget (F217, P2-A9)**: every new outcome block records
  `at_high_budget_on_test`; the guard fails a new block without it,
  proven red; no existing result rewritten.
- **The run-for-learning rule (F220, P2-A10)**: in CLAUDE.md,
  `SPRINT_PLANNING.md` and `BACKLOG_REFINEMENT.md`, with the
  chosen-defaults rule.
- **F25's emulator arm (P2-A11, P2-A12)**, exploratory, zero metered:
  - the search reached the exact optimum on 20 of 20 small cases;
  - worse than greedy on all six instances, 0.009-0.050 at 16 levels,
    0.004-0.014 at the level counts that fit 949;
  - at 6 levels on the 25-learner instances the sum target is out of
    reach, so the cut chose the learners (the subject of D4);
  - at 5% the tie rule flags every row in 10 of 24 selections (the
    subject of D3); no detection finding.
- **F203**: `test_decisions_stored_in_full.py` fails a Q, D or i entry
  missing any required field, one case per field, each kind proven red.
- **Allocation read**: recorded in
  `experiments/results/allocation_reads.json` (b8433ab).
- **Renumbering**: the amendments are numbered in writing order, so
  the 5% budget is P2-A9, the rule P2-A10 and F25's entry P2-A11; dated
  notes in the plan and the Sprint 34 and 35 decisions files say so.

## V2. Phase 5 checks

- **Acceptance criteria, walked with evidence**:
  - P2-A9 (f84e916) before the 5% code (51833b2); the guard's 5% proof
    goes red; the only result files the branch changes are the new
    `f25_emulator.json` and the appended `allocation_reads.json`.
  - P2-A10 (c3e03ae) before P2-A11 (d034d39); the rule is in CLAUDE.md,
    `SPRINT_PLANNING.md` and `BACKLOG_REFINEMENT.md`.
  - P2-A11 (d034d39) before the first run (25d9533, result 83b3335);
    it is item A1 above.
  - The integer mode matches exact enumeration on 20 small cases
    (`test_dirac3_emulator_integer.py`) and on the run's own check
    (20 of 20); each refusal has a test and a red proof.
  - Six rows with provenance (25d9533, clean tree); per method the gap
    to the best classical answer (a bound, so labeled) and to greedy,
    learners shared and, per arm, the sample spread; every selection
    has its block at 0.5%, 0.1% and 5%.
  - F203's check: one case per field, each kind proven red (b06f8f2).
  - Learning documents at their next versions; `test_learning_docs.py`
    green (59f6845).
  - Inventory regenerated (98ce16b); allocation read recorded (b8433ab).
- **Local suite (Phase 5, parallel and serial)**: four failures.
  - `test_complete_checked.py`: real; `f25_emulator.run` fixed in
    e7108e2 with a test and red proof.
  - `test_test_inventory.py`: the three new test files; fixed by the
    regenerated inventory.
  - `test_evidence_immutability.py` (one case) and
    `test_closeout_plan_gate.py` (one case): pass when rerun alone;
    they failed under parallel load (a pygments regex error and a
    module that would not import inside a hook subprocess).
- **Pre-push gate**: first run red on the complete-check; the rerun on
  98ce16b passed, and the branch is pushed.
- **CI**: red on 98ce16b (run 46345523616). Refusal coverage found
  e7108e2's raise inside `run()`, which no test can call; fixed in
  a9df221 (`result_doc`, with a test and red proof). On 8fa4283 the
  push job passed and the full job failed one red proof: Task A's 5%
  line moved the 0.1% writer proof's target, and the injection refused
  (fixed in d5de888). On f22737a CI is green, the full job included.
- **Fresh-eyes review of the F25 result**: 21 observations, each
  reflected in P2-A12 and the write-up, before the write-up.

## V3. Process notes for the retrospective

- **Finished tasks cannot be reopened (three times).** `--finish-task A`
  ran in the same command as a commit the CHANGELOG hook then blocked,
  so the code went in under A2 (#154). Two Phase 5 fixes to Task C's
  module then needed C2 (#155) and C3 (#156), each a new issue only to
  get a running timer. A recurring class: a candidate for an
  improvement.
- **The new refusal was added where no test can reach it.** e7108e2
  put the raise in `run()`; local tests passed, and CI's refusal
  coverage caught it. Checking refusal coverage locally before the push
  would have caught it one round earlier.
- **Overlapping proof runs.** A proof run started with `&` was still
  running when `ps` (Git Bash, which does not list Windows processes)
  showed none, and a second run was started. One run saved the other's
  mutated module as its original and restored it, leaving `if False:`
  in the working copy of `f25_emulator.py`. Nothing committed carried
  it (25d9533 has the check); the line was restored by hand and the
  proofs rerun alone. The fresh-eyes review read the mutated working
  copy and reported it (its observation 21).
- **Task B's actual (6 minutes)** is far below its 30-minute estimate.
