# Sprint 38 Decisions

Every decision is written here in full before it is asked (CLAUDE.md,
"Things Claude Should NOT Do", first entry).

## D1. Which cards make up Sprint 38?
Asked 2026-12-26 at backlog refinement Pass 2 (Phase 8.4).
**What.** Sprint 38's scope, from the 2026-12-26 slate. Every open card
is ranked by what it can teach against its cost (Sprint 36 D2 option 2,
P2-A10). The team lead's earlier answers aim ten cards at Sprint 38:
F255 (i7 option d), F253 (D18), F250 (D16), F252 (D17), F246 and F249
(D7), F193 (Sprint 37 D3), F116 and F117's simulator part (Sprint 37
D4), and F232 (Sprint 35 i10). The learning-document update is a
standing timed task of every sprint. The F146 update is due: Sprint 37's
five device blocks changed facts in `docs/phase2/DIRAC_UNDERSTANDINGS.md`
(the device reproduced the exact solve on every lane; F143 built 969
variables, not 987; F221 found the 200:1 resolution model unsupported
for the continuous mode), and the document was last updated 2026-10-22.
Card estimates, `[no-history]` unless marked: F255 120, F253 150, F250
120, F252 60, F246 150, F249 45, F193 240 `[extrapolated]`, F116 180,
F117 (simulator part) 240, F232 150, the F146 update 30, the learning
documents 45. Calibration (`docs/VELOCITY_LOG.md`): Sprint 37's tasks
with no device block ran at 342 of 1,365 estimated minutes (0.25);
Sprint 36's tasks at 0.65. The sprint target is 1-2 hours including
testing. F205 is asked separately as D2.
**Why it matters.**
- F253 measures the goal itself: whether any lane of ours beats the best
  published result under that result's own protocol. Until it runs,
  "better than the published best" cannot be read either way.
- F246 measures the other external bar: a tabular foundation model
  (TFM) with no tuning. F239's article argues it, not XGBoost, is now
  the classical bar. F246 and F253 together say what a quantum claim
  must beat.
- F250 decides whether the selection form leaves a certified gap a
  device could close. It is the only open card that can justify more
  device time on Experiment 3.
- F255 stops a stopped proof run from leaving a vacuous guard in the
  tracked tree (once, 2026-12-15). Every later sprint that runs proofs
  depends on it.
- F252 closes F224's open question (undertrained) in about 60 minutes.
- F193, F116, F117 and F232 are learning runs with no dependency on the
  cards above. Leaving them one sprint costs nothing they depend on.
**Kind per option.**
- Option 1: planned work with prevention (F255) and the goal's
  measurement (F253, F250).
- Option 2: option 1, plus both external bars (F246, F249), F224's
  open question (F252) and the F146 update.
- Option 3: every card the team lead aimed at Sprint 38.
**Cost per option.** Zero metered seconds in every option. Calibrated
at 0.25 (Sprint 37); at Sprint 36's 0.65 each figure is about 2.6
times larger.
- Option 1: F255, F253, F250 and the learning documents: 435 card
  minutes, about 110 calibrated, about 1.8 hours; about 12 files.
- Option 2: option 1, plus F246, F249, F252 and the F146 update: 720
  card minutes, about 180 calibrated, about 3 hours; about 22 files.
- Option 3: option 2, plus F193, F116, F117 (simulator part) and F232:
  1,530 card minutes, about 385 calibrated, about 6.4 hours; about 40
  files.
**Recommendation: 2.** It measures both external bars the goal is set
against (F253, the published best; F246, a modern TFM) and runs F250,
the one card that can justify more device time, with F255's protection
in place first. It is over the 1-2 hour target, at about 3 hours;
option 1 is the option inside the target and keeps F255, F253 and F250.
Option 3 is about three to six times the target.
**Options.**

1. F255 first, then F253, F250 and the learning-document update. F246,
   F249, F252, F193, F116, F117 (simulator part), F232 and the F146
   update move to Sprint 39.
2. F255 first, then F253, F246, F249, F250, F252, the F146 update and
   the learning-document update. F193, F116, F117 (simulator part) and
   F232 move to Sprint 39.
3. F255 first, then F253, F246, F249, F250, F252, F193, F116, F117
   (simulator part), F232, the F146 update and the learning-document
   update.

