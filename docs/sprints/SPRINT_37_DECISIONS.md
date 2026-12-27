# Sprint 37 Decisions

Every decision is written here in full before it is asked (CLAUDE.md,
"Things Claude Should NOT Do", first entry).

## D1. Which cards make up Sprint 37?
Asked 2026-12-09 at backlog refinement Pass 2 (Phase 8.4).
**What.** Sprint 37's scope, from the 2026-12-09 slate. Under Sprint 36
D2 option 2 every open card is ranked by what it can teach against its
cost (P2-A10). The team lead's earlier answers already target six cards
at Sprint 37: F238 ("first of the two", 2026-12-02), F205 (only if
F238's S edge holds), F237 (i1 option b), F239 (if EvidenceBasedDB has
read the article: it has, 2026-12-04), F240 (D7, "ranked at the Sprint
37 refinement") and F242 (D9). The learning-document update is a
standing timed task of every sprint (Sprint 36 Q1). Card estimates, all
`[no-history]`: F238 150, F240 120, F239 90, F237 40, F242 60, the
learning documents 30; F205 90 plus 210-310 metered s. Calibration:
Sprint 36's ten tasks ran at 635 of 970 estimated minutes (0.65);
its tooling tasks at 0.2-0.78, its analysis tasks at 0.39-1.45. The
sprint target is 1-2 hours including testing.
**Why it matters.**
- F238 checks the only positive reading Phase 2 has (Experiment 5b's
  segment S) on a month the proxy did not see. Its answer decides
  whether F205 spends device seconds.
- F240 decides whether any more Experiment 3 device time can teach
  anything: F218's problem was convex, so its answer was fixed in
  advance.
- F239 turns a read article into proposed experiments; the article
  argues the classical bar is now a tabular foundation model, not
  XGBoost, which changes what our champion comparison means.
- F237 and F242 are small tooling cards that the team lead asked for;
  F242 removes duplicate document test runs from the laptop.
**Kind per option.**
- Option 1: planned work with prevention (F240's convexity check before
  any device block; F237's hook; F242's single test run).
- Option 2: planned work, nearer the time target; F240 and F239 wait
  one sprint.
- Option 3: option 1 plus the Sprint 38 learning cards.
**Cost per option.** Zero metered seconds unless F205 runs.
- Option 1: F238, F240, F239, F237, F242 and the learning documents:
  490 card minutes, about 320 calibrated (0.65), about 5.3 hours; about
  20 files. If F238's held-out S edge holds, F205 adds 90 minutes and
  210-310 metered s, its block shown for approval first (Criterion H).
- Option 2: F238, F237, F242 and the learning documents: 280 card
  minutes, about 180 calibrated, about 3 hours; about 10 files. F205 as
  in option 1.
- Option 3: option 1 plus F221 (90), F224 (150) and F228 (45): 775 card
  minutes, about 500 calibrated, about 8.4 hours; about 30 files. F205
  as in option 1.
**Recommendation: 1.** Every card in it is one the team lead already
targeted at Sprint 37, and each answers a question that changes a
later decision: F238 decides F205, F240 decides future device blocks,
F239 decides whether a tabular foundation model joins the comparison.
It is over the 1-2 hour target; option 2 is the nearest to the target
that keeps F238 first. Option 3 is about four times the target.
**Options.**

1. F238 first, then F205 only if F238's held-out S edge holds (its
   block shown for approval first), F240, F239, F237, F242, and the
   learning-document update.
2. F238 first, then F205 only if F238's held-out S edge holds (its
   block shown for approval first), F237, F242, and the
   learning-document update. F240 and F239 move to Sprint 38.
3. Option 1, plus F221, F224 and F228.

**Answer (team lead, 2026-12-09), none of the three options; the scope
as written:** "Sprint 37 Scope should include the below items": F238;
F205 ("Run regardless of results in F238 - need to run as an
experiment"); F240; F239; F237; F242; F221; F224; F231; F193 ("can we
move priority to 30 for next sprint"; asked as D3); F207; F204; F206;
F208; F161; F143; and two new cards assigned to this sprint: "Take all
the full-gate hardware simulators off of HOLD - see what was done in the
https://github.com/kimmeyh/qbraid2026illicithkimmey/ repository to run
the suite of simulators at no cost, then adapt all the full-gate backlog
items to use the simulators. OK with running the same problem on all the
simulators. - add additional backlog items as needed" (F244; its scope
asked as D4, its account as D5) and "implement a full-gate code
optimizer for the full-gate quantum code (TKET is only one example) and
analyze the QML packages available" (F245). F228 is not selected and
leaves Sprint 37 (defined-scope rule).

## D2. Is a red proof rerun when a file it mutates changes?
Asked 2026-12-09 at backlog refinement Pass 2 (Phase 8.4), from the
Sprint 36 close-out.
**What.** Sprint 36 D8 option 1 set the rule: a red proof runs once,
when its test is written or changed, never in CI. On 2026-12-08 the
proof `test_the_git_refusal_can_fail` could not run: F210 (5443190) had
added a second copy of the line it mutates in `select_proofs.py`, and
the proof's own test file had not changed, so nothing reran it. It was
found by chance, when D8's change made its test file change.
**Why it matters.**
- A proof whose target moved either refuses to run (as here) or, in
  the rare case, mutates the wrong line and passes while proving
  nothing. The test it guards still runs on every push either way.
- One occurrence in Sprint 36. F180 (Sprint 31) recorded proofs that
  failed because a file they mutate changed; those, too, were proofs
  that broke, not defects they hid.
- A second trigger reruns some proofs in sprints that change shared
  code, which is the cost D8 removed.
**Kind per option.**
- Option 1: Prevention (a proof is rerun when its mutation target
  changes).
- Option 2: none; D8's rule stands, and a broken proof is fixed when its
  test next changes.
**Cost per option.**
- Option 1: card F243, about 30 minutes (`select_proofs.py --run` also
  selects a test file whose `Mutation` paths name a changed file; its
  test with a red proof); local proof time grows in sprints that change
  a mutated file (best guess: 1-5 proof files, 2-10 minutes).
- Option 2: 0 minutes.
**Recommendation: 2.** One occurrence, which broke a proof rather than
hiding a defect, does not justify reopening the rule set the day before.
If it recurs, the retrospective raises it with two cases.
**Options.**

