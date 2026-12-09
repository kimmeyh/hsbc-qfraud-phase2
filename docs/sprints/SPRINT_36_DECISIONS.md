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

**Answer (team lead, 2026-11-30), none of the three options; the scope
as written, verbatim:** "Sprint 36 Scope should include the below
items. Please complete sprint planning (/docs/sprint_planning.md) for
the below items and present for approval." F222, F229, F218, F233,
F223, F227, F197, F210 and F236. "This (F178) should now be part of
every sprint while tests on improvements line changes are in process.
then then F178 can be closed with appropriate closing comment". "Close
as complete - F13. Phase 2 PoC sprint planning".

That is option 3 plus F236, with F178 handled as Q1 below and F13
closed as complete.

## Q1. How is F178 handled from now on?
Asked 2026-11-30 at Sprint 36 planning (Phase 3).
**What.** The team lead wrote: "This (F178) should now be part of every
sprint while tests on improvements line changes are in process. then
then F178 can be closed with appropriate closing comment". Read as: the
learning documents' update becomes a standing step of every sprint, in
the sprint process documents, beside the tests and the improvements;
the F178 backlog card is then closed with a comment saying where the
step now lives. `SPRINT_CHECKLIST.md` Phase 5 already has a line for
the update; nothing else names it as a standing step.
**Options.**

1. As read: the step is written into `SPRINT_CHECKLIST.md` Phase 5 and
   `SPRINT_EXECUTION_WORKFLOW.md` as a standing task of every sprint,
   timed as its own task (Sprint 36 Task J, 45 minutes); the F178 card
   is removed from the master plan with a closing note naming those
   lines. **(Recommendation)**
2. Another reading: the team lead states it, and Task J's scope is set
   from that answer before Task J starts.

**Changed since written (2026-12-01).** The plan estimates Task J at 30
minutes, not 45: Sprint 35 measured 9 minutes for the same update
against 45 planned. Option 1 is otherwise unchanged.

**Answer (team lead, 2026-12-01):** "q1.1". Option 1: the step is
written into `SPRINT_CHECKLIST.md` Phase 5 and
`SPRINT_EXECUTION_WORKFLOW.md` as a standing task of every sprint; the
F178 card is removed from the master plan with a closing note naming
those lines.

## i1. A hook refuses recursive grep before it runs
Raised 2026-11-30 at Sprint 36 planning, at the team lead's request;
carried into the Sprint 36 retrospective.
- **What it is:** a PreToolUse hook on the Bash and PowerShell tools,
  `.claude/hooks/block_recursive_grep.py`, that refuses a command which
  searches the working tree recursively with grep, and names the
  allowed forms in its message: `git grep` (skips gitignored folders)
  or the Grep tool on a narrow path. Forms refused: `grep -r`, `-R`,
  `--recursive`, grouped flags (`-rn`, `-Rl`, `-irn`), the flag after
  other options (`grep -E -r`), `egrep`/`fgrep -r`, `find ... -exec
  grep` and `find ... | xargs grep`, and PowerShell's
  `Get-ChildItem -Recurse ... | Select-String`. Allowed look-alikes:
  `git grep`, grep on named files, and the text "grep -r" inside a
  quoted commit message or heredoc body.
- **Source:** the team lead, 2026-11-30: "this has not worked 100+
  times, why is it still being tried. Suggest somthing [sic] in
  retrospective to prevennt [sic] it from trying to use it in the
  future."
- **What it prevents:** a recursive search reading the gitignored
  private folders (`docs/qci_package/`) or stalling on the data
  folders, at the moment the command is written, before it runs.
- **Prevention or control:** prevention.
- **Extends:** the CLAUDE.md rule (Sprint 33 i2), which stays; the
  existing PreToolUse hooks (`block_heredoc_escape_loss.py`,
  `block_shell_metachar_expansion.py`), whose pattern it follows;
  `.claude/settings.json`.
- **Long-term value:** the rule stops depending on recall. The prose
  rule has not held; the hook-enforced rules in this repository have.
