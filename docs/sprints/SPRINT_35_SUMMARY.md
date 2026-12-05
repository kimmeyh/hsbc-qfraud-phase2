# Sprint 35 Summary: The 5% Alert Budget and Experiment 3's Amendment

**Sprint**: 35 | **Dates**: 2026-11-28 to 2026-11-30
**Branch**: `feature/20261125_Sprint_35`
**PR**: #145 to `develop`, merged 2026-11-30. Released to `main` by PR #159.
**Issues**: #146-#158 (Tasks A-H, the fixes A2, C2 and C3, the review
fixes R and the retrospective improvements I)
**Cards**: F217, F220, F25 part 1, F203, F219 and the F178 update
**Metered seconds**: **0**. The allocation read (Task F) is an HTTP GET
that submits no job.

Sources: `SPRINT_35_PLAN.md`, `SPRINT_35_VALIDATION.md`,
`SPRINT_35_DECISIONS.md`, `SPRINT_35_RETROSPECTIVE.md`, git history
`8cc1613..783465d`, PR #145. Written at Sprint 36 refinement, before
planning (3.2.1). The master plan is not a source.

## The objective, and where it stands

**Add the 5% alert budget to every result, and run Experiment 3's
zero-metered part: its amendment and an emulator arm.** Done, with one
finding that changes the device run.

- Every new outcome block reports recall at 5% beside 0.5% and 0.1%
  (P2-A9).
- Experiments now run for what they teach: an unmet release rule labels
  a run exploratory instead of blocking it (P2-A10); the Phase 1 and 2
  rules are chosen defaults, since the project was not accepted into
  Phase 2.
- F25's emulator arm (P2-A11) is worse than greedy on all six
  instances (P2-A12). The PR review then found that the 200:1 rounding
  kept only 1 or 2 distinct off-diagonal values per instance
  (`experiments/phase2/results/f25_rounding.json`; a dated correction
  under P2-A12), so the emulator searched an almost data-free problem.
- D5 option 4: F223 (Sprint 36) picks the form Dirac-3S accepts that
  keeps the most data, the emulator runs on exactly that form, and F218
  runs it on Dirac-3S.

## What was delivered

- **Task A (F217, #146)**: amendment P2-A9; `outcome_record.record`
  writes the 5% block; the guard requires it on new results.
- **Task H (F220, #147)**: amendment P2-A10 and the same rule in
  CLAUDE.md, `SPRINT_PLANNING.md` and `BACKLOG_REFINEMENT.md`.
- **Task B (F25, #148)**: amendment P2-A11, the device arm and the
  emulator arm.
- **Task C (F25, #149)**: the emulator's integer-level mode, tested
  against exact enumeration, and the emulator arm's result (P2-A12).
- **Task D (F203, #150)**: a guard that fails a Q, D or i entry missing
  a required field.
- **Task F (minor, #151)**: the test inventory regenerated; the
  allocation balance read.
- **Task E (F178, #152)**: the learning documents' next versions.
- **Task G (F219, #153)**: the plan shown for approval and open items
  re-asked in full (executed 2026-11-29, no timer).
- **A2, C2, C3 (#154-#156)**: Phase 5 fixes to A and C, each opened as a
  new task only to get a timer (retrospective i1).
- **R (#157)**: the PR #145 review fixes and the F25 rounding check.
- **I (#158)**: `--reopen-task`, the i5 and i6 rule lines, the backlog
  cards, and the short review's fix.

## What the reviews found

- **PR #145**: Copilot (one comment, fixed) and four review agents. The
  main finding was the rounding (above). Others: the decisions guard
  gained fields and a count check; F25's module gained refusals and
  tests; the 5% tie share was corrected in three documents. Carded,
  not fixed: the `run()` wiring and two helpers without direct tests,
  and the guard's file-level exemption (F233).
- **Phase 5**: an untested refusal (recurring class, F210), a proof
  target moved by another change, overlapping proof runs, and two
  load-only test failures (F228).
- **Improvement commits**: one short review; a second `--reopen-task`
  counted the earlier time twice, fixed with a test and its proof
  (8a89992).
- **CI**: green on 783465d, the full job included (run 46529449835,
  checked by hand 2026-11-30).

## Decisions

- **At planning**: D1 option 1 (scope); Q1 option 1 and D2 option 1
  (experiments run for what they teach; Experiment 3 scored on the
  next fold).
- **At Manual Validation**: A1 and A4 ok; D3 option 1 (F222, the
  outcome block says when a budget was not met); D4 option 1 (F223);
  F224 carded (QML simulated classically, for learning); D5 option 4
  (the best possible Dirac-3S run and the emulator on exactly the same
  problem).
- **At the retrospective**: "i1. b, i2. e, i4. a, i5. a, i6. a, i7. a,
  i8. e, i10. a, i11. b, i12. a", then "i3. c i9. a i13. e". i1, i5 and
  i6 applied; F227-F229 and F231-F233 carded; i11 folded into F223; i2,
  i8 and i13 skipped and tracked.

## Effort

The eight planned tasks were estimated at 350 minutes (A 45, H 45, B
30, C 110, D 45, F 15, E 45, G 15). Their recorded active minutes
total 242, with G untimed. Three fix tasks (A2, C2, C3) record 1 minute
each, because a new task was opened only to get a timer (i1, now
`--reopen-task`). The unplanned work was R (128 minutes) and I (about
111 minutes over four timed runs). Rows are in `docs/VELOCITY_LOG.md`.

## Next sprint readiness

Sprint 36 runs on `feature/20261130_Sprint_36`, cut from develop.
Carried by the team lead's decisions: F222, F229, F233 and F223 before
F218, the Dirac-3S run (D3, D4, D5, i7, i12). The two cost probes and
the first run are approved in advance (Sprint 34 D8); the run's block
is still shown for approval first. Scope is Sprint 36 D1 and D2.
