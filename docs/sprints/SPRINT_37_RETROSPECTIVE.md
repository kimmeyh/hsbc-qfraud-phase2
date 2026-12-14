# Sprint 37 Retrospective

**Sprint**: 37, S on a later month, six device blocks, a non-convex
problem, a free gate simulator suite
**Date**: started 2026-12-14, at Manual Validation. The scoring, the
feedback and the review findings are added at Phase 6.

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
