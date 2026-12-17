# Sprint 37 Retrospective

**Sprint**: 37, S on a later month, six device blocks, a non-convex
problem, a free gate simulator suite
**Date**: started 2026-12-14, at Manual Validation; feedback 2026-12-15
**Scope**: F238 (A), F205 (B, not run: D9 option 2), F240 (C), F239 (D),
F237 (E), F242 (F), F221 (G), F224 (H), F231 (I), F207 (J), F208 (K),
F204 (L), F206 (M), F161 (N), F143 (O), F244 (P), F245 (Q), learning
documents (R). Issues #174-#191. Draft PR #173.
**Effort**: `.claude/sprint_status.json` `task_actuals`, against the
plan's estimates. See category 3.
**Metered seconds**: 1,958 (F208 12.0, F206 1,112, F143 210, F161 296,
F204 328), each block approved (D10 to D15).

## Scoring, both roles

The team lead scored every category **Very Good**. Claude scored six
lower. The improvements come from the lower scores, the PR 173 review
findings, a defect found during this retrospective (i7) and the team
lead's request of 2026-12-14 (i1).

| Category | Team lead | Claude |
|---|---|---|
| Effective while as efficient as reasonably possible | Very Good | **Good** |
| Testing approach | Very Good | **Good** |
| Effort accuracy | Very Good | **Good** |
| Planning quality | Very Good | **Good** |
| Model assignments | Very Good | Very Good |
| Communication | Very Good | **Good** |
| Requirements clarity | Very Good | Very Good |
| Documentation | Very Good | **Good** |
| Process issues | Very Good | **Good** |
| Risk management | Very Good | Very Good |
| Next sprint readiness | Very Good | Very Good |
| Architecture maintenance | Very Good | Very Good |
| Assigned coding agents quality | Very Good | Very Good |

Team lead: minor function updates "none"; backlog additions "none";
questions before ending the sprint "none".

## Sprint 37 Retrospective Feedback

The team lead gave combined Product Owner, Scrum Master and Lead
Developer feedback on 2026-12-15, with "Manual Validation complete",
recorded verbatim under each of the three roles. Claude's lines are from
`docs/sprints/drafts/SPRINT_37_RETROSPECTIVE_claude_draft.md`, with the
review findings added.

### 1. Effective while as Efficient as Reasonably Possible
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. 17 of 18 tasks done; B (F205)
  not run by D9 option 2. Six device blocks used 1,958 metered seconds,
  each inside its approved cap. Rework: CI's diff coverage found 33
  refusal lines no test ran (dbcefec), and CI failed two tests on
  d2bb99c (P2-A29's Kind line, F229's unranged responses; 7d09f7a).
  Each cost a push and a CI round that a local check could have saved
  (i2). The PR 173 review found 7 defects, 4 of them high (i4 to i6).

### 2. Testing Approach
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Refusals and resume paths had
  tests with red proofs, and the F204 cap check refused a call rather
  than overspend. But the local gate does not run diff coverage, so 33
  untested lines were found only in CI (i2). No test ran a module's
  `--replace` path, so 8 modules refused every rerun (i4).

### 3. Effort Accuracy
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Actual 842 task minutes
  against 1,845 planned (46%). Three non-device tasks (J, Q, I) took
  under a fifth of their estimates, the `[no-history]` pattern
  `docs/VELOCITY_LOG.md` already records. The device tasks K, N and O
  ran over (84, 100 and 100 against 60), because their timers counted
  the queue wait; B counted 90 minutes of idle time with no run.

### 4. Planning Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Task R (the learning
  documents) depended on A, B, C and P, not on the device tasks K to O.
  So the documents' Sprint 37 entries were written on 2026-12-11, before
  any device result, and the team lead saw no device results in them
  (A6; i3). F204's cap was approved from one cost estimator and enforced
  with another, so it refused seed 51 (D15; review finding 2).

### 5. Model Assignments
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The advisor caught an
  unverified cause claim in the validation file and D16's framing error
  before either was relied on. The review agent found 7 defects the main
  loop missed.

### 6. Communication
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. D16's first answer ("a
  simulator cannot beat the best classical method") answered a narrower
  question than the team lead's goal: better predictions than the
  published best, by any method. Corrected on 2026-12-15 with a dated
  note and D18.