1. Card F243, priority 48: `select_proofs.py --run` also selects the
   test files whose proofs mutate a changed file.
2. No card; Sprint 36 D8's rule stands.

**Answer (team lead, 2026-12-10): option 2** ("d2. b"; the terminal
shows option 2 as b). No card; Sprint 36 D8's rule stands. The same
answer adds: "also noting that red proofs are not needed for documents
other than the 3 "ML QML and...".md files and any final submission-like
documents - does that make sense?" That question is asked as D6.

## D3. Is F193 in Sprint 37 or Sprint 38?
Asked 2026-12-09 at Sprint 37 planning (Phase 3.7), from the D1 answer.
**What.** The D1 answer lists F193 (CVQBoost in the SPECTRA pocket: the
FourierWall2 configuration repeated, about 4 hours `[extrapolated]`,
zero metered) with the note "can we move priority to 30 for next
sprint". It is not clear whether "next sprint" means the sprint now
being planned (37) or the one after it (38). Its priority becomes 30 in
both readings.
**Why it matters.**
- In Sprint 37, F193 adds 240 card minutes (about 155 calibrated) to a
  sprint whose other cards already total 1,810 minutes (about 19.6
  calibrated hours).
- In Sprint 38, it heads that sprint's slate at priority 30.
- F193 does not depend on any Sprint 37 card, and no Sprint 37 card
  depends on it.
**Kind per option.**
- Option 1: planned work, deferred one sprint.
- Option 2: planned work, this sprint.
**Cost per option.** Zero metered seconds in both.
- Option 1: 0 minutes in Sprint 37; the card's header edited (1 file).
- Option 2: 240 card minutes in Sprint 37 (Task S), steps 1 to 5 of the
  card; about 3 files.
**Recommendation: 1.** "For next sprint" most often means the sprint
after the one being planned, and Sprint 37 is already about ten times
the 1-2 hour target.
**Options.**

1. F193 at priority 30, targeted at Sprint 38.
2. F193 at priority 30, in Sprint 37 as Task S.

**Answer (team lead, 2026-12-10): option 1.** F193 at priority 30,
targeted at Sprint 38.

## D4. How much of the full-gate work runs in Sprint 37?
Asked 2026-12-09 at Sprint 37 planning (Phase 3.7), from the D1 answer
(new card F244).
**What.** The team lead asked to take the full-gate simulator cards off
HOLD, to run the qbraid repository's free simulators, to adapt every
full-gate card to the simulators, and to add cards as needed. The
full-gate cards are F116 (entanglement ablation, about 3 hours, HOLD),
F117's simulator part (noise as regularizer, about 4 hours, HOLD), F187
(a circuit with all three quantum properties, about 2 hours, needs a
rescope: one 20-qubit fit is about 17.7 hours on this laptop) and F191
(kernel copy and qubit sweep, about 2 hours). F244 can build the suite
and run one shared problem on it, or also run the experiments.
**Why it matters.**
- The suite is what every full-gate card needs first; one shared
  problem on every simulator shows where the simulators agree before
  any experiment depends on them.
- Running F116 and F117 in Sprint 37 gives their answers one sprint
  sooner, on a suite that has not yet been checked on a real card.
- Under the defined-scope rule, F116, F117, F187 and F191 run only when
  a sprint selects them.
**Kind per option.**
- Option 1: Prevention (the suite and its free-only refusal are proven
  on one problem before experiments rely on them).
- Option 2: planned work, sooner; the same suite, used at once.
**Cost per option.** Zero metered seconds and zero qBraid credits in
both.
- Option 1: F244 as carded, 180 card minutes; F116 and F117's simulator
  part leave HOLD (priorities 44 and 46); F116, F117, F187 and F191
  rewritten to run on the suite and targeted at Sprint 38; about 6
  files.
- Option 2: option 1 plus F116 and F117's simulator part run in Sprint
  37: 180 + 420 card minutes (about 390 calibrated); about 12 files.
**Recommendation: 1.** The suite is new and Sprint 37 is already long;
the experiments are better run in a sprint that starts with a checked
suite.
**Options.**

1. F244 builds the free simulator suite, runs F106's 8-qubit circuit on
   every simulator, takes F116 and F117's simulator part off HOLD
   (priorities 44 and 46), and rewrites F116, F117, F187 and F191 for
   the suite, targeted at Sprint 38.
2. Option 1, and F116 and F117's simulator part also run in Sprint 37,
   as Tasks T and U.

**Answer (team lead, 2026-12-10): option 1, with an addition:** "but
take the other full-gate simulator backlog items off hold for next
sprint". Applied: F116 and F117's simulator part leave HOLD now, not
when F244 lands, at priorities 44 and 46, targeted at Sprint 38. No
other full-gate simulator card is on HOLD (the HOLD list holds F30, a
Dirac-3 card, and F118 to F120, which are not gate-based; F187 and
F191 are at priorities 45 and 55). F117's paid "cheapest hardware" step
is not a simulator item and stays HOLD.

## D5. May F244 send jobs to qBraid's free cloud simulators?
Asked 2026-12-09 at Sprint 37 planning (Phase 3.7), from the D1 answer
(new card F244).
**What.** The qbraid repository ran jobs at 0 credits on five qBraid
cloud simulators (`qir-sv`, the IonQ simulator, Quobly `alloy-forge`,
QPerfect `mimiq-sv` and `mimiq-mps`; its free probe, 2026-12-04,
recorded a balance change of 0.0). Sending from this repository needs
the team lead's qBraid account on this machine, which this repository
has never used. The local simulators (the NumPy reference, PennyLane,
Qiskit Aer, a device noise model) need no account.
**Why it matters.**
- The cloud simulators are a different code base from the local ones,
  so agreement across both is a stronger check than local agreement.
- An account that can also reach paid devices needs a refusal that
  sends only to a simulator listed at 0 credits, and stops if the
  balance changes. The qbraid repository built that refusal and found
  that a device listed at 0 credits can still cost credits ("a QPU
  listed at 0 credits is not trusted").
- The key must never enter the repository, which is public.
**Kind per option.**
- Option 1: Prevention (the free-only and balance-change refusals,
  ported with tests, stop a paid job before it is sent).
- Option 2: Workaround (the cloud simulators wait; the local suite
  runs alone).
**Cost per option.** Zero metered seconds and zero credits in both.
- Option 1: about 40 of F244's 180 minutes (the refusals and their
  tests, one Bell job on `qir-sv` first); the team lead makes the qBraid
  API key available to this machine's `qbraid` client, outside the
  repository, the same account the qbraid repository used.