- **Evidence:** 2026-11-30, a `grep -rln` during Sprint 36 planning
  verification (stopped, no output used); Sprint 33 i2 (a match in
  `docs/qci_package/`). The team lead reports it has happened 100+
  times; that count is not recorded in the repository.
- **Pros and cons:** pro: mechanical, cannot be forgotten; con: a
  command-text parser can miss a new form, so each form gets its own
  test, and a false refusal costs one retry with `git grep`.
- **Effort:** a: about 40 minutes, 3 files (the hook, its test with
  one case per form and per allowed look-alike, each refusal proven
  red; the settings entry); test impact about +2 s per suite (best
  guess). b: the same in Sprint 37. e: 0.
  - a. Now, in Sprint 36, as Task K, first (before any other task's
    searches). **(Recommendation)**
  - b. Backlog F237, priority 10, Sprint 37.
  - e. Skip, track.

**Answer (team lead, 2026-12-01):** "i1 b". Backlog card F237, priority
10, Sprint 37. Task K is out of Sprint 36.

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

## D3. Is F218's device block approved (Criterion H)?
Asked 2026-12-01 in Sprint 36 Task E, after the runner, its tests and its zero-metered dry run.
**What.** F223 chose the continuous form with the native sum constraint
(`experiments/phase2/results/f223_forms.json`: its worst instance keeps
correlation 0.880 after the 200:1 rounding; both integer forms keep 0).
F218 sends exactly that problem to Dirac-3S through the send path already
proven there (F142, F95, F155): `sum_constraint` 1,
`relaxation_schedule` 2, `num_samples` 8. P2-A11's integer cost probes
no longer apply (P2-A13). The block:
- Calls: 6, one per instance, in this order: 42/mid (P2-A11's
  confirmatory instance), 42/free, 43/free, 43/mid, 44/free, 44/mid. One
  attempt each; a failed call stops the block and is not retried.
- Sizes: `free` 60 variables (3 calls), `mid` 136 variables (3 calls).
  The dry run matched all six to F223's record, and F104's resolution
  gate passes on all six.
- Expected seconds: 40.8 in total; 6.0 s per `free` call (the floor
  F142 measured) and 7.6 s per `mid` call (the line through F142's
  measured Dirac-3S fits: 91 variables 6 s, 560 variables 21-22 s, 833
  variables 31 s, 8 samples, schedule 2). High estimate (expected plus
  50%): 60.9 s. Inferred, not measured at these sizes.
- Cap: 120 s over the block, checked before each call against that
  call's high estimate; P2-A11's 600 s cap is the outer limit. The
  runner refuses when the balance cannot be read or is below 120 s.
- Queue time: unknown; unverified for today.
- Evidence kept: every response through `device_store`; the result
  `experiments/phase2/results/f218_device.json` with provenance, the
  readings beside F223's per instance, the outcome blocks, and P2-A11's
  confirmatory test (the device's reading beats greedy's by more than
  1e-6 on 42/mid). The verdict goes in a dated amendment entry.
**Why it matters.** This is the measurement F25 and F218 exist for:
Dirac-3S and the emulator on the same problem, so their sameness or
difference is seen (D5, 2026-11-30). On this form F223's emulator
reached the rounded problem's exact optimum on all six instances, so the
device run measures the device against the rounding, not against a weak
search. Not running it leaves the device half of Experiment 3
unmeasured.
**Kind per option.**
- Option 1: Prevention (the cap and the tested refusals bound the spend
  before each call).
- Option 2: Workaround (holds the measurement to a later sprint).
**Cost per option.**
- Option 1: about 41 metered seconds expected, at most 120; about 20
  minutes of wall time with queue (unverified) and 15 minutes of
  reading; 2 files written (the result, the amendment entry).
- Option 2: 0 metered seconds; Task E ends at its runner and dry run.
**Recommendation: 1.** The sizes and settings are ones Dirac-3S has
already run, the spend is small against the cap, and every refusal is
tested and proven red.
**Options.**

1. Approve the block: 6 calls, about 41 s expected, cap 120 s over the
   block; run as soon as the answer arrives.
