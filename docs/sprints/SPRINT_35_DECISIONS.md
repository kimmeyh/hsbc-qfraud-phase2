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

**Answer (team lead, 2026-11-28):** "d1. 1"

Option 1: F217, F203, F25 part 1 (amendment P2-A9 and the emulator
arm), the F178 update, and the two minor items.

## D2. Do F25's emulator results get a test score, so they carry the outcome block?
Asked 2026-11-28 with the Sprint 35 plan (Phase 3.2.2.1, plan-to-branch-state
verification).

**What.** F25's card says its emulator results carry the outcome block
at 0.1% and 5% (F217). They cannot as built. Experiment 3's results
(`f176_below_greedy.json`, `f188_release_rule.json`) hold objective
values and selections, not test scores, so
`test_outcome_record_required.py` (`holds_score`) asks them for no
block. The Hamiltonian is built from the learners' predictions on the
IEEE-CIS fold's evaluation month (`f160_room_ieee.py`, `ieee_fold`), so
those rows chose the selection and cannot also test it. A clean test
score needs rows the selection never saw: the next fold's evaluation
month (`ih.folds_for(df)[1]`).

**Why it matters.**
- D9 asks for the 5% block on new scored results "from now on". If
  Experiment 3 stays unscored, F217 reaches Experiment 5b only, and
  the team lead's reason (a wider pool for fraud teams to rank) is not
  tested on Experiment 3's selections.
- A test score says whether a selection that wins on the objective
  also flags more fraud. The filed metric (objective against greedy)
  cannot say that.
- Adding a score is a new measure, so it goes in P2-A9 before any run
  (filed commitment 2). It does not change the filed metric.

**Kind per option.**
- Option 1: Prevention. Every Experiment 3 result from P2-A9 on holds
  a test score, so the guard requires the block and no later result
  can skip it.
- Option 2: Workaround. The card's acceptance line is corrected, and
  Experiment 3 stays outside the outcome rule.

**Cost per option.**
- Option 1: about 25 more minutes in Task C (load the next fold, score
  greedy's, the emulator's and later the device's selections with their
  weights, write the block through `outcome_record.record`); zero
  metered; 2 more files (a test and the module). Whether the next
  fold's learners' predictions can be built in that time is
  unverified; Task C checks it first and, if not, stops and reports.
- Option 2: about 5 minutes (one line in F25's card and in P2-A9);
  zero metered; 1 file.

**Recommendation: 1.** It makes the card's acceptance line true and
answers D9's question on Experiment 3 as well as 5b. Its cost is small
next to the device run it prepares.

**Options.**

1. P2-A9 adds a test score: each selection (greedy, the emulator and
   later Dirac-3S), with its weights, scores the next IEEE-CIS fold's
   evaluation month (`ih.folds_for(df)[1]`), and each result carries
   the outcome block at 0.5%, 0.1% and 5%. The filed metric is
   unchanged.
2. No test score: F25's acceptance line and P2-A9 say Experiment 3's
   results hold no test score, so they carry no outcome block; F217
   applies to Experiment 5b and later scored results.

**Response to D2 (team lead, 2026-11-29), not a digit; D2 stays open
until Q1 is answered.** Verbatim: "D2. I think we need to change the
approach to why or why not run an experiment.  We are experimenting to
help understand what is benefitial and what is not and I would like to
run experiments even if they cannot prove successful (better
predictions) because we can learn something from it. In this case the
emulator - how close is the emulator to actual on the Dirac-3S hardware
and how does it compare to the ? (non-emulator exact match tool) and
what can we learn from it to improve the emulator algorithm(s). per
""" Can you help me update all the rules, If Experiment 3 stays
unscored, F217 reaches only Experiment 5b, and your reason for 5% (a
wider candidate pool for fraud teams to re-rank) is not tested on
Experiment 3's selections.""" This is Q&A so how do you understand what
I asked and can you improve on it before making a plan to implement"

## Q1. Is this the right reading of the D2 response, with these improvements?
Asked 2026-11-29, in reply to the D2 response above.

**What.** The reading, in four parts:

1. **Why an experiment runs.** Today a run needs a chance to show a
   benefit. The filed text says "The device arm (F25) does not run
   until this release rule is met" (submitted preregistration, Experiment
   3), and a design falsifier that fires means "no device quote is
   carried forward". The new rule: an experiment runs when what it can
   teach is worth its cost, whether or not it can show better
   predictions. A null or negative result is a finding.