### 7. Requirements Clarity
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. That goal surfaced at
  Manual Validation and is now recorded (D16's note).

### 8. Documentation
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Every result page names its
  result file and passes the figure guard. But two pages stated causes
  that were not checked against the code or the right file: F204's
  ("the quote learns from the ledger") and F208's ("7 of 10 seeds
  differ") (i5). The learning documents lagged the device results until
  A6 (i3).

### 9. Process Issues
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. A run log written into the
  results folder left an untracked file, so the gate exited 2 and the
  push was blocked. A stopped test run left one red proof's mutation in
  `test_decisions_stored_in_full.py`, which made that guard vacuous
  until `git diff` showed it (i7).

### 10. Risk Management
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. All metered work stopped
  for per-block approval (D10 to D15); every block stayed inside its
  cap; the balance was read before and after (6,362 s left).

### 11. Next Sprint Readiness
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. F246, F249, F232, F250
  and F252 are carded for Sprint 38. D18 is open.

### 12. Architecture Maintenance
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. Amendments P2-A17 to
  P2-A30 were committed before their runs; P2-A31 corrects P2-A30 by a
  new entry, as the file's rule requires; every new result carries
  provenance and, where scored, the outcome block.

### 13. Minor Function Updates for the Next Sprint Plan
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: none beyond the improvements below.

### 14. Function Updates for the Future Backlog
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: F250 and F252 (from D16 and D17,
  carded); F253 if D18 is answered 1 or 2.

### 15. Assigned Coding Agents Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The PR 173 review agent's
  7 findings were each confirmed against the code or the result files
  and fixed; none was a false positive.

### 16. Questions to be discussed before ending the sprint
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: D18 (a comparison against the best
  published results, under their own protocols).

## Review findings and their classes (input to the improvements)

PR 173 reviews of 2026-12-15: pr-review-toolkit (7 findings, each
confirmed and fixed) and Copilot (requested and verified on the
timeline; see the PR for its result).

- **F204's cause** (high): the page, the registry and P2-A30 said the
  cap check's quote learned from the ledger; it is a fixed fit. Fixed;
  P2-A31 corrects P2-A30.
- **Two estimators** (high): the F157 block was approved with
  `qpu_cost_model.quote` and gated with `f218_device.price`. Fixed: one
  function, shown in the block.
- **F208's reference** (high): the page compared the device with the
  exact solve of a different problem. Fixed: 10 of 10 seeds match.
- **`--replace` unreachable** (high): 8 modules. Fixed, and a guard.
- **F208's unread row** (medium): no "paid, not read" save. Fixed.
- **F244's balance** (medium-low): skipped on a timeout or a failed
  read. Fixed.
- **The grep hook** (medium): 10 evasion forms. Fixed.
- **Classes**:
  - A module that copies a pattern from a sibling, incompletely (the
    `replace` reason, the unread row): recurring (Sprint 36's module
    constant where a run argument belongs, in two modules). i4.
  - A document that states a cause in the code, or a comparison,
    without opening the function or the right file (F204, F208):
    recurring (Sprint 36's review figures with no script behind them).
    i5.
  - A guard narrower than the forms it guards (the grep hook):
    recurring (Sprint 36's absolute-path guard). i6.
  - Two estimators for one budget: single; root cause: F157 was built
    from F218's gate and F25's quote without either naming the other.
  - A balance check on the happy path only: single; root cause: the
    early return was added for the timeout after the check was written.

## Improvements proposed

Format: `docs/SPRINT_RETROSPECTIVE.md` step 5. Test impacts are best
guesses unless marked measured. Items raised before Phase 6 are stored
here first, so they are not lost.

### i1. A run with zero metered seconds gets a cap of at least 4 hours
- **What it is:** a default cap rule for runs that spend no metered
  device time (local CPU, simulators, emulators, free cloud simulators
  at 0 credits). The cap is the larger of 4 hours and 3 times the
  approved estimate. The approved estimate is the run-time estimate in
  the run's amendment entry, or, when the entry gives none, the task's
  estimate in the approved sprint plan. The rule goes in
  `docs/SPRINT_PLANNING.md` (beside the capability pre-flight) and in a
  procedure entry P2-A31 in
  `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, for entries written
  after it. Metered caps (Criterion H) do not change. Entries already
  committed are not edited.
- **Source:** the team lead's request at Sprint 37 Manual Validation
  (2026-12-14), on F240's line "Zero metered seconds; run time 743 s,
  under the 20-minute cap": "we need to adjust caps where there is zero
  metered seconds to 4 hours or 300% of approved estimate for these -
  please find the rule and propose and adjustment".
- **What it prevents and/or catches:** prevents a free run from being cut
  short, or scaled down, by a cap chosen per entry with no stated basis.
  Stage: the backlog item and the sprint card (the entry is written
  from them).
- **Long-term value:** every zero-metered experiment from Sprint 38 on
  uses it (F246, and F250 and F252 if carded), and the cap stops being a
  number chosen again for each entry.
- **Evidence:**
  - The rule as found: there is no single rule. Each amendment entry
    sets its own cap: 60 minutes (line 729 of the amendments file), 30
    minutes (F238), 20 minutes (F240, P2-A19), 45 minutes (twice) and 2
    hours (F224, P2-A22). The filed Phase 2 preregistration sets a
    120-minute size rule for some experiments ("project at 120 minutes
    or less, they run"; `PREREGISTRATION_FINAL.md` lines 866 and 1061),
    and F166's seeds ran "with no time cap" (Sprint 30 D4 and D5).
  - A cap changed the design of a free run at least twice: F111
    (Sprint 28) projected 825 minutes against its 120-minute cap, so no
    seed ran at full size and the seed count went to Manual Validation;
    F166 (Sprint 30) had 3 seeds under its 120-minute cap, below the 8
    at which its Wilcoxon test can reject, and D4 and D5 removed the
    cap. The time these cost is not measured.
  - In Sprint 37 no cap stopped a free run (F240 743 s against 20
    minutes, F224 828 s against 2 hours).
- **Pros and cons:** pro: a free run is limited by what it teaches, not
  by a number set before its size was known. Con: a 4-hour run is
  longer than the sprint time target of 1 to 2 hours, so such a run must
  go in the background while other tasks continue, and a long run can
  still hold up Manual Validation.
- **Prevention or control:** prevention.
- **Extends:** the amendment entry's **Cap** line and
  `docs/SPRINT_PLANNING.md`; new as a default, because no rule existed.
- **Effort:**
  - a: 20 minutes, 2 files (`docs/SPRINT_PLANNING.md` and the
    amendments file, through its form guard
    `test_phase2_prereg_amendments.py`). Test impact: 0 s (best guess:
    no new test; the form guard already runs on the file).
  - b: as a, 20 minutes, 2 files, 0 s.
  - c: as a, 20 minutes, 2 files, 0 s.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now, at Phase 6: the cap for a zero-metered run is the LARGER of
    4 hours and 3 times the approved estimate. Pro: no free run is cut
    short below 4 hours. Con: a run can pass the sprint's 1 to 2 hour
    target, so it runs in the background. **(Recommendation)**
  - b. Now, at Phase 6: the cap is the SMALLER of 4 hours and 3 times
    the approved estimate. Pro: no free run passes 4 hours. Con: a run
    with a short estimate keeps a short cap (a 30-minute estimate gives
    a 90-minute cap).
  - c. Now, at Phase 6: the cap is 3 times the approved estimate, with
    no 4-hour floor or ceiling. Pro: scales with the run. Con: a wrong
    estimate gives a wrong cap.
  - e. Skip for this sprint, track it. Pro: no time. Con: caps stay
    chosen per entry.
- **Answer (team lead, 2026-12-15): a** ("i1. ... a"). Done at Phase 7
  step 7 with the other retrospective changes. The procedure entry is
  P2-A32: P2-A31 became the correction to P2-A30 (review finding 1).

### i2. The pre-push gate runs the refusal check
- **What it is:** `scripts/select_proofs.py --tests` also runs its
  `--refusals` step (the changed modules' own tests under branch
  coverage, then `refusal_coverage.py`) when the diff changes a module
  under `experiments/` or `scripts/`. A passing run is recorded only
  when both pass, so the pre-push hook (`scripts/check_pre_push.py`)
  refuses a push whose changed refusals no test ran. The per-task line
  in `docs/SPRINT_CHECKLIST.md` (line 37) stays as the earlier check.
- **Source:** category 1 and 2, Claude; CI's diff coverage found 33
  untested refusal lines after a push (fixed in dbcefec).
- **What it prevents and/or catches:** prevents an untested refusal
  from reaching CI. Stage: development (the push). The per-task rule
  already exists, but it depends on being remembered; this makes it
  part of the gate that every push must pass.
- **Long-term value:** every sprint changes modules with refusals; the
  CI round each miss costs is removed for good.
- **Evidence:** this sprint, 33 lines in 11 modules found in CI, one
  push and one CI round (about 15 minutes, best guess from the CI run
  time). Sprint 34 i1 and Sprint 36 F210 built `--refusals` for the
  same class; it existed this sprint and was not run at each task end
  (how often is not measured).
- **Pros and cons:** pro: no reliance on memory. Con: a push that
  changes modules takes longer.
- **Prevention or control:** prevention.
- **Extends:** `select_proofs.py --tests` and the pre-push hook (F210's
  `--refusals`); nothing new.
- **Effort:**
  - a: 45 minutes, 3 files (`select_proofs.py`, `test_select_proofs.py`,
    `SPRINT_CHECKLIST.md`). Test impact: best guess +1 to 3 minutes per
    gate run that changes a module (the changed modules' tests run again
    under coverage, about 1.3 times their plain time); 0 on a
    document-only push.
  - b: as a, backlogged; 0 now.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: `--tests` runs `--refusals` when a module changed. Pro: the
    next sprint starts with it. Con: 45 minutes now. **(Recommendation)**
  - b. Backlog as F254, priority 20, Sprint 38. Pro: no time now. Con:
    one more sprint without it.
  - e. Skip, track it. Pro: no time. Con: the CI round recurs.
- **Answer (team lead, 2026-12-17): a** ("i2. a").

### i3. The learning documents follow every result, not only the planned ones
- **What it is:** two rule changes. In `docs/SPRINT_PLANNING.md`, the
  standing learning-documents task depends on every task that produces
  a result, device blocks included. In `docs/SPRINT_CHECKLIST.md` Phase
  5 ("Learning documents updated"), a result that lands after that task
  closes reopens it (`update_sprint_status.py --reopen-task`) before the
  next validation list is shown.
- **Source:** category 4 and 8, Claude; the team lead's A6 (2026-12-14):
  "Opened the documents and not seeing any changes for this sprint".
- **What it prevents and/or catches:** prevents a validation list that
  asks the team lead to judge documents missing the sprint's main
  results. Stage: the sprint plan (the task's dependencies) and the
  sprint process (the reopen rule).
- **Long-term value:** device blocks often run late in a sprint, after
  approval; without the rule their results miss the documents every
  time.
- **Evidence:** once, Sprint 37: Task R closed 2026-12-11; the six
  device results came 2026-12-12 and 2026-12-13; the documents gained
  them only on 2026-12-14 after A6 (about 30 minutes of rework and one
  validation round).
- **Pros and cons:** pro: the documents match the sprint when judged.
  Con: Task R can run twice in a sprint.
- **Prevention or control:** prevention.
- **Extends:** the Phase 5 checklist line and the standing task; no new
  guard.
- **Effort:**
  - a: 15 minutes, 2 files. Test impact: 0 s (rule text only).
  - c: a, plus a check in `test_learning_docs.py` that the newest
    change-list date is not earlier than the newest result file's
    commit; 60 minutes, 3 files; best guess +1 s per suite run.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: the two rule changes. Pro: cheap and at the earliest stage.
    Con: rule text only, no check. **(Recommendation)**
  - c. Now: a plus the date check. Pro: caught even if the rule is
    missed. Con: a date check can pass on an entry that says nothing
    about the new result.
  - e. Skip, track it. Pro: no time. Con: A6 can recur.
- **Answer (team lead, 2026-12-17): c** ("i3. c").

### i4. A device module's unread-row save is checked by the device guard
- **What it is:** `experiments/src/test_device_store_required.py` gains
  a scan: every Phase 2 module that calls `eqc_submit.metered_fit` sets
  `"submitted_reading"` and refuses it on resume (both strings present),
  as `f157_device_lanes.py` and `f161_b4_device.py` do. With a red proof.
  The `replace` half of this class is already prevented by this
  sprint's new scan in `test_result_writer_required.py`.
- **Source:** review findings 4 and 5 (PR 173), the class "a module that
  copies a pattern from a sibling, incompletely".
- **What it prevents and/or catches:** prevents a new device module that
  loses the paid response's row when a read fails. Stage: development
  (the suite fails the module).
- **Long-term value:** every new device lane is written by copying a
  sibling; the scan makes the safe pattern a requirement, not a memory.
- **Evidence:** this sprint, 2 modules copied incompletely (8 for
  `replace`, 1 for the unread row); Sprint 36, 2 modules with a constant
  where a run argument belonged. Time lost: one review round each (not
  measured separately).
- **Pros and cons:** pro: cheap, in an existing guard. Con: a string
  scan can be satisfied by a comment.
- **Prevention or control:** prevention.
- **Extends:** `test_device_store_required.py` (the device-store rule).
- **Effort:**
  - a: 30 minutes, 1 file. Test impact: best guess +1 s per suite run
    (one more text scan).
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: the scan and its red proof. Pro: closes the class for device
    modules. Con: a text scan, not a behavior test. **(Recommendation)**
  - e. Skip, track it. Pro: no time. Con: the next device module may
    copy f208's old form.
- **Answer (team lead, 2026-12-17): a** ("i4. a").

### i5. A cause stated about the code names the function it was read from
- **What it is:** a rule in `docs/SPRINT_CHECKLIST.md` Phase 4 (the
  result-page line): a result page or amendment entry that states why
  the code did something names the function and file it read
  (`f218_device.price`), and a comparison names the result file it
  compares with, checked against the module's own constant for that
  file.
- **Source:** review findings 1 and 3 (PR 173), the class "a document
  that states a cause or a comparison without opening the function or
  the right file".
- **What it prevents and/or catches:** prevents a plausible cause from
  entering a page or an append-only amendment. Stage: development
  (writing the page).
- **Long-term value:** an amendment cannot be edited; a wrong cause in
  one costs a correction entry every time.
- **Evidence:** this sprint, 2 (F204's cause, F208's reference); Sprint
  36, review figures with no script behind them (i3 there). Each cost a
  correction and a review finding.
- **Pros and cons:** pro: costs a few words per claim. Con: rule text;
  nothing checks it.
- **Prevention or control:** prevention.
- **Extends:** the Phase 4 result-page line; new as a rule.
- **Effort:**
  - a: 10 minutes, 1 file. Test impact: 0 s.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: the rule. Pro: cheap. Con: not enforced.
    **(Recommendation)**
  - e. Skip, track it. Pro: no time. Con: the class recurs.
- **Answer (team lead, 2026-12-17): a** ("i5. a").

### i6. A refusal guard lists the forms it does not cover before it ships
- **What it is:** a card acceptance line in `docs/SPRINT_PLANNING.md`
  (the card template): a guard that refuses a command or a pattern lists
  the tool's equivalent forms from its primary documentation (for grep:
  abbreviated long options, wrappers, subshells, `sh -c`), and each is
  either refused with a test or named as not covered, with the reason.
- **Source:** review finding 7 (PR 173), the class "a guard narrower than
  the forms it guards".
- **What it prevents and/or catches:** prevents a guard that blocks the
  form seen and passes its equivalents. Stage: the backlog item.
- **Long-term value:** every new hook or refusal guard is written from
  the one form that caused it; the list makes its coverage explicit.
- **Evidence:** this sprint, 10 evasion forms in the grep hook; Sprint
  36, the absolute-path guard missed 3 forms. Each cost a review finding
  and about 60 minutes of fixes (this sprint's, measured from the edit
  times).
- **Pros and cons:** pro: coverage is decided at the card, not found by
  review. Con: about 15 minutes more per guard card.
- **Prevention or control:** prevention.
- **Extends:** the card template's acceptance line for guards (each
  refusal with a red proof).
- **Effort:**
  - a: 10 minutes, 1 file. Test impact: 0 s.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: the acceptance line. Pro: cheap, earliest stage. Con: rule
    text only. **(Recommendation)**
  - e. Skip, track it. Pro: no time. Con: the class recurs.
- **Answer (team lead, 2026-12-17): a** ("i6. a").

### i7. A red proof's mutation survives a stopped test run
- **What it is:** `experiments/src/injection.py` writes each file's
  original bytes to a gitignored sidecar (`<file>.injection_backup`)
  before it mutates the file, and deletes it after the verified
  restore. At its next start, and at the start of
  `select_proofs.py --tests`, a sidecar left behind is restored and
  reported. With a test and a red proof.
- **Source:** category 9, Claude; found 2026-12-15 in this
  retrospective.
- **What it prevents and/or catches:** a stopped run (TaskStop, a
  closed terminal) skips `injection.py`'s `finally` restore, and the
  mutated guard is left in the tree. The mutation makes the guard
  vacuous, and the suite reads green. Stage: testing; it restores and
  reports, so the next run cannot pass on the mutation.
- **Long-term value:** every sprint runs red proofs in the background;
  any stop of one can leave a vacuous guard, and it is the failure this
  repository's red-proof rule exists to prevent.
- **Evidence:** once, 2026-12-15: a stopped run left `pass` in place of
  `miss.append("**What it prevents")` in
  `test_decisions_stored_in_full.py`. It was found only because the
  next run's proof refused a guard that was already failing, and `git
  diff` showed the change. About 10 minutes.
- **Pros and cons:** pro: a stopped run cannot leave a silent vacuous
  guard. Con: one more file write per proof.
- **Prevention or control:** control: the stop itself cannot be
  prevented (a kill skips every `finally`), so the recovery is the
  earliest point that can act.
- **Extends:** `injection.py`'s restore check (Sprint 26 IMP-4).
- **Effort:**
  - a: 45 minutes, 3 files (`injection.py`, its test, `.gitignore`).
    Test impact: best guess under 1 s per gate run (one small file write
    and delete per proof).
  - b: as a, backlogged; 0 now.
  - e: 0 minutes.
- **Options for implementing:**
  - a. Now: the sidecar and the recovery. Pro: closes it before the next
    background proof run. Con: 45 minutes now. **(Recommendation)**
  - b. Backlog as F255, priority 15, Sprint 38. Pro: no time now. Con:
    a stop before then can leave a vacuous guard.
  - e. Skip, track it. Pro: no time. Con: relies on `git diff` being
    read.
- **Changed since asked (2026-12-16):** the team lead asked for a
  design that a stopped run cannot affect at all (prevention), with no
  sidecar. This note adds that design as options c and d. The text
  above is not edited.
  - **Design:** a red proof never writes the working tree. Proofs run
    in a disposable copy of the repository: a detached `git worktree`
    at a short temp path, with the uncommitted files copied over it.
    `injection.py` refuses any write to a file whose tree has no
    `.proof_copy` marker, so a mutation of the tracked tree cannot
    happen. A stopped run leaves only a stale copy, which the next
    run deletes and makes again. F227's in-memory mode is not
    changed; this covers what it cannot reach (test files, hooks,
    documents).
  - **Measured 2026-12-16:** one worktree takes 16 s (most of it is
    Windows file creation), so one copy is made per gate run, not per
    proof. The scratchpad path is too long for the device-sample
    file names, so the copy goes at a short temp path. The proofs find
    their files from `__file__` (sampled: the `ROOT` constants and the
    `run_pytest` targets), so they work in the copy with no edits.
  - **Not verified:** whether any proof needs a gitignored file (data
    or a local configuration file) that a worktree does not hold. The
    build runs every proof in the copy and lists any that fail.
  - **Existing control:** the pre-push gate requires a clean committed
    tree, so a left mutation blocks the push. The exposure is local:
    the time between a stopped run and the next `git status`.
  - **Effort for c and d:** about 120 minutes, 4 files
    (`injection.py`, `select_proofs.py`, their tests), plus the fixes
    for any proof that fails in the copy (not known until run). Test
    impact: about 16 s per gate run.
  - **Options added:**
    - c. Now: the disposable copy and the write refusal. Pro: a stop
      cannot leave a mutated tracked file; no recovery step. Con:
      about 120 minutes now, past the 1-2 hour sprint target.
    - d. Backlog c as F255, priority 15, Sprint 38, about 120 minutes.
      Pro: the full prevention, planned and estimated. Con: until
      then, only the pre-push clean-tree check catches a left
      mutation. **(Recommendation, replaces a: the prevention you
      asked for, at a cost that belongs in a sprint, and the push is
      already protected until then)**
- **Answer (team lead, 2026-12-17): d** ("i7. d"). Carded as F255.

## Improvement Decisions

| # (i1-in) | Title | Alternative taken (a-z) | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|
| i1 | Zero-metered cap of at least 4 hours | a | 20m | now |
| i2 | The pre-push gate runs the refusal check | a | 45m | now |
| i3 | The learning documents follow every result | c | 60m | now |
| i4 | The device guard checks the unread-row save | a | 30m | now |
| i5 | A stated code cause names its function | a | 10m | now |
| i6 | A refusal guard lists the forms it does not cover | a | 10m | now |
| i7 | A red proof's mutation survives a stopped run | d | 120m (F255) | backlog |

Answers verbatim (team lead, 2026-12-15 for i1, 2026-12-17 for the
rest): "i1 ... a"; "i2. The pre-push gate runs the refusal check a";
"i3. The learning documents follow every result, not only the planned
ones c"; "i4. The device guard checks that a device module saves the
unread row a"; "i5. A claim about why the code did something names the
function it was read from a"; "i6. A refusal guard lists the forms it
does not cover before it ships a"; "i7. A red proof's mutation survives
a stopped test run d". D18: "1" (F253 carded).
