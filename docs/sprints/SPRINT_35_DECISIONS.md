# Sprint 35 Decisions

Every decision is written here in full before it is asked (CLAUDE.md,
"Things Claude Should NOT Do", first entry).

## D1. Which cards make up Sprint 35?

Asked 2026-11-25 at backlog refinement Pass 2 (Phase 8.4).

**What.** Sprint 35's scope, from the 2026-11-25 slate in
`docs/ALL_SPRINTS_MASTER_PLAN.md`. The team lead's Sprint 34 answers
assigned these to Sprint 35: F217 first (D9), F25 with its emulator arm
(D8, D10), Experiment 5b (F197, D6), F203 ("Add to backlog for next
sprint", 2026-11-22), and F210 and F213 (retrospective i1 and i4).
Together, with the F178 update and the two minor items, they are about
570 minutes (9.5 hours): F217 45, F203 45, F25 part 1 105, F218 150
plus device time, F197 75, F210 60, F213 30, F178 45, minor items 15.
The sprint target is 1-2 hours including testing.

**Why it matters.**
- F217 must ship before any new scored result, or F25's and 5b's
  results lack the 5% block (D9).
- F25 part 1 is zero-metered and ends with amendment P2-A9 for the team
  lead's review; F218's device calls cannot start before that review.
  So part 1 in Sprint 35 lets the device run start at the beginning of
  Sprint 36.
- F203 was asked for "next sprint" by the team lead; leaving it out is
  a deferral of requested work, so it is an option, not a default.
- F178's per-sprint update is a Phase 5 checklist step every sprint.
- The minor items (regenerate `docs/testing/F180_TEST_INVENTORY.md`,
  about 10 minutes; re-read the allocation balance, about 5) are from
  the Sprint 34 retrospective, category 13.

**Kind per option.**
- Option 1: Prevention (F217 stops results without the 5% block; F203
  stops decisions being lost or shortened) and planned work (F25 part
  1, F178).
- Option 2: Prevention (F217) and planned work; F203's gap stays open
  one more sprint.
- Option 3: Prevention and planned work, all at once.

**Cost per option.** Estimates per card from the slate; basis: F201
(measured 48 minutes) for F217, P2-A3 for the amendment, the rest
`[no-history]`.
- Option 1: about 255 minutes (F217 45, F203 45, F25 part 1 105, F178
  45, minor 15); zero metered seconds; about 10 files. About 2 hours
  over the target.
- Option 2: about 210 minutes (option 1 less F203); zero metered; about
  8 files. About 1.5 hours over the target.
- Option 3: about 570 minutes plus device time; the two probes (2
  calls, about 195 s, extrapolated from Dirac-3) and the first run
  (seconds stated after the probes, within P2-A9's cap), both approved
  in advance (D8); about 20 files. About 7.5 hours over the target.

**Recommendation: 1.** It does what each of your Sprint 34 answers
needs first: F217 before any new score, P2-A9 ready for your review so
the device run can start in Sprint 36, and F203 as you asked. It is over
the 1-2 hour target by about 2 hours. No smaller set does both F217 and
F25's first part with F178. Option 2 is the choice if the target
matters more than F203 this sprint. Option 3 puts a metered device run
and three more cards into one sprint about five times the target.

Then, if option 1: Sprint 36 is F218 (the device run), F197 (5b) and
F210; Sprint 37 is F213, F215, F216 and F214, each sized again at its
refinement.

**Options.**

1. F217, F203, F25 part 1 (amendment P2-A9 and the emulator arm), the
   F178 update, and the two minor items.
2. F217, F25 part 1, the F178 update, and the two minor items. F203
   moves to Sprint 36 at priority 20 (beside F218).
3. Every card assigned to Sprint 35: F217, F203, F25 part 1, F218, F197,
   F210, F213, the F178 update, and the two minor items.