2. Do not run it in Sprint 36; Task E ends at its runner and dry run,
   and the block is asked again in Sprint 37 with the same figures.

**Answer (team lead, 2026-12-01):** "d3. 1". Option 1: the block is
approved: 6 calls, about 41 s expected, cap 120 s over the block; run
as soon as the answer arrives.

## D4. How is F236 part 2 sized, after the 20-qubit timing?
Asked 2026-12-01 in Sprint 36 Task I, after part 1's module and the timing the plan requires.
**What.** The plan sized part 2 (F187's circuit, 8 to 20 qubits, exact
and with 1,024 and 8,192 shots) only after one 20-qubit fit was timed.
Measured 2026-12-01 on this laptop's CPU, one row of F106's 3-layer
architecture (scratch script
`C:\Users\kimme\AppData\Local\Temp\claude\2fcd2cbd0553c57a\633d17a9-e662-4d77-b4f8-e75410d90041\scratchpad\time20.py`):
at 20 qubits Qiskit Aer 0.17 s, `lightning.qubit` 0.45 s,
`default.qubit` 3.2 s; at 12 qubits 0.074 s, 0.0074 s and 0.021 s. All
three agree at every width (fidelity 1.0). One F106-style fit (750
steps of 512 rows) at 20 qubits is therefore about 17.7 hours of forward
passes on the fastest simulator, before any gradient; part 2's cap is 60
minutes. F187's circuit (many non-Clifford gates) is also not designed
yet.
**Why it matters.** Part 2 as planned cannot run in this sprint. What
can run cheaply is the shot-noise half of the learning question (how
shot noise changes F106's ranking against its twins), on F106's stored
8-qubit circuits, with no training.
**Kind per option.**
- Option 1: Prevention (F187 is sized from a measurement before it is
  built, so an unaffordable run is never started).
- Option 2: Prevention, as option 1, plus the shot-noise measurement now.
- Option 3: Workaround (ends the card without the noise question).
**Cost per option.**
- Option 1: about 10 minutes (F236 closed at part 1; F187 re-estimated
  with the timing in the master plan); 1 file.
- Option 2: about 70 minutes: a dated entry P2-A15 first; F106's stored
  circuits on all 8 seeds, every test row's exact Z-probabilities sampled
  with 1,024 and 8,192 shots (multinomial, `default_rng(seed)`), scored
  with the outcome block against the exact scores; Qiskit Aer's own shot
  sampler checked on 32 rows per seed against the same distribution;
  cap 60 minutes of runs; plus option 1's re-estimate. 4 files.
- Option 3: 5 minutes; F236 closed at part 1 with no re-estimate.
**Recommendation: 2.** It answers the part of the learning question
that fits the sprint (does shot noise change who wins), and it sizes
F187 from the measurement instead of a guess.
**Options.**

1. Close F236 at part 1; F187 is re-estimated with the timing and ranked
   at the Sprint 37 refinement.
2. Run the shot-noise measurement on F106's stored circuits now (entry
   P2-A15 first, cap 60 minutes), then option 1's re-estimate of F187.
3. Close F236 at part 1 with no further work.

**Answer (team lead, 2026-12-01):** "d4. 2". Option 2: the shot-noise
measurement on F106's stored circuits now (entry P2-A15 first, cap 60
minutes), then F187 re-estimated with the timing.

## D5. Is Experiment 5b's result labeled exploratory or confirmatory?
Asked 2026-12-01 in Sprint 36 Task G, after the result and an independent review of it.
**What.** Experiment 5b (F197, entry P2-A3, zero metered) accepted the
proxy on segment S: mean in-segment AUPRC edge +0.183 over LightGBM,
99% interval of edge minus control [0.248, 0.341]; no other segment;
HGB nowhere; W not scored. P2-A3 predicted no accepted segment, so its
falsifier fired. The module labels the run "confirmatory". CLAUDE.md
says "an unmet release rule or a fired falsifier labels a run
exploratory"; P2-A10's text ties the label to rules that gate a run.
The independent review (2026-12-01) recomputed every figure with zero
difference and found no defect that changes a verdict, and found three
facts that make "S accepted" misleading if reported alone:
- The control half of the rule does not discriminate: HGB's edge minus
  control interval is wholly above 0 on C, R and H, and HGB failed there
  only on the mean-edge half. S's acceptance rests on the mean edge.