**Answer (team lead, 2026-12-27), none of the three options; the scope
as written:** "Sprint 38 Scope should include the below items": F246
(priority 14), F249 (16), F253 (12), F255 (10), F250 (18), F252 (20),
F193 (22) and F116 (24). And: "Can we add a backlog item for this
sprint to match what was done here": QCi's QBoost-against-XGBoost fraud
document (EvidenceBasedDB `qci-fraud-*`). Carded as F256 for this
sprint. Not selected, and so out of Sprint 38 (defined-scope rule):
F117's simulator part, F232 and the F146 update. The learning-document
update stays, as a standing step of every sprint.

## D2. Is F205 run in Sprint 38?
Asked 2026-12-26 at backlog refinement Pass 2 (Phase 8.4), from F205's
card: "its sprint and priority are set at refinement".
**What.** F205 fits the IEEE-CIS proxy lane's pool (833 learners) on
Dirac-3S, seeds 42-51, and scores month 4. It was not run in Sprint 37
(D9 option 2); its dry run passed
(`experiments/phase2/results/f205_device_dry_run.json`). Its learning
question was whether the device reproduces the proxy's segment S
ranking. Since then: F238 closed routing S to the proxy (S's edge does
not hold on months 5 and 6), and the device reproduced the exact solve
on every lane run in Sprint 37 (F204 on ULB at 833 learners, device
minus exact AUPRC -0.00013; F206 on four SPECTRA datasets; F208; F161).
So the predicted answer is that the device reproduces the proxy here
too.
**Why it matters.**
- Running it gives a fifth confirmation, on IEEE-CIS, that the device
  matches the exact solve. It cannot show a quantum gain on a convex
  problem (F218, F240).
- Keeping the seconds leaves the balance for a block that F250 might
  justify, where a certified gap would make a device run informative.
- Closing it ends a card the team lead asked to run as an experiment
  (Sprint 37 D1: "need to run as an experiment").
**Kind per option.**
- Option 1: planned work (an experiment run for learning, P2-A10).
- Option 2: deferral; the card waits for F250's result.
- Option 3: closure; the card's question is treated as answered by the
  other lanes.
**Cost per option.**
- Option 1: about 90 active minutes and 310-340 metered seconds (10
  calls at F204's measured 31-34 s per call at 833 variables), its
  block shown for approval first (Criterion H). The balance read 6,362
  s on 2026-12-14. About 3 files.
- Option 2: 0 minutes now; priority 50.
- Option 3: about 5 minutes (the card closed in the master plan, with
  the reason).
**Recommendation: 2.** Its learning value is low now, because S is
closed and four lanes already show the device equals the exact solve.
But the team lead asked for it as an experiment, and F250's result
says whether device seconds have a better use. Decide after F250.
**Options.**

1. F205 in Sprint 38 at priority 30, after D1's cards; its block (10
   calls, 310-340 metered s) shown for approval first.
2. F205 stays open at priority 50, not in Sprint 38; asked again at the
   Sprint 39 refinement with F250's result.
3. F205 closed: its question is answered by F238 and the Sprint 37
   device lanes; no device seconds spent.

**Answer (team lead, 2026-12-27): option 3** ("d2. 3"). F205 is closed
with that reason. F157's index closes with it: F205 was its last open
part.

## D3. Does F199 (the PoC report skeleton) stay in the backlog?
Asked 2026-12-26 at backlog refinement Pass 2 (Phase 8.4), from the
stale-item review (F199 was carded 2026-11-16, four sprints ago).
**What.** F199 drafts `docs/phase2/POC_REPORT_DRAFT.md`, one section per
commitment in the filed proposal, for the PoC report (stage 3 of
`docs/phase2/PHASE2_POC_PLAN_DRAFT.md`, submitted for Review and Close
from 1 March 2027). It depends on "which documents are submitted"
(Sprint 33 D1). On 2026-11-29 the team lead reported that the project
was not accepted into Phase 2. Not known: whether any PoC report will
be submitted anywhere.
**Why it matters.**
- If no report is submitted, the card is 60 minutes that serve no
  reader, and it stays in every slate as noise.
- If a report is still wanted (for the project's own record or another
  venue), the skeleton shows its gaps before the runs, which is what
  the card was for.
**Kind per option.**
- Option 1: planned work, unchanged.
- Option 2: deferral until a reader is known.
- Option 3: closure.
**Cost per option.**
- Option 1: 60 card minutes when selected; priority 120.
- Option 2: 0 minutes; HOLD with the reason "no submission known".
- Option 3: about 5 minutes (the card closed in the master plan, with
  the reason).
**Recommendation: 2.** Its dependency is not met and may never be. HOLD
keeps the card's design without ranking it among live work, and it
returns when a reader is named.
**Options.**