2. **The emulator question for F25.** Three questions, each a
   measurement: (a) how close is the emulator to Dirac-3S on the same
   instances; (b) how close is each to the exact answer (exact
   enumeration on small cases, the emulator's `exact` mode, and the
   best classical answer, SCIP or greedy, on the six instances); (c)
   what the gaps say about how to change the emulator.
3. **"Update all the rules."** Every rule that blocks a run only
   because it cannot show a benefit is changed: the planning rules
   (`SPRINT_PLANNING.md`, premise falsifiers), the refinement rules
   (`BACKLOG_REFINEMENT.md`), CLAUDE.md, and, by a dated amendment,
   the filed text's release rule and design falsifier. The filed text
   itself is never edited.
4. **D2.** Experiment 3's selections are scored on held-out rows with
   the outcome block (0.5%, 0.1%, 5%), so the 5% question is asked of
   Experiment 3 too. That is D2 option 1, made the general rule: any
   experiment whose output can score rows is scored, and a result that
   cannot says why.

**Proposed improvements.**

- **Keep two labels.** A run that does not meet its filed rule runs as
  **exploratory**, a label the filed text already defines ("Phase 2
  work that ran with no entry ... is exploratory"). Its result is
  reported in full but never claimed as evidence of benefit. This keeps
  the preregistration's credibility while removing the block.
- **Each entry states its learning question first.** Before any run:
  the question, what each outcome (better, same, worse) would teach,
  and which decision it changes. A run with no answer to "what would
  we do differently" is not worth its cost.
- **Device seconds stay gated.** Criterion H, per-block approval, is
  unchanged. A learning run spends the same finite allocation, so each
  block still states its calls and seconds.
- **One device block, two uses.** F218's calls serve Experiment 3
  (against greedy) and the emulator's calibration (against the
  emulator) at once, at no extra device cost.
- **Measure the emulator in fixed terms.** Per instance: objective gap
  to exact, selection overlap (shared learners), and the spread over
  the 8 samples, for exact, greedy, the emulator and Dirac-3S.
- **Hold out instances when improving the emulator.** Changes are
  fitted on some instances and checked on others, so an "improvement"
  is not the emulator memorizing the device's answers.

**Options.**

1. Yes, as written: the reading and all the improvements. I write a
   card for the rules change (the four parts above), place it in Sprint
   35 before Task B so P2-A9 is written under the new rules, re-present
   the changed plan in full, and D2 is recorded as option 1.
2. Yes to the reading, without the exploratory label: a run that does
   not meet its filed rule is reported the same as one that does.
3. Not right: the team lead says what to change.

**Answer to Q1 (team lead, 2026-11-29):** "q1 1". With it, verbatim:
"Also note: we were not accepted into phase 2, so while I would
generally like to keep to what we think the restrictions would be, we
are not absolutely restricted to them and will adjust as needed -
please bring up situations like this for decisions, but understand we
may make decisions that don't agree with phase 1/2 rules..."

**D2 recorded as option 1** (Q1 option 1 says so): Experiment 3's
selections are scored on the next IEEE-CIS fold with the outcome block
at 0.5%, 0.1% and 5%, now as one case of the general rule in F220.

**Changed since asked (2026-11-29, Task A), D1, D2 and Q1.** The
amendment numbers are now in the order of writing, as the amendments
file's form check requires: P2-A9 is the 5% budget (F217), P2-A10 the
run rule (F220), P2-A11 F25's amendment. Where D1, D2 and Q1 say
"P2-A9" they mean F25's amendment, now P2-A11.