- The 10 seeds score the same test rows, so the interval covers model
  variance only. S has 86 frauds in 26 card and address clusters; the
  reviewer's cluster bootstrap (outside P2-A3, an inference) gives a 99%
  interval of [-0.0013, 0.39].
- The gain is below the operating budget's top ranks: in S's top 10 both
  lanes are all frauds; at the top 43 the proxy's precision is 0.96
  against 0.65.
**Why it matters.** The label decides whether this result may be cited
as evidence that routing S to the proxy helps. The caveats are reported
under either label.
**Kind per option.**
- Option 1: Prevention (no claim of benefit rests on a fired falsifier
  until a held-out check confirms it).
- Option 2: Workaround (reports the preregistered verdict as it stands).
**Cost per option.**
- Option 1: about 15 minutes: the module's label rule changed (a fired
  falsifier labels the run exploratory), the result regenerated with
  its reason stated, the write-up `docs/phase2/EXP5B_ROUTER.md` and the
  verdict entry, and a backlog card F238 (S on a later month with a
  cluster bootstrap) at the Sprint 37 refinement. 5 files.
- Option 2: about 10 minutes: the write-up and verdict entry, with the
  three caveats. 2 files.
**Recommendation: 1.** CLAUDE.md's rule reads literally on this case,
and the review shows the acceptance rests on one half of the rule and
on shared test rows.
**Options.**

1. Exploratory: the label rule and result changed as above, the
   write-up with the caveats, and card F238 for a held-out check.
2. Confirmatory: the result stands as written; the write-up reports S
   accepted under P2-A3 with the three caveats.

**Answer (team lead, 2026-12-01):** "d5. 1". Option 1: exploratory. The
label rule and result are changed (a fired falsifier labels the run
exploratory), the write-up carries the three caveats, and card F238 is
added for a held-out check.

## D6. Is F218's result published with the absolute local paths it was written with?
Asked 2026-12-02 in Sprint 36 Phase 5, after the F218 fresh-eyes review (O9).
**What.** The runner wrote each of F218's six rows with a `stored` field
holding an absolute local Windows path to the saved response
(`D:\Data\Harold\github\hsbc-qfraud-phase2\experiments\phase2\results\device_samples\...`).
No other committed result holds an absolute path. The runner now
records a path relative to the results folder (b2968b7), but the
recorded file (29967ee) keeps the absolute paths. 29967ee and the six
commits after it are not pushed yet; the repository is public, so a
push publishes the paths in history for good. The paths name only the
local folder layout and the team lead's first name, which the public
commit author line already shows.
**Why it matters.**
- Publishing as written keeps the metered result's bytes exactly as the
  runner wrote them, and leaks only a folder layout.
- Rewriting the unpushed commit keeps the path out of the public
  history, but changes six fields of a metered result after the fact,
  and rewrites seven local commits.
- Either way, nothing stops the next runner from doing the same.
**Kind per option.**
- Option 1: Prevention (a guard fails any result holding an absolute
  local path, so this does not recur); the result is kept as written.
- Option 2: Prevention (the same guard), plus the path removed from the
  public history by rewriting local commits.
- Option 3: Workaround (publish as written, no guard).
**Cost per option.**
- Option 1: about 20 minutes: a guard test over every tracked result
  file in `experiments/phase2/results/` with an allowance naming
  f218_device.json's six fields, its red proof, and a dated note in
  F218's write-up; 2 files.
- Option 2: about 35 minutes: option 1's guard with no allowance, plus
  29967ee rebuilt by cherry-picking with the six fields made relative
  and a dated `corrected` note in the result; seven commits rewritten
  before the first push; 3 files.
- Option 3: 0 minutes.
**Recommendation: 1.** The evidence stays byte for byte as the device
run wrote it, the disclosure is a folder layout and a first name that is
already public, and the guard prevents the next case.
**Options.**