1. F199 stays open at priority 120.
2. F199 moves to HOLD (no submission known); it returns when the team
   lead names a reader for the report.
3. F199 closed.

**Answer (team lead, 2026-12-27): option 2** ("d3. 2"). F199 moves to
HOLD (no submission known).

## D4. Is F256's optional Dirac-3S block run?
Written 2026-12-30 in Phase 4, after F256's proxy run finished
(`docs/phase2/F256_QCI_NOTE.md`). Asked at the Manual Validation
handover, as late as possible (Criterion H; the team lead's
2026-12-27 instruction to ask questions late).
**What.** F256's card names an optional block: 10 Dirac-3S calls, one
per seed (42-51), on reading (a)'s best pool, re-quoted from its
variable count and shown for approval. The best pool on reading (a)
is the logistic-regression pool, 435 variables. The proxy run already
answers the card's question: QBoost is below XGBoost in ROC-AUC on
every pool, both readings, both test sets (18 of 18 intervals below 0),
and XGBoost (0.976) is far above the note's 0.87.
**Why it matters.**
- Running it tests whether the device reproduces the exact solve at
  435 variables on ULB. F204 already showed that on ULB at 833
  variables (device minus exact AUPRC -0.00013), and F206 and F208
  showed it on other lanes. The proxy solves the same QUBO exactly, so
  the device reaches the same objective at best; it cannot turn
  "below" into a tie except by chance.
- Declining keeps the seconds for a block with a learning question the
  proxy cannot answer. The card is complete either way (its card text:
  "Declining the block leaves the card complete").
**Kind per option.**
- Option 1: planned work (a device confirmation run for learning,
  P2-A10).
- Option 2: closure of the optional part; the card's question is
  answered by the proxy.
**Cost per option.**
- Option 1: 10 calls; `f218_device.price(435)` gives 17.7 s expected
  and 26.5 s high per call, so 177 s expected, 265 s high, and a cap of
  300 metered seconds (F204 measured 31-34 s per call at 833 variables,
  where the same price gives 31.1 s expected). About 30 active minutes
  and 2 files (a device module run through `device_store.py`, and the
  result document). The balance read 6,362 s on 2026-12-14; it is
  re-read before the first call.
- Option 2: 0 metered seconds; about 2 minutes (a line in
  `docs/phase2/F256_QCI_NOTE.md`).
**Recommendation: 2.** The device cannot change the verdict by design,
and four earlier device lanes already show it equals the exact solve.
The seconds have more value on a question the proxy cannot answer.
**Options.**

1. Run the block: 10 Dirac-3S calls on reading (a)'s logistic pool
   (435 variables), seeds 42-51, cap 300 metered seconds, the balance
   read before and after.
2. Do not run the block; F256 closes on the proxy result.

**Answer (team lead, 2026-12-30): option 1** ("d4. 1"). The block is
approved under Criterion H as option 1 states it: 10 Dirac-3S calls on
reading (a)'s logistic pool (435 variables), seeds 42-51, cap 300
metered seconds, the balance read before and after.

## D5. Is F116's free qBraid simulator job sent with a renewed key?
Written 2026-12-30 in Phase 4, after F116's first full run stopped at
its qBraid step. Asked at the Manual Validation handover, as late as
possible.
**What.** P2-A38 sends seed 42's ON and OFF circuits as 1,024-shot jobs
to qBraid's free `mimiq-sv` simulator (zero credits, checked before and
after). It reports that lane and does not require it. On 2026-12-30
qBraid answered that the repository's API key is inactive (HTTP 401),
before any job existed. F116 now records "not sent: qBraid refused the
key" for that lane (supplement to P2-A38). Only the team lead can renew
the key, in the gitignored `.env`; Claude never prints or stores it.
**Why it matters.**
- Sending it adds a third simulator's sampled counts to the two exact
  simulators and Aer's counts. All three local checks are already
  required, so the cloud lane adds a check of qBraid's service, not of
  the circuit.
- Any later card that uses qBraid (F244's suite) needs a live key; an
  inactive key found during a later sprint costs a rerun there too.
**Kind per option.**
- Option 1: Prevention (the key works again for this and later cards).
- Option 2: Workaround (this sprint's result stands without the lane;
  the key stays inactive).
**Cost per option.**
- Option 1: the team lead's key renewal (a few minutes in qBraid's
  account page and `.env`); then about 10 minutes for Claude: a
  `--suite-only` mode in `f116_entangle.py` that reads seed 42's saved
  ON and OFF parameters, sends the two jobs (zero credits), and adds the
  counts to the result with a dated note; 2 files. Zero metered
  seconds.