## D3. How does the outcome block report a budget that ties make it miss?
Written 2026-11-29 at Task C (F25's emulator result); asked at Manual
Validation.

**What.** `outcome_record` flags every row whose score is at or above
the cut, so tied rows are flagged together (F154). In F25's emulator
result, 93-98% of test rows score exactly 0, so in 10 of 24 selections
the 5% budget flags all 86,524 rows and recall reads 1.0. At 0.1% and
0.5% the flagged counts also differ by method (97-158 against 87;
433-647 against 433). A reader who sees "recall 1.0 at 5%" without
`n_flagged` is misled. Whether rows tie can turn on rounding noise
(5.55e-17 against 0.0).

**Why it matters.** The 5% figure exists so a fraud team can see how
much fraud the candidate pool holds (D9). A pool of every row holds all
the fraud and means nothing. Each budget figure is only comparable
across methods when each flags about its budget.

**Kind per option.**
- Option 1: Prevention. Each budget entry records whether the budget
  was met (`budget_met`: `n_flagged` at most 1.1 times `n_budget`) and
  its precision; the guard fails a new block without them; write-ups
  read `budget_met` first.
- Option 2: Prevention, a different rule. Ties at the cut are broken by
  a fixed random order (seeded), so exactly `n_budget` rows are flagged.
  This changes F154's rule for new results; old blocks are not
  recomputed.
- Option 3: Workaround. No code change; every write-up states
  `n_flagged` beside each recall.

**Cost per option.**
- Option 1: about 40 minutes, a new card F222 at priority 19 (before
  F218 and 5b); 2 files and their tests; zero metered; suite about +1 s
  (best guess).
- Option 2: about 40 minutes, card F222 at priority 19; 2 files; zero
  metered; suite about +1 s (best guess).
- Option 3: about 0 minutes now, about 5 per write-up.

**Recommendation: 1.** It keeps F154's rule (no row is placed above an
identical row by chance) and makes the miss visible in the block and
to the guard. Option 2 hides the tie by choosing rows at random, which
is a different flag list on another seed.

**Options.**

1. Card F222, priority 19, Sprint 36: each budget entry records
   `budget_met` (n_flagged at most 1.1 x n_budget) and precision; the
   guard requires them on new blocks; existing blocks not recomputed.
2. Card F222, priority 19, Sprint 36: ties at the cut broken by a
   seeded random order so exactly n_budget rows are flagged; existing
   blocks not recomputed.
3. No change; each write-up states n_flagged beside every recall.

## D4. What does F218 send to Dirac-3S, given the emulator result?
Written 2026-11-29 at Task C; asked at Manual Validation.

**What.** P2-A11 set F218's block: six instances, the integer problem
with `T = 8m`, at a level count the device accepts. The emulator result
(P2-A12) found: at 6 levels (the only `mid` count that fits 949), 25
learners cannot reach `T = 200`, so the energy's minimum is never a
25-learner point; at 16 levels, `mid` does not fit 949 at all and its
readings held fewer than 25 learners; and on every instance the
emulator's selections are worse than greedy's, with no way yet to tell
the formulation's cost from the search's (greedy was not scored on the
same grid). F218's calls are approved in advance (D8) within P2-A11's
600 s cap.

**Why it matters.** Sent as written, the `mid` half of F218 spends
device seconds on a problem whose answer the cut decides, so it teaches
little about the device (P2-A10: a run is worth what it can teach).
The `free` instances at 15 levels are well formed.

**Kind per option.**
- Option 1: Prevention. Fix the formulation first and check it on the
  emulator, then send: `T` set so m learners can reach it (`T = m U /
  2`, half the top level each), greedy's selection scored on the same
  grid, and the emulator rerun; amendment P2-A13 before F218.
- Option 2: Workaround. Send only the three `free` instances at U = 14
  (900 levels) as P2-A11 states; `mid` waits for a fix.
