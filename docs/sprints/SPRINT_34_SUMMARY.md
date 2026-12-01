# Sprint 34 Summary: After Filing, the Filed Text Kept and First Tested

**Sprint**: 34 | **Dates**: 2026-11-21 to 2026-11-25
**Branch**: `feature/20261118_Sprint_34`
**PR**: #134 to `develop`, merged 2026-11-25. Released to `main` by PR #144.
**Issues**: #135-#143 (Tasks A-I); the Phase 5 fixes were timed as P5
**Cards**: F201, F202, F102, F200, F198, F197, F157 (split) and the F178 update
**Metered seconds**: **0**. No task called a device or a paid service.

Sources: `SPRINT_34_PLAN.md`, `SPRINT_34_VALIDATION.md`,
`SPRINT_34_DECISIONS.md`, `SPRINT_34_RETROSPECTIVE.md`, git history
`7bb54df..d113d5f`, PR #134. Written at Sprint 35 refinement, before
planning (3.2.1). The master plan is not a source.

## The objective, and where it stands

**The first sprint after the Phase 2 preregistration was submitted
(2026-11-18).** Keep the submitted text unchanged, put every later
change in a dated record, and run the filing's first test. Done.

- The sent text (commit b8e2c0e) is kept as
  `experiments/phase2/PREREGISTRATION_SUBMITTED_2026-11-18.md`;
  `experiments/src/test_phase2_prereg_filed.py` hashes the three
  copies; the tag `phase2-prereg-filed` points at b8e2c0e.
- Post-filing text goes in
  `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, entries P2-A1 to
  P2-A8 this sprint.
- Experiment 3's release rule was computed: met on one instance of six
  (42/mid), by about 6 parts per million of the objective (P2-A6 to
  P2-A8). The team lead released F25 for Sprint 35.
- Open: the filing venue (Q1: "not known yet").

## What was delivered

- **Task A (F201, #135)**: the outcome block reports the 0.1% alert
  budget beside the 0.5% one; the guard fails a new result without it.
- **Task B (F202, #136)**: the pre-push gate compares `--base` with
  HEAD by commit, not by name.
- **Task C (F102, #137)**: the amendments file and its first entries
  (D2 option 1).
- **Task D (F102, #138)**: the lock: the sent text restored, the hash
  test, the hook on the three paths, the tag (D3 option 1, Q2).
- **Task E (F200, #139)**: Experiment 3's release rule, P2-A6; P2-A7
  says what the pass compares: against greedy solved on the real
  problem, the pick loses by 0.000056.
- **Task F (F198, #140)**: F188 extended to 90 settings,
  `docs/phase2/F198_EXTENDED.md`. No gain holds across resolutions; the
  largest is 0.000024.
- **Task G (F197, #141)**: Experiment 5b's entry (P2-A3) and its
  saturation check (P2-A5): the new segment measure has room on every
  segment.
- **Task H (F157, #142)**: F157's remainder split into F204-F208, each
  with a cost quote (D4 option 1).
- **Task I (F178, #143)**: the learning documents' per-sprint update
  (versions 1.7, 1.6 and 1.6); each change-list entry says what the
  work did (Q4).
- **P5**: the Phase 5 fixes: the complete-check gate, CI's refusal
  coverage and the PR 134 review findings.

## What the reviews found

- **PR #134**: the independent review agent (four findings, all
  correct, all fixed; one became P2-A8, which withdrew two unrecorded
  figures from P2-A6) and Copilot (approval recommended, no open
  issue). A security review of the tag hook found five ways past a
  pattern match; D7 option 3 keeps the local hook, and F216 carries the
  fix.
- **CI's refusal-coverage step**: three refusals with no in-process
  test (recurring class; retrospective i1).
- **Improvement commits**: one short review, three wording and rule
  fixes, all applied (d113d5f).
- **CI**: green on d113d5f, the full job included.

## Decisions

- **At planning**: Q1 (venue not known); D1 (the team lead set the
  scope); Q2 (the sent text is b8e2c0e); D2, D3 and D4 (option 1 each).
- **During the sprint**: D5 and Q3 (no new section, no F209); Q4 (the
  change-list rewrite, as read).
- **At Manual Validation**: D6 option 1 (Experiment 5b in Sprint 35);
  D7 option 3 (the local tag hook only); F25 released; D8 option 1 (F25
  in Sprint 35, with the two cost probes and the first run approved in
  advance); D9 option 1 (the 5% alert budget, F217, first in Sprint
  35); D10 option 1 (an emulator arm in F25).
- **At the retrospective**: "i3. e, i4. a, i5. a, i6. b, i7. e, i8. a,
  i9. a", then "i1. a i2. a i10. a". i1, i2, i8 and i10 applied; F210
  and F213-F216 carded; i3 and i7 skipped and tracked.

## Effort

The ten timed tasks were estimated at 465 minutes; their recorded active
minutes total 363. Two rows understate the work: G (9 of 60) and H (2 of
45) ran with no timer or under another task's (i6, F215). E (84 against
45) and F (78 against 30) were real misses: their run times were
guessed, not measured (i7). Rows are in `docs/VELOCITY_LOG.md`.

## Next sprint readiness

Sprint 35 runs on `feature/20261125_Sprint_35`, cut from this sprint's
branch. Carried by the team lead's decisions: F217 first (D9), then
F25 with its emulator arm (D8, D10) and Experiment 5b (D6). Minor
items: regenerate `docs/testing/F180_TEST_INVENTORY.md`; re-read the
allocation balance before F25's first block.