1. Publish as written, and add a guard that fails any result with an
   absolute local path, allowing only f218_device.json's six fields.
2. Rewrite 29967ee before the first push so the six fields hold relative
   paths, with a dated note in the result, and add the guard with no
   allowance.
3. Publish as written, with no guard.

**Changed since asked (2026-12-02, before it was shown).** The entry
says 29967ee has six commits after it and option 2 rewrites seven. Phase
5 added more: 29967ee now has 12 commits after it, so option 2 rewrites
13 local commits. None is pushed; the remote branch stops at b386c95.
Option 2's cost rises by a few minutes; no option's content changes.

**Answer (team lead, 2026-12-02): option 2** ("d6. 2"). 29967ee is
rebuilt before the first push with the six `stored` fields relative and
a dated note in the result; the guard has no allowance.

## D7. Is a non-convex follow-up to F218 carded now?
Asked 2026-12-04 in Sprint 36 Manual Validation, from the team lead's
A1 question: should we find non-convex problems to learn whether
Dirac-3S is better, equal or worse on them?
**What.** F218 sent a strictly convex problem (smallest eigenvalue of J
about 2.0 on all six instances), so it had one optimum that a classical
convex solver also finds. The device returned it closely, then lost to
greedy once its weights were cut to the top m learners. The selection
the reading scores (exactly m learners) is a cardinality-constrained,
non-convex problem. F25 was meant to test that form; P2-A13 chose the
continuous form instead because F223 assumed the device rounds to 200:1,
under which both integer forms kept 0 correlation. F218's output shows
no sign of that rounding, but why is Unverified (F218 learning
question 3). No card now designs a non-convex device test.
**Why it matters.**
- Without a card, the next device run can repeat F218: a problem whose
  answer is fixed in advance, so it cannot show the device doing better.
- A card now lets the Sprint 37 refinement rank it beside F205 and F221.
- A non-convex test only teaches something if a strong classical solver
  is the comparison (not greedy alone), and fraud caught may still not
  follow the objective (F218 learning question 4).
**Kind per option.**
- Option 1: Prevention (every later device design gets a zero-metered
  convexity and classical-gap check first, and the non-convex question
  has a card).
- Option 2: Workaround (the question waits for the Sprint 36
  retrospective, where the convexity item is already a V3 note).
**Cost per option.**
- Option 1: about 15 minutes now (one card, F240, in
  `docs/ALL_SPRINTS_MASTER_PLAN.md`, and a CHANGELOG line); the card's
  own work about 120 minutes, zero metered seconds. A device run, if the
  design shows a gap, is a separate card under Criterion H.
- Option 2: 0 minutes now.
**Recommendation: 1.** It is the direct answer to A1's question, it
costs no metered seconds, and it stops the next device block from being
designed without the check F218 lacked.
**Options.**

1. Card F240, priority 14, ranked at the Sprint 37 refinement, zero
   metered: (a) settle the device's output resolution from QCi's
   documentation, or design a probe for it (any metered probe goes to
   its own Criterion H block); (b) build the cardinality-constrained
   integer form (exactly m learners) on F218's six instances; (c) check
   before any device time that it is non-convex and that the best
   classical solvers (exact solve where small enough, simulated
   annealing, greedy) leave a gap a device could close; (d) report
   whether a device run is worth proposing, with its learning question
   first.
2. No card now; raise the question as an improvement item in the Sprint
   36 retrospective.

**Answer (team lead, 2026-12-04): option 1** ("d7. 1"). F240 carded in
`docs/ALL_SPRINTS_MASTER_PLAN.md`, priority 14, ranked at the Sprint 37
refinement.