- Option 3: Send as P2-A11 states, all six, U = 14 and U = 5.

**Cost per option.**
- Option 1: about 45 minutes (P2-A13, the change, an emulator rerun of
  about 11 minutes), card F223, priority 19, Sprint 36, before F218;
  zero metered. F218 then sends 6 calls within 600 s as approved.
- Option 2: 0 minutes now; F218 sends 3 calls (about 85 s at Dirac-3
  rates, inferred) after the 2 probes.
- Option 3: 0 minutes now; F218 sends 6 calls, about 500 s at Dirac-3
  rates (inferred), within the 600 s cap.

**Recommendation: 1.** Every device second then tests a well-formed
problem, and greedy on the same grid tells the formulation from the
search on the emulator first, at no device cost. Option 2 is the choice
if the device run cannot wait for the fix.

**Options.**

1. Card F223, priority 19, Sprint 36, before F218: P2-A13 sets `T = m U
   / 2`, scores greedy's selection on the same grid, reruns the emulator
   at U = 14 (`free`) and U = 5 (`mid`); F218 then sends those settings
   (6 calls, 600 s cap, approved in D8).
2. F218 sends only the three `free` instances at U = 14 as P2-A11
   states (3 calls after the 2 probes); `mid` waits for card F223 at
   priority 19.
3. F218 sends all six as P2-A11 states (U = 14 `free`, U = 5 `mid`, 6
   calls, 600 s cap).

**Answers (team lead, 2026-11-29, "d3. 1 d4. 1")**, given after both
entries were shown in full:

- **D3: option 1.** Card F222, priority 19, Sprint 36: each budget
  entry records `budget_met` and precision; the guard requires them on
  new blocks; existing blocks not recomputed.
- **D4: option 1.** Card F223, priority 19, Sprint 36, before F218:
  P2-A13 sets `T = m U / 2`, scores greedy's selection on the same
  grid and reruns the emulator; F218 then sends those settings.

## D5. What do F223 and F218 do, now that the 200:1 rounding erased F25's data?
Written 2026-11-30 at the Phase 6 review of PR #145 (silent-failure
review, confirmed on the six instances).

