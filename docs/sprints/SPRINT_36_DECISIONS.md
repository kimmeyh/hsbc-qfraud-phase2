# Sprint 36 Decisions

Every decision is written here in full before it is asked (CLAUDE.md,
"Things Claude Should NOT Do", first entry).

## D1. Which cards make up Sprint 36?
Asked 2026-11-30 at backlog refinement Pass 2 (Phase 8.4).
**What.** Sprint 36's scope, from the 2026-11-30 slate. Sprint 35's
answers assigned these cards to Sprint 36: F222 (D3 option 1), F223
(D4 option 1, rescoped by D5 option 4 and retrospective i11 option b),
F229 (i7), F233 (i12) and F227 (i3 option c). F218, the Dirac-3S run,
follows F223. The Sprint 35 refinement also named F197 (Experiment 5b)
and F210 for Sprint 36. Together, with the F178 update, they are about
685 minutes (11.4 hours) plus device time: F222 40, F229 30, F233 60,
F223 135, F218 150, F227 90, F197 75, F210 60, F178 45. The sprint
target is 1-2 hours including testing.
**Why it matters.**
- D5 option 4's goal, the best possible Dirac-3S run and the emulator
  on exactly the same problem, is reached only when F218 runs. F222,
  F229 and F223 must come first (F218 depends on them), and F233 tests
  `f25_emulator.run()` before F223 reruns it.
- F227 lets proof runs overlap without touching the working tree. It
  does not block the device chain.
- F197 and F210 were planned for Sprint 36 at the Sprint 35 refinement,
  before Sprint 35's decisions added five cards ahead of them.
- F178's per-sprint update is a Phase 5 checklist step every sprint.
**Kind per option.**
- Option 1: planned work (the device chain) with prevention (F222 stops
  a recall read off a budget ties made it miss; F229 and i11 stop a
  device problem being read without its range and rounding).
- Option 2: the same prevention, no device seconds; F218 waits one
  sprint.
- Option 3: everything assigned, all at once.
**Cost per option.** Estimates per card from the slate, all
`[no-history]` except F178 (Sprint 35 measured 9 minutes against 45).
- Option 1: about 460 minutes (F222 40, F229 30, F233 60, F223 135,
  F218 150, F178 45), about 15 files. Device: the two cost probes (2
  calls, about 195 s, extrapolated from Dirac-3) and the first run (6
  calls, 600 s cap), both approved in advance (Sprint 34 D8); under D5
  option 4 the run's block is still shown to you for approval first.
  About 5.5 hours over the target.
- Option 2: about 400 minutes (option 1 less F218, plus F227), zero
  metered seconds, about 14 files. About 4.5 hours over the target.
- Option 3: about 685 minutes plus option 1's device time, about 25
  files. About 9.5 hours over the target.
**Recommendation: 1.** It reaches what you asked for in D5: the
Dirac-3S run beside the emulator on the same problem. Every card in it
is on F218's path or tests code F218 reruns. It is over the 1-2 hour
target; no smaller set reaches the device run, because F218 needs F222,
F229 and F223 first. Option 2 is the choice if no device seconds should
be spent this sprint. Option 3 is about six times the target.
Then, if option 1: Sprint 37 is F227, F197, F210, F228, F221 (reads
F218's results) and F224; Sprint 38 is F213, F215, F216, F214, F231
and F232, each sized again at its refinement.
**Options.**

1. F222, F229, F233, F223, F218 (the Dirac-3S run, its block shown for
   approval first), and the F178 update.
2. F222, F229, F233, F223, F227, and the F178 update. F218 moves to the
   start of Sprint 37.
3. Every card assigned to Sprint 36: F222, F229, F233, F223, F218,
   F227, F197, F210, and the F178 update.

## D2. Does the 2026-11-16 submission scope still hold cards out of selection?
Asked 2026-11-30 at backlog refinement Pass 2 (Phase 8.4).
**What.** On 2026-11-16 (Sprint 33 refinement) you set the scope:
"Will include prep for submission and only what is directly related to
completing the document(s) to be submitted." Since then every
refinement has ranked only the cards that feed the PoC report and held
the rest out, with their priorities unchanged: F13, F199, F157 and its
parts F204-F208, F150, F161, F143, and F184-F196. On 2026-11-29 you
reported that the project was not accepted into Phase 2 and that the
Phase 1 and 2 rules are now chosen defaults (F220, P2-A10). It is not
recorded whether a PoC report is still to be submitted.
**Why it matters.**
- If the report is no longer to be submitted, the scope holds out
  experiments (for example F186 card-testing sequences, F184, F193)
  that P2-A10 would rank by what they teach.
- If it still is, F199 (the report skeleton) and F13 stay the scope's
  core, and the held cards stay held.
- This does not change Sprint 36: every card in D1's options is already
  in scope by your Sprint 35 answers.
**Kind per option.**
- Option 1: Workaround (keeps the current holding rule).
- Option 2: Prevention (one ranking rule for every card, P2-A10's,
  so no card is held by a reason that has lapsed).
**Cost per option.**
- Option 1: 0 minutes now.
- Option 2: about 30 minutes at the Sprint 37 refinement to rank the
  held cards; 1 file (the master plan).
**Recommendation: 2.** The scope's reason was a submission; after the
Phase 2 decision that reason is uncertain, and P2-A10 already gives a
rule to rank by. Choose option 1 if the PoC report is still to be
submitted.
**Options.**

1. Keep the 2026-11-16 scope. The held cards stay held, priorities
   unchanged.
2. Retire it. At the Sprint 37 refinement every open card is ranked by
   what it can teach against its cost (P2-A10); F199 and F13 are ranked
   with the rest.

**Answer (team lead, 2026-11-30):** "d2. 2"

Option 2: retire the 2026-11-16 scope. At the Sprint 37 refinement
every open card is ranked by what it can teach against its cost
(P2-A10); F199 and F13 are ranked with the rest.