- Option 2: F244 runs the local simulators only; the cloud part is
  carded as F246, Sprint 38; F244's estimate drops to about 140 minutes.
**Recommendation: 1.** It is what the team lead asked for ("run the
suite of simulators at no cost"), and the refusal that keeps it free
already exists to port.
**Options.**

1. F244 sends to qBraid's free cloud simulators through the ported
   free-only and balance-change refusals; the team lead makes the qBraid
   API key available to this machine's `qbraid` client, outside the
   repository.
2. F244 runs the local simulators only; the qBraid cloud simulators are
   carded as F246, Sprint 38.

**Answer (team lead, 2026-12-10): option 1** ("added to .env"). The key
is in the repository root's `.env`, which `.gitignore` line 6 ignores
(`git check-ignore -v .env`, checked 2026-12-10) and git does not
track. F244 reads it from there into the `qbraid` client at run time;
it never prints, logs or stores the key, and no result file records it.

## D6. Which document guards need a red proof?
Asked 2026-12-10 at Sprint 37 planning (Phase 3.7), from the D2 answer.
**What.** The team lead wrote: "red proofs are not needed for documents
other than the 3 "ML QML and...".md files and any final
submission-like documents - does that make sense?" Today every new or
changed guard gets a red proof, run once when it is written (Sprint 36
D8 option 1). Of the 81 test files with a red proof, 18 name a
document. Those check four kinds of thing:
- the learning documents (`test_learning_docs.py`, the three files in
  `docs/learning/`);
- the documents of record and filings (`test_phase2_prereg_filed.py`,
  `test_phase2_prereg_draft.py`, `test_phase2_prereg_amendments.py`);
- figures in result documents, which must resolve to a result file
  (`test_phase2_figures_resolve.py`, and per-experiment ones such as
  `test_f157_spectra_docs.py`, `test_f166_docs.py`,
  `test_f174_docs.py`);
- process format (`test_decisions_stored_in_full.py`, and the other
  guards on sprint documents).
**Why it matters.**
- A red proof costs time when its guard is written: best guess 5-15
  minutes each, `[no-history]` per guard.
- A guard with no red proof can be vacuous. CLAUDE.md records three
  vacuous guards; one, the changelog-currency guard, was a
  process-document guard. A vacuous format guard lets a format slip
  through, which a reader sees.
- A vacuous figure guard lets a wrong number stand in a result
  document. Those numbers feed the learning documents and any later
  filing, and the standing rule is that every reported number comes
  from a result file. The fault is not visible on reading.
- Guards on code (hooks, refusals, runners) are not documents and keep
  their red proofs under every option.
**Kind per option.**
- Option 1: Workaround (saves proof time; accepts that a vacuous guard
  on any other document may ship).
- Option 2: Workaround (the same saving on format guards; figure guards
  keep their proofs).
- Option 3: Prevention (every guard is shown to fail).
**Cost per option.** Zero metered seconds in all.
- Options 1 and 2: about 20 minutes, added to Task F (F242, which
  already changes the document guards): the rule written in
  `docs/SPRINT_CHECKLIST.md` (Phase 4),
  `docs/testing/F180_PROOFS_AND_RISK_BASED_TESTING.md` and CLAUDE.md's
  "Prove it FAILS" entry; 3 files. Existing proofs stay; the rule
  applies to guards written or changed from now on. Saving: best guess
  5-15 minutes per new document guard.
- Option 3: 0 minutes.
**Recommendation: 2.** It makes sense for format guards: their failure
is visible and cheap. Figure guards are the exception: they check that
a number is true, not that a document is shaped right, and they feed
the documents the team lead named. Prevention (option 3) is not chosen
because a format guard's proof costs more than the slip it would catch.
**Options.**

1. A red proof is needed only for a guard on the three
   `docs/learning/ML QML and QC Understandings about Quantum Advantage`
   documents or on a submission-like document (`docs/paper/`,
   `docs/submission/`, `experiments/PREREGISTRATION.md`, the Phase 2
   preregistration and its amendments, and any document sent outside
   the project). Code guards keep red proofs. Written into the three
   files in Task F.
2. Option 1, and a guard that checks a document's figure resolves to a
   result file (`test_phase2_figures_resolve.py`,
   `test_document_figures_resolve.py` and the per-experiment document
   tests) also keeps its red proof.
3. No change: every new or changed guard keeps its red proof.

**Answer (team lead, 2026-12-11): option 2** ("d6. 2"). A red proof is
needed for a guard on the three learning documents, on a
submission-like document, or that checks a document's figure resolves
to a result file. Code guards keep red proofs. Written into the three
files in Task F.

## D7. Which tabular foundation model cards are added (F239)?
Asked 2026-12-11 at Sprint 37 execution (Task D, F239), from the card's
acceptance ("the proposed cards stored in full in the sprint's decisions
file and answered").
**What.** F239 read the article "The bar for quantum credit models
moved" through EvidenceBasedDB (27 assertions) and primary sources
(`docs/phase2/F239_TFM_INTAKE.md`). The article measured tabular
foundation models (TFMs) only at 2,000 training rows, on ROC-AUC, with
22% positives; its author states he has not measured them at production
size. Our IEEE-CIS fold trains on 410,600 rows at 3.5% fraud and scores
AUPRC and alert budgets. Four cards are proposed, all zero metered
seconds, all local inference only:
- **F246. A local TFM beside the champion and the proxy, IEEE-CIS
  month 4** (~150m [no-history]). Learning question: does a no-tuning
  TFM on a subsampled context (every fraud plus stratified non-frauds, at
  most 50,000 rows) reach LightGBM's AUPRC (0.5785) or the proxy's
  (0.4862), and what is its recall at 0.5%? Above the proxy: TFMs join
  the default baseline set and every quantum claim must clear them.
  Below it: TFMs are weak at this size and prevalence. Models: TabICLv2
  (BSD-3-Clause; a feature cut to at most 100 features, ranked on month
  3) and a second model named by the option. Context size and feature
  cut chosen on month 3; seeds 42-51 vary the context sample; outcome
  blocks; torch and the TFM package added as an optional dated group in
  the lock file.
- **F247. The TFM edge against context size** (~90m [no-history]):
  F246's model at 2,000, 10,000 and 50,000 context rows, with LightGBM
  refit on the same subsample. A gap that shrinks with size says the
  article's edge is a small-data effect; one that holds makes TFMs the
  bar at production size. Depends on F246.
- **F248. A TFM lane on segment S, or in the selection pool**
  (~60m [no-history]): if F238's S edge holds, does the TFM also rank S's
  frauds above the champion; if not, does the TFM as one learner in the
  proxy's pool raise pool AUPRC. Depends on F238 and F246.
- **F249. A guard for TFM runs** (~45m [no-history]): a test fails a TFM
  result whose provenance lacks the model name, the weight version and
  its SHA-256, and a TFM module that imports an API client
  (`tabpfn_client`, `neuralk`, an NIM endpoint); each check proven red.
  Depends on F246.
**Why it matters.**
- The article's claim, that a quantum credit result without a TFM in
  its baseline set is incomplete, applies to every comparison this
  project reports. The repository has not tested it.
- The untested case, production size at low prevalence, is ours, so the
  result teaches something the article does not.
- License: TabPFN's 2.5 and later weights are non-commercial; TabPFN v2
  weights are Apache 2.0 with attribution; Kumo Tabular's are OpenMDW-1.1
  (commercial use allowed; its size limits Unverified).
**Kind per option.**
- Options 1 and 2: planned work (a baseline the project lacks), with
  F249 as Prevention (pinned weights, no data sent off the machine).
- Option 3: planned work, smaller (no guard yet).
- Option 4: none; the article's claim stays untested here.
**Cost per option.** Zero metered seconds in all; new packages: torch
and the TFM packages, as an optional group.
- Option 1: F246 and F249 carded, priorities 40 and 42, Sprint 38: about
  195 card minutes there; F247 and F248 are noted on F246 as follow-ons,
  carded after its result; 1 file now (the master plan).
- Option 2: as option 1 with Kumo Tabular as F246's second model.
- Option 3: all four carded (F246 to F249), priorities 40 to 46, Sprint
  38: about 345 card minutes.
- Option 4: 0 minutes.
**Recommendation: 1.** F246 answers the question the article leaves
open, and F249 keeps the runs local and pinned, which the article itself
names as the production blockers. F247 and F248 depend on F246's result,
so carding them now fixes scope before it is known. TabPFN v2 is the
second model because its weights allow use with attribution, and its
limits are documented, where Kumo's are not.
**Options.**

1. Card F246 (TabICLv2 and TabPFN v2, local) and F249 (the guard), priorities 40 and 42, targeted at Sprint 38; F247 and F248 noted on F246 as follow-ons.
2. Option 1, with Kumo Tabular in place of TabPFN v2 as F246's second model.
3. Card all four, F246 to F249, priorities 40, 42, 44 and 46, targeted at Sprint 38, with TabPFN v2 as F246's second model.
4. No cards; F239 closes with the intake document only.

**Answer (team lead, 2026-12-12): option 1** ("1"). F246 and F249 carded at priorities 40 and 42 for Sprint 38; F247 and F248 noted on F246 as follow-ons.

## D8. What follows F240's non-convex form?
Asked 2026-12-11 at Sprint 37 execution (Task C, F240), from P2-A19's
rule ("yes proposes a device run as its own card under Criterion H").
**What.** F240 (`docs/phase2/F240_NONCONVEX.md`) found the equal-weight
cardinality form of Experiment 3's selection non-convex on 3 of 6
instances, and P2-A19's rule met on those 3: the best energy found is
below greedy's and the rounded relaxation's by more than 1e-6. But the
gap is 1.7e-6 to 6.4e-5 in an energy near -0.70 or -0.82, every
annealing seed reaches the same best in seconds, and the fraud value is
at most +0.017 recall at 0.5% (one instance). Whether that best is the
global optimum is not known: the relaxation bound is 0.05 to 0.16 below
it. F218 also showed (part 1) that on the convex form the device
returns the classical optimum exactly.
**Why it matters.**
- A device run can only teach something if the classical best is not
  the global optimum; otherwise the device can at most match it.
- An exact solve (a mixed-integer quadratic program, SCIP already in
  the lock) settles that at zero metered cost.
- Carding the device run now spends a refinement on a run whose value
  depends on an answer not yet known.
**Kind per option.**
- Option 1: Prevention (no device time before the exact answer says
  there is a gap to find).
- Option 2: planned work, sooner; the device card waits only on its own
  approval.
- Option 3: none; the device lane on this selection closes now.
**Cost per option.** Zero metered seconds now in all.
- Option 1: F250 carded, about 60 card minutes [no-history], Sprint 38,
  priority 26; 1 file now (the master plan).
- Option 2: F250 as option 1, and F251, Dirac-3S on the 3 non-convex
  instances in integer mode (3 calls; seconds quoted at refinement from
  `qpu_cost_model`, Criterion H), priority 28, Sprint 38; 1 file now.
- Option 3: 0 minutes; F240's write-up records the lane as closed.
**Recommendation: 1.** The exact solve answers whether a device has
anything to find, for free. If it shows the classical best is not
optimal, F250's own write-up proposes the device card with the gap
stated; if it shows the best is optimal, the lane closes with evidence.
**Options.**

1. Card F250, an exact solve of the cardinality form on the 6 instances with SCIP (zero metered), priority 26, targeted at Sprint 38; a device card is proposed only from F250's result.
2. Card F250 as in option 1, and F251, Dirac-3S on the 3 non-convex instances in integer mode (3 calls, seconds quoted at refinement, Criterion H), priority 28, targeted at Sprint 38.
3. No cards; the device lane on this selection closes with F240's write-up.

**Changed since asked (2026-12-11, Sprint 37 Phase 5 review).** Two figures in What are corrected in `docs/phase2/F240_NONCONVEX.md`: on the 3 instances where the rule is met the gap is 1.7e-6 to 6.1e-5 (6.4e-5 is 44 free, which does not meet it); and not every method reaches the best: on 42 free and 43 free swap descent from greedy stays at greedy's energy, and on 44 mid only annealing seed 0 and swap descent reach it. The options and the recommendation are unchanged; the corrections strengthen the case for an exact solve before any device run.

**Answer (team lead, 2026-12-12): option 3** ("3"). No cards; F240's write-up records the device lane on this selection as closed.

## D10. Is F208's device block approved (Task K, B5's QSVM on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F208's dry run
(`experiments/phase2/results/f208_qsvm_device_dry_run.json`). Criterion
H: a metered block needs its own approval with the call count and the
expected seconds.
**What.** Ten calls on Dirac-3S, one per seed 42-51: B5's QSVM problem
exactly (27 variables, B5's recorded features, relaxation schedule 2, one
sample), under amendment P2-A26. The dry run built all ten offline at 27
variables, and seeds 42 and 43 solved exactly reproduce F207's AUPRC.
**Why it matters.** F207 found the emulator and the exact solver equal
on all ten seeds, mean test AUPRC 0.300, against B5's Dirac-3 device at
0.2213 on the same seeds. The block asks whether Dirac-3S returns the
exact vertex (B5's shortfall was Dirac-3's) or reproduces B5's lower
scores (the device sets the lane's score). Not running leaves that open.
**Kind per option.**
- Option 1: planned work (the sprint plan's Task K).
- Option 2: none; the question stays open.
**Cost per option.**
- Option 1: 10 calls. `qpu_cost_model` has no Dirac-3S anchor within 2x
  of 27 variables, so the seconds are unknown; B5 cost about 1.2 s per
  fit on Dirac-3. Cap 120 s, enforced between seeds with a 9 s planning
  high per call. Balance 8,320 s (read 2026-12-11,
  `experiments/results/allocation_reads.json`). About 15 minutes of
  session time plus queue.
- Option 2: 0 s.
**Recommendation: 1.** The smallest block, with the sharpest question:
an exact answer is already known, so any gap is the device's.
**Options.**

1. Approve: 10 calls on Dirac-3S, seconds unknown (B5: about 1.2 s per fit on Dirac-3), cap 120 s.
2. Do not run F208 this sprint.

**Answer (team lead, 2026-12-12): option 1** ("1"). Approved: 10 calls, cap 120 s.

## D12. Is F206's device block approved (Task M, the SPECTRA proxy pools on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F206's dry run
(`experiments/phase2/results/f206_device_dry_run.json`). Criterion H.
**What.** Forty calls on Dirac-3S, seeds 42-51 on each of
energy_steel (833 variables), maintenance_ai4i (298), oilgas_gasturbine
(575) and telecom_churn (833), under amendment P2-A25. Each call
receives the F157 proxy lane's own problem. The dry run rebuilt seeds 42
and 43 of each dataset: all 8 reproduce the stored proxy AUPRC exactly
and all 8 pass A31's resolution screen.
**Why it matters.** It asks whether the device scores like the exact
solve on pools of four sizes and four datasets. A yes lets the SPECTRA
comparison pages stand for the device; a no is a measured device effect
by pool size.
**Kind per option.**
- Option 1: planned work (Task M).
- Option 2: none.
**Cost per option.**
- Option 1: 40 calls; `qpu_cost_model.quote` gives 21-31 s per call at
  833 and 575 variables and 21-22 s at 298, so 840-1,150 s for the
  block. Cap 1,300 s. Balance 8,320 s. About 2 hours of session time
  (each unit rebuilds its pool before its call), mostly unattended.
- Option 2: 0 s.
**Recommendation: 1.** The dry run shows every built unit is the lane's
own problem and passes the screen; the block is the largest of the six,
so it runs after the smaller ones.
**Options.**

1. Approve: 40 calls on Dirac-3S, 840-1,150 s quoted, cap 1,300 s.
2. Do not run F206 this sprint.

**Answer (team lead, 2026-12-12): option 1** ("1"). Approved: 40 calls, cap 1,300 s.

## D13. Is F161's device block approved (Task N, B4's ten cells on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F161's dry run
(`experiments/phase2/results/f161_b4_device_dry_run.json`). Criterion H.
**What.** Ten calls on Dirac-3S: B4's cells telecom_churn (816
variables) and oilgas_gasturbine (560), seeds 42-46, label `target`,
under amendment P2-A27. Built by F142's B4 builder with seeded weak
learners and scored by F142's scorer (B4's in-segment edge against the
matched random control) plus outcome blocks. The dry run built all ten:
every unit passes A31's resolution screen, and seeds 42 and 43 of each
cell rebuild to the same problem.
**Why it matters.** It asks whether Dirac-3S changes B4's null or
negative in-segment edges from Dirac-3. A no closes the SPECTRA
in-segment lane for the device on both generations; a yes means Phase
1's B4 reading is Dirac-3's only. F162 and F157 (the proxy below the RBF
SVM on both datasets) predict no.
**Kind per option.**
- Option 1: planned work (Task N; the team lead's D1 selection answers
  the card's run condition 1, and the balance answers condition 2).
- Option 2: none.
**Cost per option.**
- Option 1: 10 calls, `qpu_cost_model.quote` 21-31 s each, 210-310 s.
  Cap 340 s. Balance 8,320 s. About 30 minutes of session time.
- Option 2: 0 s.
**Recommendation: 1.** The card was selected for this sprint, both run
conditions hold, and the dry run found nothing that blocks a send.
**Options.**

1. Approve: 10 calls on Dirac-3S, 210-310 s quoted, cap 340 s.
2. Do not run F161 this sprint.

**Answer (team lead, 2026-12-12): option 1** ("1"). Approved: 10 calls, cap 340 s.

## D11. Is F204's device block approved, and with the resolution screen enforced or reported (Task L, the ULB proxy pool on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F204's dry run
(`experiments/phase2/results/f204_device_dry_run.json`). Criterion H.
**What.** Ten calls on Dirac-3S, seeds 42-51, each receiving the ULB
proxy lane's own problem (833 variables), under amendment P2-A24. The
dry run rebuilt seeds 42 and 43: both reproduce F166's stored test
AUPRC exactly (0.824489 and 0.782858), and both FAIL A31's resolution
screen: the off-diagonal spread of J is 0.014 and 0.007 of the step the
device is modeled to resolve (pass needs at least 1). P2-A24 says each
unit must pass the screen before it is sent, so as written the block
sends nothing.
**Why it matters.**
- The screen is a model (A31: about 200:1 resolution). F221 (this
  sprint) found that model not supported for the continuous mode: with
  no rounding the emulator lands on Dirac-3S's samples on all six F218
  instances, held-out distance 1.2e-07 against 0.0024 for the 200:1
  model. F142 reported, not enforced, this screen for the ULB pool (its
  B2 unit).
- Sending with the screen reported tests the screen itself: if the
  device still matches the exact solve, the screen is too strict for
  this mode; if not, the screen was right.
- Not sending keeps P2-A24 as written and leaves the ULB device lane
  open.
**Kind per option.**
- Option 1: Prevention (a dated supplement to P2-A24 written before the
  first call, and the module's ULB card set to report the screen, so the
  rule changes in the record, not silently).
- Option 2: none; the lane stays open.
**Cost per option.**
- Option 1: 10 calls, `qpu_cost_model.quote` 21-31 s each, 210-310 s.
  Cap 340 s. Balance 8,320 s. About 30 minutes of session time plus
  about 15 minutes for the supplement and the module change.
- Option 2: 0 s.
**Recommendation: 1.** F221's evidence says the screen's model does not
describe the continuous mode, and the run measures that directly on a
problem whose exact answer is known.
**Options.**

1. Approve with the screen reported, not enforced: a dated supplement to P2-A24 first, then 10 calls on Dirac-3S, 210-310 s quoted, cap 340 s.
2. Do not run F204 this sprint (P2-A24 as written; the screen fails, so nothing is sent).

**Answer (team lead, 2026-12-12): option 1** ("1"). Approved with the screen reported; the supplement to P2-A24 is written before the first call. Cap 340 s.

## D14. Is F143's device block approved (Task O, telecom_churn with all 18 features on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F143's dry run
(`experiments/phase2/results/f143_b4_device_dry_run.json`). Criterion H.
**What.** Five calls on Dirac-3S: B4's telecom_churn cell with the
`age` drop lifted (18 features), seeds 42-46, under amendment P2-A28.
**The dry run built 969 variables, not the 987 the card and P2-A28
state** (B4's builder, schedule 3, makes 969 learners from 18
features). Every unit passes the screen, and seeds 42 and 43 rebuild to
the same problem.
**Why it matters.** It asks whether the dropped feature caused B4's
negative edges on telecom_churn. F157 (the proxy below the RBF SVM on
this dataset) and B4's negative edges predict no change.
**Kind per option.**
- Option 1: planned work (Task O), run at the size the builder makes.
- Option 2: none.
**Cost per option.**
- Option 1: 5 calls; `qpu_cost_model.quote(969, 8)` gives 21-31 s per
  call from 3 anchors, 105-155 s, but 969 is above the largest anchor
  (833), so the high figure is a floor, not a bound. Cap 600 s, checked
  between units. Balance 8,320 s. About 20 minutes of session time.
- Option 2: 0 s.
**Recommendation: 1.** The size differs from the card's figure but the
question is the same, and the cap bounds the unknown high end.
**Options.**

1. Approve: 5 calls on Dirac-3S at 969 variables, 105-155 s quoted (high end a floor), cap 600 s.
2. Do not run F143 this sprint.

**Answer (team lead, 2026-12-12): option 1** ("1"). Approved: 5 calls at 969 variables, cap 600 s.

## D9. Is F205's device block approved (Task B, the IEEE-CIS proxy pool on Dirac-3S)?
Asked 2026-12-11 at Sprint 37 execution, after F205's dry run
(`experiments/phase2/results/f205_device_dry_run.json`). Criterion H.
**What.** Ten calls on Dirac-3S, seeds 42-51, each receiving the IEEE-CIS
proxy lane's own problem (833 variables, months 0-3), under amendment
P2-A23; each fit scored on month 4, month 5, and segment S in both. The
dry run rebuilt seeds 42 and 43: both reproduce F174's stored month-4
AUPRC exactly (0.460715 and 0.472459) and both pass A31's resolution
screen.
**Why it matters.** The team lead asked for this lane to run as an
experiment whatever F238 found (D1). It asks whether the device scores
like the exact solve overall and on S; F238 closed routing S on the
proxy, and this says whether that reading carries to the device. F144
and F218 predict yes.
**Kind per option.**
- Option 1: planned work (Task B).
- Option 2: none.
**Cost per option.**
- Option 1: 10 calls, `qpu_cost_model.quote` 21-31 s each, 210-310 s.
  Cap 340 s. Balance 8,320 s. About 2 hours of session time, mostly
  unattended: each unit rebuilds its IEEE-CIS pool (about 8-14 minutes)
  before its call.
- Option 2: 0 s.
**Recommendation: 1.** Selected by the team lead to run regardless, and
the dry run shows the device would receive exactly the lane's problem.
**Options.**

1. Approve: 10 calls on Dirac-3S, 210-310 s quoted, cap 340 s.
2. Do not run F205 this sprint.

**Answer (team lead, 2026-12-12): option 2** ("2"). F205 is not run this sprint; zero metered.

## D15. Is F204's tenth seed (51) run, with the cap raised for one call?
Asked 2026-12-13 at Sprint 37 Manual Validation, after F204's block
(`experiments/phase2/results/f204_device.json`). Criterion H.
**What.** F204 ran 9 of its 10 approved calls (296 metered seconds).
Before seed 51 the module's cap check refused the call: the quote model,
having learned from this sprint's F143 and F161 calls, now quotes 46.6 s
high at 833 variables, and 296 + 46.6 passes the 340 s cap. No call was
sent. The 9 seeds already read clearly: device minus exact AUPRC -0.00013
(95% t-interval -0.00020 to -0.00006), inside P2-A24's +/-0.005 margin,
with every unit failing the screen and the device still at the exact
optimum (`docs/phase2/F204_DEVICE.md`).
**Why it matters.** P2-A24 fixed 10 seeds; the result has 9. A tenth seed
cannot move an interval this narrow across the margin, so it completes
the record rather than changing the reading.
**Kind per option.**
- Option 1: Workaround (completes this block only); chosen against
  Prevention because the reading does not depend on it.
- Option 2: none; the result stands at 9 seeds, stated as such.
**Cost per option.**
- Option 1: 1 call, about 33 s measured (31 to 34 s on the 9 calls),
  46.6 s quoted high; the cap raised from 340 s to 390 s by a dated
  supplement to P2-A24 before the call. About 15 minutes of session time,
  most of it rebuilding the ULB pool.
- Option 2: 0 s.
**Recommendation: 2.** The 9 seeds answer P2-A24's question and P2-A29's
with room to spare; the tenth seed adds a row, not information.
**Options.**

1. Run seed 51: 1 call on Dirac-3S, about 33 s, F204's cap raised from 340 s to 390 s by a dated supplement to P2-A24 first.
2. Do not run seed 51; F204 stands at 9 of 10 seeds.

**Answer (team lead, 2026-12-13): option 1** ("d15. 1"). Approved: 1 call
on Dirac-3S for seed 51, about 33 s; F204's cap raised from 340 s to
390 s by amendment P2-A30, committed before the call.

## D16. Is an exact solve of F240's selection form carded, with a larger arm that tests whether a device could have room to win?
Asked 2026-12-14 at Sprint 37 Manual Validation, from the team lead's
question on `docs/phase2/F240_NONCONVEX.md`: "Does [this] lead to
further proposed experiments where the simulator could beat the best
classical method and if so can you propose one."
**What.** The plain answer is no. A simulator or an emulator runs on a
classical computer, so it is itself a classical method and cannot beat
the best classical method. Only the device could, and only where an
exact solver certifies a gap that the classical heuristics leave. In
detail:
- A full-gate simulator cannot hold one qubit per learner at F240's
  sizes (60 and 136 learners) exactly, and any problem small enough to
  simulate exactly is small enough to solve exactly on a classical
  computer. (Inferred, a general argument.)
- Our Dirac-3 emulator's integer mode is a randomized integer local
  search (`dirac3_emulator.solve_integer`), a classical heuristic
  simpler than F240's annealing. It cannot beat annealing by design.
- So a device can only win where classical heuristics leave a gap that
  an exact solver certifies is there: an instance too large for the
  exact solve to finish inside its cap. F240's sizes are probably
  inside SCIP's reach (Unverified). The emulator runs in part (b) only
  as a reference point for what the device would be compared with.
The card proposed is F250. Part (a): SCIP (`pyscipopt` 6.2.1, in the
lock) solves the cardinality form exactly on F240's 6 instances. Part
(b): the same form built from F204's stored ULB problems (833 learners),
m fixed in the entry before the run, solved at matched wall time by SCIP
(its dual bound gives the certified gap), annealing, swap descent and the
emulator's integer mode. Learning question (P2-A10): where the heuristics
stop, does a certified gap remain that a device could close? Yes: a
Dirac-3S block is proposed as its own Criterion H decision, with the gap
stated. No: the device lane on selection stays closed, now with evidence.
D8 (answered 2026-12-12, option 3) closed this lane without the exact
solve; option 1 or 2 here reopens it at zero metered cost.
**Why it matters.**
- Without the exact solve, F240's closing rests on a heuristic
  argument: the relaxation bound is 0.05 to 0.16 below the best found.
- Part (b) is the only setting found where a non-classical solver could
  show more than a match.
- The fraud value of the gaps found so far is small (at most +0.017
  recall at 0.5%, one instance), so a win on energy may not move fraud
  caught.
**Kind per option.**
- Option 1: Prevention (no device time before an exact solver shows a
  gap at a size the device accepts).
- Option 2: Workaround (settles D8's six instances only; the size where a
  gap could exist stays untested).
- Option 3: none; D8's answer stands.
**Cost per option.** Zero metered seconds in all.
- Option 1: F250 about 120 card minutes [no-history], priority 27,
  Sprint 38; run time inside the cap rule of retrospective i1; 1 file now
  (the master plan).
- Option 2: F250 part (a) only, about 60 card minutes [no-history],
  priority 27, Sprint 38; 1 file now.
- Option 3: 0 minutes.
**Recommendation: 1.** It answers the team lead's question at the one
size where an answer other than "match" is possible, for no metered
time. Part (a) alone (option 2) would most likely confirm F240 and leave
the question open.
**Options.**

1. Card F250 with parts (a) and (b): SCIP exact solve on F240's 6 instances, and the 833-learner ULB selection at matched wall time (SCIP, annealing, swap descent, emulator integer mode), zero metered, priority 27, Sprint 38.
2. Card F250 with part (a) only: SCIP exact solve on F240's 6 instances, zero metered, priority 27, Sprint 38.
3. No card; D8's answer (lane closed) stands.

**Answer (team lead, 2026-12-15): option 1**, with this note, verbatim:
"1 Note: anything that beats currently best known using our classical
computing methods (using a simulator) is also valuable. We are trying to
get better predictions than currently known max (that don't include our
work), not just by a Quantum Computer. Also looking for when a Quantum
Computer can beat our best classical or anyone classical outside of our
work. Does that make sense? Do we have anything that beats the best
classical predictions outside of our work?"

**Changed since asked (2026-12-15).** The What above answered a narrower
question than the team lead's: whether a simulator can show a quantum
advantage. The team lead's goal is wider: better predictions than the
best known result outside this project, by any method, simulated and
quantum-inspired lanes included. Two goals are now kept apart, each with
its own label:
- A prediction gain: any lane of ours (classical, simulated or
  quantum-inspired) that beats the best published result. It is a
  classical result unless a device produced it.
- A quantum gain: a device that beats our best classical result, or the
  best published classical result. It needs device evidence.
F250 is carded for both: every solver's selection in part (b) is scored
on held-out rows with the outcome block, not only on energy, and a
selection by any solver (the emulator included) with better held-out
recall at 0.5% than annealing's is recorded as a prediction gain,
labeled classical. The question "do we have anything that beats the best
result outside our work" is D18.

## D17. Is a longer run of F224's shape-free model carded?
Asked 2026-12-14 at Sprint 37 Manual Validation, from the team lead's
request on `docs/phase2/F224_RIEMANNIAN.md` ("can you propose a backlog
item (or update an existing one) for this").
**What.** F224 trained for 60 steps at step size 1.0, the largest in its
grid, and the loss was still falling (0.50 to between 0.433 and 0.464).
Mean test AUPRC 0.128 (encoding A) is below F106's circuit (0.175) on the
same rows, so the learning question is not settled: the run says "60
steps are not enough", not "the 8 features are the limit". No existing
card covers a longer run; F224's card is done. The card proposed is
F252 (F251 is left unused, because D8 option 2 named it for a different
card). Scope: part 1 of F224 only, encoding A only (encoding B moved
AUPRC by 0.002), seeds 42-46, the same rows and features; the step grid
extended upward to (10, 3, 1, 0.3), keeping F224's rule (the largest
step that lowers the loss on each of the first 5 steps); training stops
when the loss falls by less than 1e-4 over 20 steps, or at 600 steps.
The paper's Theorem 2 bound on the step size was not re-read for F224
(P2-A22 marks it Unverified). So steps 10 and 3 are admitted only by
the probe rule, and the module's check that the loss falls at every
step stays on; F252's entry re-reads the bound first and drops any grid
step above it.
Learning question (P2-A10): trained until the loss stops falling, does
the shape-free model exceed F106's circuit? Yes: the circuit's shape
limited the QNN, and a shape-free simulated lane stays open. No: the 8
encoded features are the limit, and quantum-classifier lanes on them
close.
**Why it matters.** F224 stands as unsettled. The card is the cheapest
way to settle it, and its "no" closes a family of lanes.
**Kind per option.**
- Option 1: Prevention (settles the question, so no later lane is built
  on an undertrained result).
- Option 2: Workaround (a longer fixed run, without the larger steps,
  may still stop short).
- Option 3: none; F224's reading stands as unsettled.
**Cost per option.** Zero metered seconds in all.
- Option 1: F252 about 60 card minutes [no-history], priority 36,
  Sprint 38. Run time: about 3 minutes per seed at 60 steps (F224), so
  up to about 30 minutes per seed at 600 steps, about 2.5 hours for 5
  seeds in series, or about 35 minutes run in parallel (best guess,
  linear in steps). 1 file now.
- Option 2: F252 with 200 steps fixed and F224's grid, about 45 card
  minutes, about 50 minutes of run time in series (best guess); 1 file
  now.
- Option 3: 0 minutes.
**Recommendation: 1.** The stopping rule ends the run when it has
learned what it can, and the larger steps test the one setting F224's
grid could not reach.
**Options.**

1. Card F252: F224 part 1, encoding A, seeds 42-46, step grid (10, 3, 1, 0.3), stop at a loss fall under 1e-4 over 20 steps or at 600 steps, zero metered, priority 36, Sprint 38.
2. Card F252: F224 part 1, encoding A, seeds 42-46, 200 steps fixed, F224's step grid, zero metered, priority 36, Sprint 38.
3. No card; F224's reading stands as unsettled.

**Answer (team lead, 2026-12-15): option 1** ("1"). F252 carded at
priority 36, Sprint 38.

## D18. Is a comparison against the best published results carded, under their own protocols?
Asked 2026-12-15 at Sprint 37 Manual Validation, from the team lead's
note on D16: "Do we have anything that beats the best classical
predictions outside of our work?"
**What.** The answer is no, or not shown. No lane of ours, quantum,
simulated or quantum-inspired, beats our own tuned gradient-boosting
models, so none beats a published best. Our classical models are near
the published results, but no comparison was made under the same
protocol, so "beats" cannot be read either way:
- ULB, our best: CatBoost, mean test AUPRC 0.8329 (10 seeds,
  `docs/phase2/algorithms/ULB_COMPARISON.md`).
- ULB, published clean protocols: 0.776 to 0.782 (AutoXGB, protocol
  partly undocumented; `docs/research-ulb-baseline-protocols.md`, research
  dated 2026-09-03). Ours is higher, but on a different split (Inferred).
- ULB, TrueLoop's tuned XGBoost: 0.8937 (`docs/PLAN.md`). Higher than
  ours; its protocol is not recorded here.
- ULB, the published CVQBoost-KNN 0.8108: our replication under its own
  protocol reached 0.760 (`docs/phase2/F111_LOKE_PROTOCOL.md`).
- IEEE-CIS, published: LightGBM 0.6480, best fusion 0.6699, on a
  stratified random 60/20/20 split
  (`docs/research-baselines-best-practices.md`). Ours: LightGBM 0.5785 on
  a temporal split (month 4). Not comparable: a random split is easier.
- oilgas_gasturbine and telecom_churn: no published result was checked.
- EvidenceBasedDB holds no published ULB or IEEE-CIS AUPRC newer than
  this project's own research (searched 2026-12-15). The published
  figures above are from September 2026 research and were not re-checked
  for newer results.
The card proposed is F253. Part (a): a fresh primary-source search for
the best leakage-free published AUPRC on ULB and IEEE-CIS, each result
recorded with its protocol (split, duplicates, metric method, tuning).
Part (b): for each result whose protocol is documented (at least the
IEEE-CIS 60/20/20 stratified study), our best classical lane and our
best quantum-inspired lane (the CVQBoost proxy) are run under that
protocol, seeds 42-51, with outcome blocks. Part (c): one reference page,
`docs/phase2/EXTERNAL_BEST.md`, that every later result compares against.
Learning question (P2-A10): under the published protocol, does any lane
of ours beat the published best? Yes: a prediction gain, labeled with
its lane (classical or quantum-inspired). No: the published best is the
bar every later lane must clear, now measured.
**Why it matters.** The team lead's goal is better predictions than the
best known result outside this project. Without a matched comparison, no
result of ours can be said to beat it or not, and each later claim
repeats this round of caveats.
**Kind per option.**
- Option 1: Prevention (every later "beats the published best" claim is
  measured against one recorded bar).
- Option 2: Workaround (the bar is recorded, but no lane of ours is run
  under it, so the comparison stays across protocols).
- Option 3: none.
**Cost per option.** Zero metered seconds in all.
- Option 1: F253 about 150 card minutes [no-history], priority 28,
  Sprint 38; run time inside retrospective i1's cap rule; 1 file now
  (the master plan).
- Option 2: F253 parts (a) and (c) only, about 45 card minutes
  [no-history], priority 28, Sprint 38; 1 file now.
- Option 3: 0 minutes.
**Recommendation: 1.** It is the only option that can answer the team
lead's question with a yes or a no; option 2 records the bar but leaves
every comparison across protocols.
**Options.**

1. Card F253: a fresh search for the best published leakage-free AUPRC on ULB and IEEE-CIS, our best classical lane and the CVQBoost proxy run under each documented published protocol (seeds 42-51, outcome blocks), and the reference page `docs/phase2/EXTERNAL_BEST.md`; zero metered, priority 28, Sprint 38.
2. Card F253 with the search and the reference page only, no runs; zero metered, priority 28, Sprint 38.
3. No card.

**Answer (team lead, 2026-12-17): 1** ("D18. ... 1"). F253 carded in
`docs/ALL_SPRINTS_MASTER_PLAN.md` as option 1 states.