**What.** In P2-A11's integer problem the penalty's linear term
(`-2P/T`, with `P = 10`) is the largest coefficient, so it sets the
emulator's 200:1 rounding step (F188's rule, the device resolution we
assume). The data part of each coefficient spans less than one step.
Measured on F176's six instances
(`experiments/phase2/results/f25_rounding.json`): the off-diagonal
coefficients of J span well under one step and round to 1 value on
the three `free` instances and 2 on the three `mid`; C keeps 1 or 2
values. So the emulator searched an almost data-free problem: little
more than the penalty. P2-A12's "worse than greedy on all six" is
explained by this, not by the search or the level count. F223's `T =
m U / 2` changes T only slightly, so it does not fix this: the data
part of J sits about a factor T below C, and both sit far below the
penalty. A device run at the same resolution would receive the same
problem. D4 was answered before this was known.

**Why it matters.** F218 spends device seconds (6 calls, up to 600 s,
approved in D8). Sent on this formulation, it measures how Dirac-3S
solves a penalty, not learner selection, so it teaches almost nothing
(P2-A10). Choosing a formulation that keeps the data costs no device
time.

**Kind per option.**
- Option 1: Prevention. F223 measures what rounding keeps for each
  candidate formulation before any rerun or device call, and a refusal
  stops a run on a formulation that does not keep the data.
- Option 2: Workaround. F223 as D4 decided; each emulator and device
  result records what rounding kept, with no refusal.
- Option 3: Workaround. F218 is held; F223 is done as decided; the
  formulation question waits for a later card.

**Cost per option.**
- Option 1: F223 grows from about 45 to about 105 minutes, zero
  metered: `rounding_kept` (already in `f25_emulator.py`) is run on the
  six instances for three formulations: P2-A11's, `T = m U / 2`, and
  the continuous form with the device's sum constraint and no penalty
  (Dirac-3S). The kept floor is J's off-diagonal and C's correlation
  with their unrounded values of at least 0.99. P2-A13 records the
  choice. F218 is sent only on a formulation at or above the floor; if
  none is, F218 is not sent and the result is a P2-A13 note.
- Option 2: about 10 minutes in F223; F218's 6 calls go as approved,
  each result labeled with what rounding kept.
- Option 3: 0 minutes now; F218 is removed from Sprint 36; a new card
  at priority 30.

**Recommendation: 1.** It spends device seconds only on a problem
that holds the data, and it uses no device time to find out. The
continuous form is the one the Motzkin-Straus paper uses (sum
constraint native to Dirac-3S, no penalty), so it is a good candidate.
Whether Dirac-3S takes that form for this problem is **unverified**;
F223 reads QCi's documentation first. Option 2 is the choice if the
device run is wanted as soon as possible, whatever it teaches.

**Options.**

1. F223 grows to about 105 minutes (priority 19, Sprint 36, before
   F218): P2-A13 measures `rounding_kept` on the six instances for
   P2-A11's form, `T = m U / 2`, and the continuous form with the
   device's sum constraint and no penalty; a refusal stops any run
   below a correlation of 0.99 for J's off-diagonal and C; F218 sends
   only a formulation at or above it (6 calls, 600 s cap, D8), or is
   not sent and P2-A13 says why.
2. F223 as D4 decided (about 55 minutes with the record); F218 sends
   its 6 calls as approved; every emulator and device result records
   `rounding_kept`, with no refusal.
3. F218 is removed from Sprint 36; F223 runs as D4 decided; a new card,
   priority 30, takes the formulation question.

**Changed since asked (2026-11-30).** The team lead answered: "It does
not matter if running on Dirac-3S can prove better, it only matters
that we run the best possible run on Dirac-3S and as exact as possible
on the emulator so we can see how they are the same or different. I am
not sure which option does this as I did not see one that matched." No
option matched: options 1 and 3 can stop the device run, and option 2
sends a formulation known to have lost its data. Option 4 is added; the
options above are unchanged.

- **Kind, option 4:** Prevention. The device always runs, on the best
  formulation it accepts, and the emulator mirrors it exactly, so a
  difference between them is the device's, not the setup's.
- **Cost, option 4:** F223 grows from about 45 to about 120 minutes,
  zero metered. F218 keeps its 6 calls and 600 s cap (D8); its block
  is still shown for approval before it is sent (Criterion H), naming
  the chosen formulation.
- **Recommendation: 4.** It is the only option that runs the device
  whatever the outcome and makes the emulator a like-for-like twin.

4. F223 grows to about 120 minutes (priority 19, Sprint 36, before
   F218). (a) Read QCi's documentation for the forms Dirac-3S accepts
   (unverified today: the continuous form with its native sum
   constraint and no penalty, and the integer form). (b) Measure
   `rounding_kept` on the six instances for each accepted form
   (P2-A11's integer form, `T = m U / 2`, and the continuous form) and
   choose the one that keeps the most data; no floor blocks the run.
   (c) Run the emulator on exactly what F218 sends: the same form, the
   same rounding at the device's resolution, 8 samples, the same
   relaxation schedule and sum constraint (the emulator's existing
   continuous mode, or its integer mode); beside it, the exact optimum
   of the same rounded problem where enumeration fits, else F176's best
   classical answer, labeled a bound. (d) P2-A13 records the choice and
   the comparison: per instance, the device's and the emulator's
   objective, learners shared, sample spread and sample energies side by
   side. F218 then sends that form (6 calls, 600 s cap, D8).

**Answer (team lead, 2026-11-30, "d5. 4")**, given after the entry and
its note were shown in full: **option 4.** Card F223 grows to about
120 minutes (priority 19, Sprint 36, before F218), with steps (a) to
(d) above.
