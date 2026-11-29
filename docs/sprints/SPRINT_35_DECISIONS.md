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