- Option 2: 0 minutes; F116's result records the lane as not sent.
**Recommendation: 2.** The lane is report-only, and the three required
local checks already test the circuits. Renewing the key is worth
doing before the next qBraid card, which can be noted on that card.
**Options.**

1. The team lead renews the qBraid key in `.env`; Claude adds
   `--suite-only` to `f116_entangle.py` and sends seed 42's two
   `mimiq-sv` jobs (1,024 shots each, zero credits).
2. The lane stays "not sent" for Sprint 38; the next card that uses
   qBraid lists a key check as its first step.

## D6. Are the four unsent seeds of F256's Dirac-3S block run?
Written 2026-12-30 in Phase 4, after D4's block stopped at its cap.
**What.** D4 approved ten calls and 300 metered seconds. Its quote was
too low: `f218_device.price(435)` gave 17.7 s expected and 26.5 s high
per call, and the six calls sent cost 39 to 52 s (264 s in all). The
block stopped before the seventh call would have passed the cap. Seeds
44, 49, 50 and 51 are unsent. Seed 44 also has a stored intent, written
as the runner was stopped; the vendor's file list shows no upload for it
and the balance did not move, so nothing was sent, but the store refuses
it until the team lead re-approves it. The balance read 6,098 s after the block; it is
re-read before any call.
**Why it matters.**
- The six seeds already answer the block's question: the device equals
  the exact solve (largest weight gap 5.0e-5) and is below XGBoost on
  both test sets, though the note-protocol interval only just clears 0
  (-0.024 to -0.0004).
- Four more seeds would complete the ten the supplement names and
  narrow that interval. Because the device equals the proxy, the proxy's
  ten seeds already show what they would give (-0.010, -0.018 to
  -0.003).
**Kind per option.**
- Option 1: planned work, completing an approved block.
- Option 2: closure with the seeds run, n stated.
**Cost per option.**
- Option 1: 4 calls, about 176 s expected (44 s each), up to 229 s at
  57.2 s each; the block's cap rises from 300 to 500 metered seconds in
  all. About 10 minutes and 3 files (the card's cap, seed 44's intent
  moved to a dated name, the result document).
- Option 2: 0 metered seconds; about 5 minutes (the result closed as
  stopped at its cap).
**Recommendation: 2.** The question is answered, and the device has now
matched the exact solve on every convex lane tried, so four more seeds
would repeat a known result.
**Options.**

1. Send seeds 44, 49, 50 and 51 (4 calls), with the block's cap raised
   to 500 metered seconds in all.
2. Close the block at six seeds and 264 metered seconds.

## D7. Does F252's result close the quantum-classifier lanes on the 8 encoded features?
Written 2026-12-30 in Phase 5, after the document review found that
F252's page declined its entry's closing branch without saying the
choice was made after the result. To be asked at the Manual Validation
handover.
**What.** P2-A36 trains F224's shape-free model until its loss stops
falling or 600 steps, then reads mean test AUPRC against F106's circuit
(0.175). "No" closes the quantum-classifier lanes on the 8 encoded
IEEE-CIS features. The mean is 0.138, one seed of five is above 0.175,
and four seeds stopped at 600 steps with the loss still falling. Read
literally, that is "No". The page keeps the lanes open, because the
question was about a trained-out model; that was Claude's choice after
seeing the result.
**Why it matters.**
- Closing follows the rule as written before the run, which is what a
  preregistered rule is for. It ends work on a lane whose best circuit
  (0.175) is far below LightGBM (0.5785).
- Keeping it open costs a longer run whose likely best outcome is
  matching that circuit.
**Kind per option.**
- Option 1: Prevention (the written rule decides, so a result cannot
  move its own bar).
- Option 2: planned work (the question answered as it was meant).
**Cost per option.**
- Option 1: about 10 minutes and 2 files (the page and a dated note in
  the amendments); the follow-up card is not written.
- Option 2: about 5 minutes now (the card), then up to 60 minutes per
  seed for four seeds when it is selected, zero metered.
**Recommendation: 1.** The rule was fixed before the run and its literal
answer is clear. The score rose slowly (0.128 at step 200, 0.138 at the
stop), and the circuit it is chasing is itself far below LightGBM.
**Options.**

1. Apply P2-A36 as written: the lanes close, and no follow-up card is
   written.
2. Keep the lanes open: a backlog card continues the four unconverged
   seeds to 3,000 steps under the same plateau rule.