## D8. Which red proofs does CI's full job run?
Asked 2026-12-08 at the Sprint 36 close-out (Phase 7), after CI's full
job was canceled twice by its 20-minute limit, and the team lead asked
why CI runs red proofs at all: "We only run red-proofs on new tests and
only once on new tests."
**What.** `select_proofs.py --sample --run` (CI's full job, F177, Sprint
31 D17) runs the proofs of each test file the branch changed, AND of
each test file whose source names any changed file, plus a 1-in-20
rotating sample. Many guards name the sprint documents (`CHANGELOG.md`,
`SPRINT_CHECKLIST.md`, `TROUBLESHOOTING.md`, the agent prompts), so this
sprint selects 101 proof files, though only 13 test files changed (8
new). On 95d1aa8 the non-proof tests passed and the proof step was cut
at the job's 20-minute limit (run 48193406152); the run on ac65c18 was
cut the same way. `gh pr ready` waits for a green full job.
**Why it matters.**
- With the rule unchanged, every sprint that edits common documents
  reruns most proofs, and the full job can outgrow any fixed limit.
- A proof shows that its guard can fail. A change to a file the guard
  reads can, rarely, stop the guard from failing; the non-proof test
  still runs on every push, but its proof would then run only in the
  1-in-20 sample.
**Kind per option.**
- Option 1: Prevention (the selection matches the stated rule, so the
  proof step's size follows the tests changed, not the documents).
- Option 2: Workaround (this run passes; the next document-heavy sprint
  can hit the new limit).
- Option 3: Workaround now, Prevention carded.
**Cost per option.**
- Option 1: about 45 minutes, 4 files (`scripts/select_proofs.py`: the
  proof selection takes only the test files the branch adds or changes,
  plus the sample; `--tests` is unchanged; `test_select_proofs.py` with
  a red proof; `SPRINT_CHECKLIST.md` Phase 5; `CHANGELOG.md`), then a
  gate and a full job. This sprint's proof step would run 13 files plus
  the sample (best guess about 3-6 minutes, from 101 files exceeding 14
  minutes).
- Option 2: about 5 minutes, 1 file (`.github/workflows/ci.yml`, the
  full job's `timeout-minutes` from 20 to 45). The full job runs about
  25-35 minutes (best guess: the proof step had not finished after 14).
- Option 3: option 2 now, plus card F241, priority 15, Sprint 37, with
  option 1's change (about 45 minutes then).
**Recommendation: 1.** It is the rule as the team lead states it, it is
a small change in one function, and it fixes the cause rather than the
limit. Option 2 is a Workaround and would return on the next sprint
that edits the common documents.
**Options.**

1. Now: CI's full job proves only the test files the branch adds or
   changes, plus the 1-in-20 sample; the 20-minute limit is kept.
2. Now: raise the full job's limit to 45 minutes; the selection is
   unchanged.
3. Now: raise the limit to 45 minutes; card F241, priority 15, Sprint
   37, for option 1's selection change.

**Changed since asked (2026-12-08, before any answer).** The team lead
set three rules: (1) a red proof has one-time value: it runs once, when
its test is written or changed, and never in CI; (2) "we can remove the
limit on CI - we need to prevent a 20 minute CI, not stop it. If it
happens we need to analyze and update what the CI does so that next
time it does not take 20 minutes"; (3) document tests and regular-test
sampling are D9. Facts found since:
- The analysis was done in Sprint 31 (F180,
  `docs/testing/F180_PROOFS_AND_RISK_BASED_TESTING.md`; D17 option 1).
  It found a proof shows nothing new unless its test or the file it
  breaks changes, and chose: proofs on CI once per sprint, selected by
  those two triggers, plus a 1-in-20 sample.
- The build drifted from D17: `select()` selects a proof when its test
  names ANY changed file, not only the file it breaks. That is why 101
  files were selected.
- Every proof is already run locally when written or changed (Phase 4:
  "each proven red, in THAT commit"). The CI proof step repeats it.
- Without proofs, CI's full job runs the same non-proof tests as the
  push job on the same commit (both `-m "not proof and not slow"`), so
  it would only repeat the push job.
Revised options, replacing options 1 to 3 above:

1. Now (about 60 minutes, best guess; 0 metered): remove the full job
   from `.github/workflows/ci.yml` and the push job's
   `timeout-minutes` (GitHub's 360-minute default applies); a push job
   over 15 minutes becomes a retrospective item that changes what CI
   runs. `select_proofs.py` loses `--sample`; `--run` selects only the
   test files the branch adds or changes, for a local run when wanted.
   `verify_closeout_complete.py`, `test_ci_status.py`,
   `test_ci_workflow.py`, `test_select_proofs.py` (each change with a
   red proof), `SPRINT_CHECKLIST.md` Phases 5 and 7,
   `SPRINT_EXECUTION_WORKFLOW.md` Phase 5 and `CHANGELOG.md` follow.
   Kind: Prevention. `gh pr ready` then waits on the push job only.
2. Now (about 10 minutes, 2 files): remove both jobs' `timeout-minutes`
   and rerun the full job unchanged; card F241, priority 15, first task
   of Sprint 37, with option 1's change. Kind: Workaround now (this run
   takes about 25-35 minutes, best guess), Prevention carded.

**Recommendation (revised): 1.** It applies the team lead's rules and
removes a step that repeats work already done, in this sprint.
Option 2 spends another full CI run, of about half an hour, on proofs
that were already proven when written.

## D9. Are document tests and regular tests run once, and is CI sampled?
Asked 2026-12-08 at the Sprint 36 close-out, from the team lead: "Regular
tests (not including red-proof tests) can be selected on a 1-in-20
rotating sample (%) for ci." and "We should remove all duplicative
testing for all documents in the sprint execution docs."
**What.** Today a document change runs its guards twice: in the local
gate (`select_proofs.py --tests`, which adds the guards in `ALWAYS` and
every test that names the document) and in CI's push job, which runs
every non-proof test on every push (D17 b, "the safety net"). There is
no analysis yet of which tests run in both places per sprint, or of the
time each costs.
**Why it matters.**
- Running a document guard twice costs laptop minutes and shows nothing
  new: Linux and Windows read a document the same way, except line
  endings and paths, which the guards can handle themselves.
- Some document guards fail without any document changing. On
  2026-12-08 `test_changelog_currency.py` failed in CI because a commit
  date moved, while no CHANGELOG line changed; the local gate did not
  select it. A rule of "only when changed" misses this kind.
- Sampling 1 in 20 of the regular tests in CI drops the safety net for
  the local selection. CI found 10 refusals the local gate missed in
  Sprint 36, and the CHANGELOG failure above. CI's push job is about 6
  minutes on a server, and it does not block work on the laptop.
**Kind per option.**
- Option 1: Prevention (each document guard runs once, in CI).
- Option 2: Prevention for time; it removes the safety net.
- Option 3: none.
**Cost per option.**
- Option 1: about 5 minutes now; card F242, priority 16, Sprint 37
  (about 60 minutes, best guess): measure which tests run locally and in
  CI per sprint and their time, then take the document guards out of
  the local gate (CI's push job runs them once); CI keeps every
  non-proof test.
- Option 2: about 5 minutes now; card F242 as in option 1 (about 90
  minutes, best guess), but CI's push job also runs only the changed
  files' tests, the guards and a 1-in-20 rotating sample of the rest.
- Option 3: 0 minutes.
**Recommendation: 1.** It removes the duplicate document runs the team
lead named, from the laptop where they cost time. It keeps CI's full
non-proof run, which costs no laptop time and found failures the local
selection missed this sprint. Option 2's sampling would have found
those failures with about a 1-in-20 chance.
**Options.**

1. Card F242, priority 16, Sprint 37: measure the duplication; document
   guards run once, in CI's push job only; CI keeps every non-proof
   test.
2. Card F242, priority 16, Sprint 37: as option 1, and CI's push job
   runs the changed files' tests, the guards and a 1-in-20 rotating
   sample of the other non-proof tests.
3. No change to document or regular-test selection.

**Answers (team lead, 2026-12-08): "d8. 1 d9. 1".** D8 revised option
1: CI's full job and both time limits removed; `select_proofs.py --run`
takes only the changed test files, with no `--sample`; the close-out
hook requires the `test` job on the HEAD (Task L, #171). D9 option 1:
card F242, priority 16, Sprint 37.
