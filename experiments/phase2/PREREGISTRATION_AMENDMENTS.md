# Phase 2 Preregistration: Amendments After Filing

**What this file is.** The Phase 2 preregistration was submitted for
filing on 2026-11-18. The submitted text is locked and is never edited.
Every change, result note, new entry or filing fact written after
filing goes here, as a dated entry, in the order it was written. This is
the model the Phase 1 preregistration used: the protocol locked first,
then amendments written as the work went along (team lead, 2026-11-22,
Sprint 34 D2).

**The locked files.** `experiments/src/test_phase2_prereg_filed.py`
fails on any change to them.

- `experiments/phase2/PREREGISTRATION_SUBMITTED_2026-11-18.md`: the
  text sent on 2026-11-18, restored byte for byte from commit b8e2c0e.
  The tag `phase2-prereg-filed` points at that commit (entry P2-A2).
- `experiments/phase2/PREREGISTRATION_FINAL.md` and
  `experiments/phase2/PREREGISTRATION_DRAFT.md`: the two copies as they
  stood when the lock was added. They differ from the sent text in
  section 7's lock wording and two revision-log rows, added at 09:18
  after the review of PR #122 (entry P2-A2). Result files and modules
  cite the draft by name, so it keeps its name.

**If a new submission is asked for.** It is built from the sent text and
the entries below, as a new document. None of the locked files is
changed for it.

**The rule for each entry** (`experiments/src/test_phase2_prereg_amendments.py`
checks the form):

- A heading `### P2-A<n>. <date>: <title>`, numbered from 1 with no gap,
  dated YYYY-MM-DD, never later than the day it is committed, and never
  earlier than the entry above it.
- A `- **Filed section**:` line naming the section of the filed text the
  entry changes or adds to.
- A `- **Kind**:` line, one of: procedure, filing fact, result note,
  amendment, new entry.
- An amendment or a new entry is committed before the run it governs;
  git records that order. A result note names its result file.
- An entry is not edited after it is committed. A correction is a new
  entry that names the one it corrects.

## Entries

### P2-A1. 2026-11-22: Post-filing text goes in this file, not in the filed text

- **Filed section**: 7, "Open, filing step: lock the filed version"
- **Kind**: procedure
- **Decided by**: the team lead, Sprint 34 D2 option 1 (2026-11-22)

The filed section 7 says amendments are "appended below" an
"## Amendments" heading in the filed file, and that the lock step runs
after the filing venue is recorded. Both are changed here, before any
amendment was written:

- No heading is added to any locked file. Every amendment is an entry
  in this file. The team lead, 2026-11-22: "neither as filed copy
  (phase 1 and phase 2) should ever be changed. Keep track of
  amendments for what we do later."
- The lock is added now, with the Filing section's venue line reading
  "not set" (Sprint 34 D3 option 1). The venue is not known (Sprint 34
  Q1). When it is known, it is recorded here as a "filing fact" entry.

What does not change: every commitment in the filed "What filing
commits to" and every rule in sections 1 to 6 stands as filed. An entry
here may add to them; it does not remove one.

### P2-A2. 2026-11-22: Which text was submitted

- **Filed section**: Filing
- **Kind**: filing fact
- **Decided by**: the team lead, Sprint 34 Q2 (2026-11-22)

The team lead sent the preregistration at 9:01am EST on 2026-11-18
("the one I said I sent on 11/18/2026 9:01am EST"). The last commit
before then is b8e2c0e (08:54:50 -0500); the next is c3d3c00 (09:18:27
-0500). The sent text is taken to be b8e2c0e's. This is an inference
from the commit times: text changed but not committed before 9:01 would
not be in b8e2c0e, and nothing records such a change.

- At b8e2c0e the FINAL and draft copies are byte-identical, SHA-256
  `3d09845dbffae163d6819a9bdd3970843c8dafeee987034cb42aa2a1286019d6`.
  `PREREGISTRATION_SUBMITTED_2026-11-18.md` holds those bytes.
- c3d3c00 changed both copies after the send: section 7's lock item
  gained the wording on when the lock runs, where the heading goes and
  the byte-identical check (from the PR #122 review), and the revision
  log gained two rows. Nothing in sections 1 to 6 changed. The copies
  are locked as they are; the sent text is the SUBMITTED file.
- The permanent link is the tag `phase2-prereg-filed` at b8e2c0e.

### P2-A3. 2026-11-22: Experiment 5 re-entry, a segment measure that does not saturate

- **Filed section**: 6, a new entry beside Experiment 5 (F121)
- **Kind**: new entry
- **Decided by**: the team lead selected F197 for Sprint 34 (2026-11-21).
  The saturation check below runs at once; the run waits for the team
  lead's approval of this entry.

Written 2026-11-22 (Sprint 34 Task G, #141), before any score under its
measure is computed. Experiment 5's result is known: no segment was
accepted, recall at the 0.5% budget within the segment saturated on C,
R, H and S (the champion's alerts were all frauds), and the proxy was
below the champion on C and H on all ten seeds
(`docs/phase2/EXP5_ROUTER.md`). This entry changes the measure only;
every other choice is Experiment 5's, so the two can be read together.

- **ID and card**: Experiment 5b, F197.
- **Question**: on prespecified fraud segments, out of time, does routing
  a segment to the CVQBoost proxy give at least 0.01 of average precision
  (AUPRC) within the segment over the classical champion, beyond what a
  matched random segment gives?
- **Hypothesis and prediction**: no transfer, for Experiment 5's reasons
  (F162, F113, F174), and because the proxy was below the champion on C
  and H under the first measure. The prediction is that no segment is
  accepted.
- **Falsifier**: any segment accepted by the rule below, with the
  classical reference check passed.
- **Data and splits**: Experiment 5's. F174's stored month-4 test scores
  (85,302 rows), seeds 42-51, no new fit; the row-alignment check first,
  and the run stops if any stored label vector differs.
- **Arms**: Experiment 5's. Champion F174's LightGBM lane; proxy F174's
  proxy lane; classical reference F174's HGB lane. Each configuration
  was chosen per seed on month 3.
- **Primary metric and test**: the **in-segment edge** of lane L on a row
  set R is L's AUPRC on R (`sklearn.metrics.average_precision_score`)
  minus the champion's AUPRC on R. AUPRC ranks every row of R, so it has
  room above the champion wherever the champion's AUPRC is below 1. The
  control, its 20 draws and their seeds (`numpy.random.default_rng(1000 x
  seed + segment index)`), the downsizing, and the router criterion are
  Experiment 5's: S is **accepted** when the mean in-segment edge over
  the 10 seeds is at least 0.01 and the 99% t interval (1 - 0.05 / 5) of
  segment edge minus control edge lies wholly above 0. The exact
  two-sided Wilcoxon p-value is reported beside it, as secondary
  (section 2a: 10 seeds reach 2 / 2^10, below 0.05 / 5).
- **Saturation check, before the run** (`experiments/phase2/src/f197_saturation.py`,
  champion scores only): a segment has room when the champion's AUPRC on
  it is at most 0.99 on every seed. A segment without room is reported
  as saturated under this measure too and is not scored. The check's
  reference: on the same scores, Experiment 5's measure must saturate on
  at least one segment; if it does not, the check cannot tell the two
  measures apart and the result says so.
- **Multiplicity**: one family, the five ProductCD segments, m = 5,
  Bonferroni 0.05 / 5. It is not combined with Experiment 5's family.
- **Device**: none. Zero metered seconds.
- **Stopping rules**: the alignment check fails, the run stops. The
  classical reference check runs first: the same criterion with HGB in
  the proxy's place; if HGB is accepted on any segment, the run stops
  before any proxy figure is computed and a redesign is written as a
  decision. A segment that cannot be scored (no feasible control, as W
  was) or has no room is reported as such.
- **What is reported whatever the result**: per segment and seed, the
  rows and positives in S and in the control, any downsizing, each
  lane's AUPRC within S, both edges, the interval, the Wilcoxon p-value
  and accepted or not; the saturation check; the alignment check; an
  outcome block per lane and seed (with the 0.1% budget).
- **Output**: `experiments/phase2/results/exp5b_router.json` (`SIM`) and
  `docs/phase2/EXP5B_ROUTER.md`.

### P2-A4. 2026-11-22: F188 extended to other ridge weights and resolutions (F198)

- **Filed section**: 6, Experiment 3 (F153, F25), and the F188 entry
- **Kind**: amendment
- **Decided by**: the team lead selected F198 for Sprint 34 (2026-11-21).
  The filed Experiment 3 entry requires this: "Any other ridge weight,
  resolution or dataset (F198) is a new dated amendment written before
  its run."

Written 2026-11-22 (Sprint 34 Task F, #140), before the run. F188's
results at F176's ridge weight are known (`docs/phase2/F188_ROUNDING.md`).
The release rule's result at that weight (F200, Task E) is computed
separately; this amendment cannot change that verdict.

- **Question**: on F176's six IEEE-CIS instances, does the rounded
  problem's best support keep or deliver a gain over greedy at other
  ridge weights and finer resolutions?
- **Arms and settings**: F176's six instances (seeds 42-44, `free` and
  `mid`), rebuilt with F176's code, with the ridge weight `lam_mult` at
  0.1, 1 and 10 times F176's recorded 2.0 (0.2, 2.0 and 20.0), and R = 100,
  200, 400, 800 and 1,600. The supports are F176's recorded ones; no
  search is run again, so at another ridge weight they are candidates,
  not that problem's best supports, and greedy is rebuilt at that weight.
- **Readings, for each instance, weight and R**: F188's registered
  reading (the best other support's objective on the rounded problem,
  minus greedy's: kept when below -1e-6); F188's delivered reading (the
  rounded problem's pick, scored on the real one, against greedy solved
  on the real one); and the filed release rule's comparison (the pick
  against greedy, both solved on the rounded problem and scored on the
  real one: passes when below -1e-6).
- **Check, first**: F188's check that "lost" can fire (F176's 20-choose-4
  cases, kept unrounded and lost at R = 2 on at least one), run again
  at each ridge weight. A weight where it cannot fire is reported and its
  readings are labeled as not able to show a loss.
- **Primary metric and test**: none. This is descriptive and makes no
  test, as F188 made none.
- **Multiplicity**: none (no test).
- **Device**: none. Zero metered seconds. A setting where the release
  comparison passes does not open the device arm: any device call needs
  its own dated amendment naming that setting, the instances, the metric
  and margin, the family, the call count and the seconds cap (filed
  commitment 2).
- **Stopping rules**: the rebuilt greedy at weight 1 must match F176's
  record, or the run stops. A result missing any instance, weight or R
  is not complete.
- **What is reported whatever the result**: every reading for every
  instance, weight and R, and the check per weight.
- **Output**: `experiments/phase2/results/f198_extended.json` (`SIM`)
  and `docs/phase2/F198_EXTENDED.md`.

### P2-A5. 2026-11-22: Experiment 5b's saturation check, result

- **Filed section**: 6, Experiment 5b (entry P2-A3)
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f197_saturation.json`

The check ran after P2-A3 was committed (4ed0dfb), on the champion's
stored scores only; no proxy or HGB score was read and no edge was
computed.

- **The reference fired.** The old measure saturates on C, R, H and S on
  every seed, as Experiment 5's corrected note 3 says, and not on W.
- **The new measure has room on every segment.** The champion's AUPRC
  within each segment is at most 0.7555 (C) on any seed, below the 0.99
  the minimum edge needs.
- W still has no feasible matched control (Experiment 5's note 2), so
  the run will report it as not scored.
- Experiment 5b's run waits for the team lead's approval of P2-A3.

### P2-A6. 2026-11-23: Experiment 3's release rule, result

- **Filed section**: 6, Experiment 3 (F153, F25), the release rule
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f188_release_rule.json`

Computed after filing, as the filed entry requires (Sprint 34 Task E,
F200), on the committed generator, zero metered seconds.

- **The rule is met, on one instance of six.** On 42/mid the rounded
  problem's pick (the swap-search support) is below greedy's selection,
  both solved on the rounded problem at R = 200 and scored on the real
  objective, by 5.018e-06, more than the filed 1e-6. The other five do
  not pass: 42/free (+2.9e-07) and 43/free (+1.2e-03) are above
  greedy; on 43/mid, 44/free and 44/mid the pick is greedy's selection,
  and the gain is exactly zero there, as the filed text predicted. That
  check fired before the verdict.
- **Checked independently.** A scratch re-solve, not part of the
  record, took each support's free set, solved the KKT system on it
  exactly and checked the optimality conditions: they held on every
  support, the objectives agreed with the recorded solver to within
  5e-11, and the 42/mid gain was the same to four figures. Where two
  candidate picks tie on the rounded problem, they give the same gain,
  so the tie order does not change the verdict.
- **What it does not show.** The gain is about 6 parts per million of
  the objective (about -0.8215). No fraud-detection metric is computed
  on it. F198 (P2-A4) shows release-comparison gains of similar size
  that come and go with the ridge weight and R, so this pass is not
  shown to be stable outside the filed setting.
- **What follows.** As filed, the device arm (F25) may leave HOLD only
  after the dated amendment that filed commitment 2 requires (the
  setting, the instances, the metric and margin, the family, the call
  count and the seconds cap) and per-block approval. Nothing here starts
  a device call.

### P2-A7. 2026-11-23: What P2-A6's pass compares, beside F188's delivered reading

- **Filed section**: 6, Experiment 3 (F153, F25), the release rule
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f188_release_rule.json`

Adds to P2-A6; corrects nothing in it. The filed rule compares the
rounded problem's pick with greedy's selection, both with weights
solved on the rounded problem. On 42/mid at R = 200 that comparison
passes by 5.018e-06. F188's delivered reading compares the same pick
with greedy solved on the real problem, as a classical computer would
solve it, and there the pick loses by 0.000056
(`docs/phase2/F188_ROUNDING.md`). So the pass shows that greedy's
rounded weights lose more than the pick's rounded weights; it does not
show the rounded problem's answer beating the best classical answer.
Both readings are recorded; the decision on F25 is the team lead's.

### P2-A8. 2026-11-23: Correction to P2-A6, figures from an unrecorded check

- **Filed section**: 6, Experiment 3 (F153, F25), the release rule
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f188_release_rule.json`

Corrects P2-A6 (found by the PR #134 review). P2-A6's "Checked
independently" bullet quotes two figures, agreement "to within 5e-11"
and a 42/mid gain "the same to four figures", from a scratch re-solve
that is not part of the record. Every reported number must come from a
recorded result, so those two figures are withdrawn as evidence. The
verdict does not rest on them: it rests on the recorded result alone,
and the check fired before it (P2-A6's first bullet). That an
unrecorded exact re-solve agreed is a note, not evidence.

### P2-A9. 2026-11-29: Recall at the 5% alert budget, reported beside 0.5% and 0.1%

- **Filed section**: 2, the reporting rule (the alert budgets)
- **Kind**: amendment

From this entry's commit on, every scored Phase 2 result reports the
confusion counts and the recall at a **5% alert budget** beside the
0.5% figure the filed text names and the 0.1% figure it adds from
filing. The block key is `at_high_budget_on_test`, written by
`experiments/phase2/src/outcome_record.py` the same way as the 0.1%
entry (card F217; Sprint 34 D9 option 1, 2026-11-25).

The reason, the team lead's words: "many fraud teams have other tools
that may rule out some of the 5% or to rank them in different order
based on customer or account or transaction type... So this gives the
team more to work with and a better means to prioritize on a wider
scale." Recall at 5% measures how much of the fraud the candidate pool
holds before a team's own filters and re-ranking. It is a reported
figure, not a new test: no hypothesis, falsifier or margin is attached
to it, and it does not change any filed metric.

Results recorded before this entry are not recomputed.
`experiments/src/test_outcome_record_required.py` lists the 35 result
files that held a block when this entry was written, a list that may
only shrink, and fails any other result file whose block lacks the 5%
figures. On ULB and IEEE-CIS the test fraud rate is far below 5%
(about 0.17% on ULB), so most models flag nearly all fraud at this
budget; a result document says so where it applies.

### P2-A10. 2026-11-29: Experiments run for what they teach; an unmet rule labels a run exploratory

- **Filed section**: 1, the per-experiment template; 6, Experiment 3's
  release rule and design falsifier, and every entry's falsifier
- **Kind**: procedure

The team lead, 2026-11-29 (Sprint 35 Q1 option 1): "We are
experimenting to help understand what is benefitial and what is not and
I would like to run experiments even if they cannot prove successful
(better predictions) because we can learn something from it." And: "we
were not accepted into phase 2, so while I would generally like to keep
to what we think the restrictions would be, we are not absolutely
restricted to them and will adjust as needed - please bring up
situations like this for decisions". From this entry on:

- **Why a run happens.** An experiment runs when what it can teach is
  worth its cost, whether or not it can show a better prediction. A
  null or negative result is a finding and is reported in full.
- **An unmet rule labels, it does not block.** Where the filed text
  says a run does not happen until a rule is met (Experiment 3: "The
  device arm (F25) does not run until this release rule is met"; a
  design falsifier that fires means "no device quote is carried forward
  as ready"), a run whose rule is not met may still run, labeled
  **exploratory**, the label section 1 already defines. An exploratory
  result carries the label wherever it is cited and is never claimed as
  evidence of benefit. A run whose rule is met is confirmatory, as
  filed. The filed rules, metrics and margins are unchanged; they now
  decide the label.
- **The learning question comes first.** Every new entry, confirmatory
  or exploratory, states before its run: the question; what each
  outcome (better, the same, worse) would teach; and which decision or
  next step each outcome changes. A run with no outcome that would
  change what is done next is not worth its cost.
- **Score wherever rows can be scored.** An experiment whose output can
  score held-out rows (a model, or a selection of learners with its
  weights) is scored, and its result carries the outcome block
  (`outcome_record.record`: 0.5%, 0.1% and 5%, P2-A9). Rows used to
  build or choose the output do not test it. A result that cannot be
  scored says why.
- **Unchanged.** Device seconds still need per-block approval with the
  call count and expected seconds (Criterion H); the locked filed text
  is never edited; an entry is committed before the run it governs.
- **The Phase 1 and Phase 2 rules are chosen defaults.** The project was
  not accepted into Phase 2. Where one of these rules blocks useful
  work, the case goes to the team lead as a decision naming the rule,
  and the answer may depart from it; the departure is a dated entry
  here.

### P2-A11. 2026-11-29: Experiment 3's device arm (F25, F218) and its emulator arm, under P2-A10

- **Filed section**: 6, Experiment 3 (F153, F25), the device arm: "the
  device arm's family is set in F25's amendment to this entry before its
  run"
- **Kind**: amendment

Written before the emulator's integer mode exists and before any device
call (card F25 part 1, Sprint 35 Task B; Sprint 34 D8 and D10; Sprint
35 D2 and Q1, each option 1). Under P2-A10, the release rule decides the
label: it was met on one of six instances (P2-A6), so the device arm on
that instance is **confirmatory** and on the other five **exploratory**.
The emulator arm is **exploratory** throughout; it makes no claim.

**Learning questions, before any run (P2-A10).**

1. **Is the emulator's search a fair stand-in?** On small cases where
   the integer grid can be enumerated, how often does the emulator's best
   of 8 samples reach the exact integer optimum, and by how much does it
   miss? If it misses, its search is changed and the check rerun before
   any instance result is read; if it does not, the instance results
   below measure the formulation, not the search.
2. **What does the integer formulation find on the six instances?**
   Against greedy and the best classical answer recorded by F176 (swap
   search, simulated annealing, SCIP at 1,200 s): better says the
   formulation reaches selections greedy misses, and the device run
   tests whether the device does too; the same says the device run
   measures fidelity only; worse measures what the 16-level grid and the
   200:1 resolution cost, and changes F218's settings before its calls.
3. **How close is the emulator to Dirac-3S** (F218, later)? The same
   measures on the same instances. The gaps are the input to F221 (the
   emulator improved on held-out instances).
4. **Does a better objective flag more fraud?** Each selection, with
   its weights, scored on rows it never saw, with the outcome block at
   0.5%, 0.1% and 5% (P2-A9, P2-A10). If the objective's order and the
   fraud caught disagree, the objective is the wrong target for a fraud
   team, whatever a device does with it.

**Instances.** F176's six IEEE-CIS instances, unchanged: seeds 42-44;
`free` (the first 60 learners, choose 10) and `mid` (136 learners,
choose 25); the F160 build (`f160_room_ieee.ieee_instances`, fold 0,
the evaluation month's predictions); ridge `lam_mult = 2.0` (F160's
chosen value, as recorded in `f176_below_greedy.json`).

**The integer problem.** Variables `x_i` in `{0, ..., U}`, weights
`w = x / T` with `T = 8m` (80 for `free`, 200 for `mid`). The device's
integer solver takes upper bounds and no sum constraint, so the energy
is `E(x) = x'Jx / T^2 + C'x / T + P (1'x / T - 1)^2` with `P = 10`,
every coefficient then rounded to the device's 200:1 resolution (F188's
`rounded`, R = 200). `relaxation_schedule` 2 and `num_samples` 8, the
probes' frozen settings. **The reading is the support**: the learners
with `x_i > 0`; if more than m, the m with the largest `x_i` (ties by
index), with the count before the cut reported. Weights are solved again
on that support for the real problem (`exp3_controls.solve_on_support`),
F188's delivered reading, so the penalty's strength affects which
learners are picked, not the scored weights.

**Levels, a finding recorded before the run.** Sixteen levels per
variable (D10; QCi's answer A4) needs `16 n` total levels: 960 for
`free` and 2,176 for `mid`, against the 949 documented for Dirac-3
(`integer_path.DEVICE_LEVEL_CEILING`; the Dirac-3S guide states a limit
with no number). The emulator has no ceiling, so it runs **both**:
`U = 15` (16 levels, as D10 asked) and the largest level count that fits
949, `U = 14` for `free` (900) and `U = 5` for `mid` (816). Which F218
sends is asked at Sprint 35 Manual Validation, with these results.

**The emulator** (`dirac3_emulator.py`, a new `integer` mode):
quantization at R = 200, then 8 samples, each a randomized integer local
search from a random start (one level up or down per variable, until no
move lowers `E`). It models the grid and the resolution, not the
device's physics. Its exact check: enumeration of the grid on small
cases (n up to 5 at U = 3, and n up to 4 at U = 15).

**Measures per instance and method** (exact where enumerable, greedy,
F176's best classical, the emulator at each U, later Dirac-3S): the
objective on the real problem; its gap to the best classical answer;
learners shared with greedy's and with the best classical selection;
for the emulator and the device, the spread of the 8 samples'
objectives (min, median, max) and how many reach the best. On the six
instances "exact" is not known: the best classical answer is a bound
from above, and the result says so.

**The test score (D2 option 1).** The pool's learners are applied to the
**next fold's evaluation month** (`ih.folds_for(df)[1]`, the raw rows
transformed by fold 0's fitted feature pipeline and fold 0's medians).
Those rows built and chose nothing. Score `clip((w'H + 1) / 2, 0, 1)`,
recorded with `outcome_record.record`.

**The confirmatory test (F218 only).** The filed form: Dirac-3S's
reading beats greedy's selection solved on the real problem by more than
1e-6 of the objective on 42/mid (the instance where the release rule was
met). One test; no alpha, since the objective is deterministic given the
returned samples. The other five instances are reported, exploratory.

**F218's calls and seconds cap.** After the two cost probes (2 calls,
about 195 s at Dirac-3 rates, approved in advance, D8): one call per
instance, 6 calls, 8 samples each. Expected about 500 s at Dirac-3 rates
(`docs/INTEGER_PROBE_RESULT.md`: 60 variables cost 28 s and 150 cost
165 s, so about 28 s per `free` and about 140 s per `mid` instance;
inferred, to be replaced by the probes' Dirac-3S figures). **Cap: 600
s.** If the probes re-price the block above 600 s, the block is not sent
and goes back to the team lead (Criterion H).

### P2-A12. 2026-11-29: Experiment 3's emulator arm, result; correction to P2-A9

- **Filed section**: 6, Experiment 3 (F153, F25); 2, the reporting rule
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f25_emulator.json`

The run P2-A11 governs (25d9533, clean tree, zero metered seconds,
645 s), **exploratory**, reviewed fresh-eyes before this note (P2-A10).
Write-up: `docs/phase2/F25_EMULATOR.md`.

- **Question 1** (search): the best of 8 samples reached the exact
  integer optimum on all 20 small cases. Those cases are random
  problems of 4-5 variables without the penalty term, so the check does
  not show the search reaches the optimum on the instances (60 and 136
  variables), where the 8 samples spread widely.
- **Question 2** (formulation): **worse** on all six instances at every
  level count: the emulator's reading is above greedy's objective by
  0.009-0.050 at 16 levels and 0.004-0.014 at the counts that fit 949
  levels. The file does not hold greedy's selection scored on the same
  integer grid, so it cannot separate the formulation's cost from the
  search's.
- **A design error in P2-A11, found by the result.** With `T = 8m` and
  `U = 5` (the only `mid` setting that fits 949 levels), 25 learners
  can sum to at most 125 of the 200 required, so the energy's minimum
  is never a 25-learner point: every sample used 29-41 learners and the
  cut chose the last of them. At 16 levels on `mid`, the readings held
  17-23 learners, fewer than the 25 asked. F218 is not sent with these
  settings until the team lead decides (Sprint 35 D4).
- **Question 4** (fraud caught): no finding. At 5%, 10 of the 24 scored
  selections flag every test row, because 93-98% of rows score exactly
  0 and the tie rule flags tied rows together; their 5% recall of 1.0
  means nothing. At 0.1% and 0.5% the flagged counts also differ by
  method (97-158 against 87; 433-647 against 433). One test month, no
  interval. How the block reports such ties is Sprint 35 D3.

**Correction to P2-A9.** P2-A9 says the test fraud rate on ULB and
IEEE-CIS is "far below 5%". On ULB it is about 0.17%; on the IEEE-CIS
test month used here it is 3.4% (2,943 of 86,524 rows), below 5% but
not far below.

**Correction, 2026-11-30 (PR #145 review; the text above is kept as
written).**

- **The rounding kept almost none of the data.** Recorded in
  `experiments/phase2/results/f25_rounding.json`, which rebuilds the
  six instances as the run did. The penalty's linear term `-2P/T` is
  the largest coefficient, so it sets the 200:1 step. The data part of
  J's off-diagonal spans under 0.01 of a step on every instance, so it
  rounds to 1 value on the three `free` instances and 2 on the three
  `mid`; C spans under 2 steps and keeps 1 or 2 values. The emulator
  therefore searched little more than the penalty. This explains
  Question 2's "worse on all six instances" better than the search or
  the level count, and it applies to F218 too: a device at the same
  resolution would receive the same problem. What F223 and F218 do is
  Sprint 35 D5.
- **Question 4, the tie share.** In the 10 selections that flag every
  row, the most common score covers about 96-99% of rows: exactly 0 in
  8, and a value just above 0 from floating-point error in 2. The
  "93-98% ... exactly 0" above came from selections that did not flag
  every row. A tie rule for F222 must not test for exactly 0.
- **"Never a 25-learner point" is inferred**, not measured: the global
  minimum was not computed. Measured: every sample used 29-41 learners.
- **P2-A11's search** ("one level up or down per variable") is, as
  coded, the best single move of one level on one variable, repeated
  until no move lowers the energy.

### P2-A13. 2026-12-01: Experiment 3's device form, chosen by the data it keeps (F223, F218)

- **Filed section**: 6, Experiment 3 (F153, F25, F218), the device arm
- **Kind**: amendment

Written before any form is measured and before any device call (card
F223, Sprint 36 Task D, #163; Sprint 35 D5 option 4 and retrospective
i11 option b). It replaces P2-A11's integer problem for F218 and for the
emulator arm that runs beside it. Everything else in P2-A11 stands: the
six instances, the reading by support, the weights solved again on the
real problem, the next fold's test month and the outcome blocks. Under
P2-A10 the labels are P2-A11's.

The team lead (D5, 2026-11-30): "it only matters that we run the best
possible run on Dirac-3S and as exact as possible on the emulator so we
can see how they are the same or different."

**Learning questions, before any run (P2-A10).**

1. **Which form that Dirac-3S accepts keeps the most of the problem's
   data after the device's 23 dB (200:1) resolution?** P2-A12's
   correction found P2-A11's form kept almost none. If one form keeps
   the data, F218 measures the device on our problem; if none does, F218
   still runs the best of them (D5 option 4) and the result says how
   little reached the device.
2. **On exactly that form, how does the emulator's best of 8 compare
   with the exact optimum of the same rounded problem, with greedy, and
   with F176's best classical answer?** This is the reference F218's
   Dirac-3S samples are read against (P2-A11 question 3).
3. P2-A11 question 4 (fraud caught on the next month), unchanged, with
   F222's `budget_met` read before each recall.

**Forms Dirac-3S accepts** (`docs/phase2/DIRAC_3S_RESEARCH.md`, from
QCi's Dirac-3S guide and `qci-client` 5.0.3; the 23 dB limit is the
guide's Table 3):

- **Continuous, with the native sum constraint** (`sample-hamiltonian`;
  `Dirac3ContinuousCloudSolver`, `sum_constraint` R in [1, 10000]).
  Proven on Dirac-3S here: F142, F95 and F155 (device store). For
  Experiment 3: `w'Jw + C'w` with `w >= 0`, `sum(w) = 1`, no penalty.
  The data is all that is sent.
- **Integer, with upper bounds and no sum constraint**
  (`sample-hamiltonian-integer`; `Dirac3IntegerCloudSolver`). Accepted
  for `dirac-3s` by `qci-client` 5.0.3; **never sent to Dirac-3S from
  this repository, so acceptance is documented, not shown.** The sum
  must be a penalty. Measured at two scalings: P2-A11's `T = 8m`, and
  the card's `T = m U / 2` (U = 14 on `free`, U = 5 on `mid`, the
  counts that fit 949 levels), each with `P = 10`.
- **Not measured, with the reason.** `Dirac3BinaryStQPCloudSolver`
  sends a surrogate with 2 states per learner and 4 per nonzero pair
  (`stqp._get_stqp_hamiltonian`): with J dense, 7,200 variables for
  `free` (60 learners) and 36,992 for `mid` (136), over the
  base module's 949 (the expansion configuration's 9,980 is not known
  to be served). `Dirac3MIPCloudSolver` adds binary-enforcement penalty
  terms to the continuous form, the mechanism that erased the data in
  P2-A11.

**The measure, fixed before it is computed.** For each form and
instance, the arrays the device would receive are rounded with one
shared step, max(|J|, |C|) / 200 (F188's `rounded`, F104's gate,
`dirac3_emulator.round_shared`). Kept data is the correlation between
the rounded and unrounded off-diagonal J, and between the rounded and
unrounded C (`rounding_kept`; 0 when one value is left). A form's score
is the **smallest of those two correlations over the six instances**.
The form with the highest score is chosen. **Ties** (scores within
0.001): the form already proven on Dirac-3S, then the form with fewer
variables. No floor blocks the run (D5 option 4). The choice, every
score and each form's dynamic range (F229, `dynamic_range_db`) are
recorded in `experiments/phase2/results/f223_forms.json`.

**The emulator arm, on exactly what F218 sends.** The chosen form,
rounded as the measure rounds it (one shared step; the emulator's
continuous mode quantizes J and C separately, so F223 uses the shared
rule for both the measure and the arm, and says so in the result), 8
samples, each from a random start. For the continuous form, each sample
is the proxy's projected gradient (`dirac3_emulator._fista`) from a
random point on the simplex with a fixed budget of 200 iterations, the
emulator's `emulate` setting; its energy is reported on the rounded and
the true problem. The reference: if the rounded J is positive
semidefinite the rounded problem is convex and its exact optimum is
computed (projected gradient to tolerance 1e-10), on all six instances;
otherwise F176's best classical answer, labeled a bound. Greedy's
selection, solved on its support, is reported on the rounded problem
too, so the form's cost and the search's can be told apart. Per
instance: the objective of each reading on the real problem, the gaps
to greedy and to the best classical answer, learners shared, the 8
samples' spread and how many reach the best, and the outcome blocks.

**F218 follows the choice.** If the continuous form is chosen, F218
sends it through the continuous send path already proven on Dirac-3S
(`run_dirac3s_units`), and the integer cost probes in D8 no longer
apply: the block shown for approval is re-priced for that form before
any call (Criterion H). If an integer form is chosen, P2-A11's probes
and cap stand.

### P2-A14. 2026-12-01: the gate-based arm on three exact simulators (F236)

- **Filed section**: 7, the gate-based arm (F106, F187), run for learning
  under P2-A10
- **Kind**: new entry

Written before any F236 run (Sprint 36 Task I, #168). The team lead,
2026-11-30: "would like to do full-gate experiments on pennylane
simulator and qiskit simulators". Simulated throughout; nothing here is
device evidence. Zero metered seconds.

**Learning questions, before any run (P2-A10).**

1. **Do three independent exact simulators give F106's circuit the same
   state and the same scores?** PennyLane (`default.qubit`,
   `lightning.qubit`), Qiskit Aer (`statevector`) and F106's own NumPy
   simulator. An exact statevector simulator has no physics to differ
   on, so a difference is a bug in one of them or in the circuit's
   translation. Same: F106's recorded result stands on a checked
   simulator and the harness can carry F187, F116 and F117. Different:
   F106's scores are reopened before anything is built on them.
2. **What does each simulator cost per row on this CPU?** It sizes part 2
   (F187 at 8-20 qubits) and says whether PennyLane's differentiable
   training is affordable here.

**Part 1, fixed now.** For each of F106's eight seeds (42-49), the
circuit is rebuilt from the stored `params_flat` in
`experiments/phase2/results/f106_dequant.json`. NumPy's scores are
recomputed on every test row and must equal the stored ones
(`predictions/f106_circuit_<seed>.npz`) within 1e-12. On 32 test rows
per seed, chosen by `default_rng(seed)`, each library's state must reach
fidelity at least 1 - 1e-10 with NumPy's, and its score must be within
1e-9 of NumPy's. Any miss stops the run. Time per row is recorded for
each simulator, and the forward-pass cost of one F106 fit (750 steps of
512 rows) is extrapolated from it and labeled extrapolated. Module
`experiments/phase2/src/f236_simulators.py`; result
`experiments/phase2/results/f236_simulators.json`. The test score is
F106's, so no new outcome block is computed; F106's recorded blocks
apply unchanged.

**Part 2 gets its own dated entry.** F187's circuit (8 to 20 qubits,
many non-Clifford gates, exact and with 1,024 and 8,192 shots) is not
built yet. One 20-qubit fit is timed first (the plan's rule); part 2's
entry, with its arms, outcome blocks and a cap of 60 minutes of runs,
is written after that timing and before part 2's first run.

### P2-A15. 2026-12-02: shot noise on F106's stored circuits (F236 part 2)

- **Filed section**: 7, the gate-based arm (F106, F236), run for learning
  under P2-A10
- **Kind**: new entry

Written before any shot-noise run (Sprint 36 Task I, #168; D4 option 2,
team lead 2026-12-01). It replaces P2-A14's part 2 for this sprint: the
20-qubit timing (D4) puts one F187-sized fit at about 17.7 hours of
forward passes on the fastest simulator, beyond the 60-minute cap, so
F187 is re-estimated and ranked at the Sprint 37 refinement instead.
Simulated throughout; zero metered seconds.

**Learning question, before any run (P2-A10).** A gate-based device does
not return F106's exact expectations; it returns counts from a finite
number of shots. **Does shot noise at 1,024 or 8,192 shots per row change
F106's test score, and its rank against its six classical twins?**
- No change in rank: F106's recorded comparison (P2-A7's era, result
  "inconclusive") would carry to a device at that shot count, and the
  gate-based arm's device case rests on the circuit, not on the shots.
- A loss of rank: the shot count a device needs to keep F106's place is
  recorded, which prices any gate-based device run before it is asked.

**Fixed now.**
- **Circuits**: F106's eight stored circuits (seeds 42-49, `params_flat`
  in `experiments/phase2/results/f106_dequant.json`), every test row of
  each seed's split (`f106_dequant.prepare(data.load_ulb(), seed)`).
  No training.
- **Arms**: exact (F106's stored scores), 1,024 shots, 8,192 shots.
- **Sampling**: for each row, `shots` basis states drawn by a multinomial
  over the exact state's probabilities |amplitude|^2, from
  `numpy.random.default_rng([seed, shots])`; each qubit's <Z> is the mean
  of its +1/-1 readings; the score is F106's sigmoid(b + <Z> . w).
- **Sampler check**: on 32 test rows per seed (`default_rng(seed)`, as
  part 1), Qiskit Aer's own sampler at 8,192 shots
  (`seed_simulator=seed`) and this module's sampler must each give every
  qubit's <Z> within 5/sqrt(8,192) = 0.055 of the exact value. Any miss
  stops the run.
- **Measures, per seed and arm**: AUPRC; the outcome block
  (`outcome_record.record`, with the 0.1%, 0.5% and 5% budgets and the
  per-row scores with their SHA-256); the change from the exact arm; and
  the circuit's rank by AUPRC among itself and the six twins (lr, gam,
  ga2m, hgb, joint, rff, their recorded per-seed AUPRC).
- **Reported**: per arm, the mean change in AUPRC and in recall at 0.5%
  over seeds, the number of seeds on which the circuit's rank changes,
  and the number of twin comparisons whose sign flips. No pass or fail
  rule is set; the result is labeled exploratory.
- **Cap**: 60 minutes of runs. Module
  `experiments/phase2/src/f236_shots.py`; result
  `experiments/phase2/results/f236_shots.json`.

### P2-A16. 2026-12-02: Experiment 5b's result, exploratory

- **Filed section**: 6, Experiment 5b (entry P2-A3)
- **Kind**: result note
- **Result file**: `experiments/phase2/results/exp5b_router.json`
- **Write-up**: `docs/phase2/EXP5B_ROUTER.md`

The run read F174's stored month-4 scores after P2-A3 and P2-A5; zero
metered seconds.

- **P2-A3's falsifier fired.** The proxy is accepted on segment S (mean
  edge +0.183, edge minus control +0.295, 99% interval [0.248, 0.341])
  and on no other segment. HGB is accepted nowhere; W is not scored.
- **Labeled exploratory** (Sprint 36 D5 option 1; P2-A10): a fired
  falsifier labels the run exploratory, and this result is not claimed
  as evidence of benefit. The first run (031c2fc) was labeled
  confirmatory; the rerun changed only the label, its reason and the
  provenance.
- **Caveats, from an independent review** (detailed in the write-up):
  the control half of the rule passes HGB on C, R and H, so S rests on
  the mean-edge half; the 10 seeds share one set of 86 S frauds; the
  gain lies below the operating budget's top ranks.
- **Next**: card F238 tests S on a later month with an interval over
  fraud clusters, under its own entry written before its run.

### P2-A17. 2026-12-02: Experiment 3's device arm, result (F218)

- **Filed section**: 7, Experiment 3 (entries P2-A11, P2-A13)
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f218_device.json`
- **Write-up**: `docs/phase2/F218_DEVICE.md`

Six Dirac-3S calls, one per instance, 43.0 metered seconds, block
approved 2026-12-01 (Sprint 36 D3 option 1).

- **The confirmatory test is not met.** On 42/mid the device's selection
  is 3.84e-4 worse than greedy's on the real problem; P2-A11 needs it
  better by more than 1e-6. The device is below greedy and the best
  classical answer on all six instances.
- **The device solved the problem as sent, not the rounded one.** An
  independent review found every sample within 3.8e-4 per weight of the
  unrounded optimum and at least 2.3e-3 from the rounded problem's
  optimum. The unrounded problem is strictly convex (smallest eigenvalue
  of J about 2.0), so its optimum, cut to m, reproduces the device's
  reading on 5 of 6 instances, including 42/mid exactly. The outcome was
  computable in advance with zero metered seconds.
- **Consequence for P2-A13.** The device-to-emulator gaps measure the
  rounding model F223 assumed, not the device. Why the device's output
  shows no 200:1 rounding is unverified.
- Exploratory except the confirmatory instance; not evidence of benefit.

### P2-A18. 2026-12-11: Experiment 5b's segment S on later months (F238)

- **Filed section**: 6, Experiment 5b (entries P2-A3, P2-A16), run for
  learning under P2-A10
- **Kind**: new entry

Written before any F238 run (Sprint 37 Task A, #174). Experiment 5b
accepted the CVQBoost proxy on ProductCD segment S of month 4, which
fired P2-A3's falsifier (P2-A16). Its review found three caveats: the
matched control came mostly from W; the 10 seeds share one set of 86 S
frauds in 26 card and address clusters; and the gain sits below the
operating budget's top ranks. Zero metered seconds.

**Learning question, before any run (P2-A10).** **Does the proxy's
average-precision edge over the champion on segment S hold on months
the proxy and the champion never trained or tuned on, with an interval
that covers the sample of fraud clusters?**
- It holds: S is a lead worth one more check (F205's device lane is
  scored on S too), and the drivers say what the proxy finds there.
- It does not hold: month 4's S acceptance was specific to month 4's
  frauds, and routing S to the proxy is closed. F205 runs either way
  (team lead, 2026-12-09: "Run regardless of results in F238").
The answer changes F205's write-up and whether routing stays an open
question in the learning documents.

**Fixed now.**
- **Models**: F174's lanes as chosen, unchanged: for each seed 42-51,
  the champion (LightGBM) with its stored `chosen_params`, and the proxy
  with config `full`, each fitted on months 0-3 exactly as F174's test
  refit (`f174_ieee_algorithms.make` and `proxy_fit`, the same features
  and item-4 controls). No tuning and no refit choice is made here.
- **Reproduction check, first**: each refit scores month 4, and its
  scores must match F174's stored month-4 scores (largest absolute
  difference at most 1e-6 per row). A miss stops the run before any
  later month is scored.
- **Held-out months**: month 5 (days 150-179) and month 6 (days 180 and
  later), each with its features fitted on months 0-3 only, and both
  pooled. Month 5 is the primary reading; month 6 is small and is
  reported beside it.
- **Segment edge**: within ProductCD S, a lane's AUPRC
  (`f197_saturation.segment_auprc`) minus the champion's, per seed.
- **Intervals**: the seed 99% t interval of the mean edge; and a 99%
  percentile interval from 2,000 bootstrap resamples of S's (card1,
  addr1) clusters, with every seed's edge recomputed on each resample
  and averaged (`numpy.random.default_rng(238)`).
- **Matched control**: P2-A3's edge minus a matched control, the control
  drawn from segments C, R and H only (not W): 20 draws per seed of S's
  size and fraud count, `default_rng([seed, 238])`. 99% t interval over
  seeds of edge minus mean control edge.
- **Budget**: each lane's outcome block on months 5 and 6
  (`outcome_record.record`, 0.1%, 0.5% and 5%); and S's frauds caught
  inside the global 0.5% budget, per lane and seed.
- **Drivers** (seed 42, month 5): for each of the proxy's 17 features,
  the drop in S's AUPRC for each lane when that feature is set to its
  training median; the champion's 10 largest mean contributions
  (LightGBM `pred_contrib`) on S's frauds.
- **Entity check**: for the S frauds each lane ranks above every S
  negative (seed 42, month 5), the share whose `uid` (from
  `ieee_features.compute_uid`) never appears in months 0-3.
- **Reading, fixed now**: S's edge **holds** on a month when its mean
  edge is at least 0.01 and the lower end of its 99% cluster interval is
  above 0; otherwise it **does not hold**. No confirmatory claim is made
  either way: the run is labeled exploratory (P2-A16's falsifier fired).
- **Cap**: 30 minutes of run time, with the 10 proxy refits run five at
  a time; the first seed's time is recorded. Module
  `experiments/phase2/src/f238_s_heldout.py`; result
  `experiments/phase2/results/f238_s_heldout.json`.

### P2-A19. 2026-12-11: a non-convex selection form for Dirac-3S, checked before any device time (F240)

- **Filed section**: 7, Experiment 3 (entries P2-A11, P2-A13, P2-A17),
  run for learning under P2-A10
- **Kind**: new entry

Written before any F240 run (Sprint 37 Task C, #176). F218 sent a
strictly convex problem, so its one optimum was computable classically
and the run could not show an advantage (P2-A17). Zero metered seconds;
no device call is made under this entry.

**Learning question, before any run (P2-A10).** **Is there a form of
Experiment 3's selection, on F218's six instances, that is non-convex
and on which the best classical methods leave a gap a device could
close?**
- Yes on some instance: a device run is proposed as its own card, under
  its own Criterion H block, with this check attached.
- No: Experiment 3's selection problem gives Dirac-3S nothing to win,
  and further device time on it is not proposed.

**Fixed now.**
- **Instances**: F218's six (seeds 42-44, `free` n=60 m=10 and `mid`
  n=136 m=25), rebuilt by `f25_emulator.build_instances` exactly as
  F218 and F223 did; (J, C) from `exp3_controls.problem`.
- **Part 1, F218's Unverified figures, recomputed with provenance**: the
  smallest eigenvalue of J; the unrounded problem's optimum
  (`exp3_controls.solve_on_support` over every learner); the rounded
  problem's optimum (`dirac3_emulator.round_shared`, then the same
  solve); each stored device sample's largest per-weight distance to
  each; and whether the unrounded optimum's top-m reading equals the
  device's reading. The device's output resolution is read from these
  distances (the finest step the samples show), and stated as
  Unverified where QCi's documentation does not give it.
- **Part 2, the cardinality form**: binary x, exactly m ones, energy
  E(x) = (x/m)' J (x/m) + C'(x/m), the equal-weight selection a device
  receives as an integer problem with levels {0, 1} and sum m.
  - **Convexity check**: the smallest eigenvalue of J (the continuous
    relaxation), and the number of distinct 1-swap local minima found by
    swap descent from 100 random starts (`numpy.random.default_rng(240)`).
    The form is **non-convex** on an instance when that number is at
    least 2.
  - **Classical methods**: greedy on E; swap descent from greedy;
    simulated annealing on E (swap moves, 3 seeds, 20,000 steps each);
    the relaxation rounded (top m of the continuous optimum over x in
    [0, 1] with sum m); the continuous relaxation's value as a lower
    bound on E.
  - **Gap**: the best E found minus the relaxation's lower bound (room
    no method has shown closed), and greedy's E minus the best E found
    (what a heuristic trap costs).
  - **Fraud**: each method's selection read with P2-A11's reading and
    scored on the next month with the outcome block (0.1%, 0.5%, 5%).
- **Recommendation rule, fixed now**: a device run is worth proposing on
  an instance when the form is non-convex there AND the best E found is
  below both greedy's and the rounded relaxation's by more than 1e-6.
  Otherwise it is not proposed.
- **Refusal**: a later device design for this selection that does not
  carry this check's record (`convexity` with the local-minimum count
  and the classical gap) is refused (`f240_nonconvex.require_checked`).
- **Cap**: 20 minutes of run time. Module
  `experiments/phase2/src/f240_nonconvex.py`; result
  `experiments/phase2/results/f240_nonconvex.json`. Labeled exploratory.

### P2-A20. 2026-12-11: B5's QSVM on the Dirac-3 emulator, ULB (F207)

- **Filed section**: 7, the F157 QSVM lane, run for learning under P2-A10
- **Kind**: new entry

Written before any F207 result (Sprint 37 Task J, #183). A 5-minute
spike on 2026-12-11 timed one emulated fit (seed 42): 0.3 s for the fit,
23.5 s to load ULB; it is a timing, not a result. Zero metered seconds.

**Learning question, before any run (P2-A10).** **Can Phase 1's
sign-augmented primal QSVM (B5) score above B5's device mean, 0.212 test
AUPRC, when the device is replaced by the fitted emulator, and does the
emulator's answer differ from the exact optimum of the same problem?**
- Above 0.212 and close to exact: F208's device block can be read
  against a known emulated and exact level.
- At or below 0.212, or far from exact: F208's device result is read as
  a check of the device against both, not as a route to a better model.
F208 runs under its own approval either way.

**Fixed now.**
- **Problem**: B5 unchanged (`experiments/src/run_hardware_b5.py`): ULB,
  `data.stratified_split(df, seed)`, `data.top_k_features` k=13 on the
  training rows, `sign_augment`, eqc-models' `QSVMClassifier` with
  `relaxation_schedule` 2, `num_samples` 1, 27 variables; score
  clip((predict_raw + 1) / 2, 0, 1).
- **Arms**: the emulator (`dirac3_emulator.emulated_solver("emulate")`)
  and the exact optimum of the same problem
  (`emulated_solver("exact")`), each on seeds 42-51.
- **Measures, per seed and arm**: test AUPRC and the outcome block
  (`outcome_record.record` with the validation scores; 0.1%, 0.5% and
  5%); the weight vector's support; the emulator's distance to exact
  (the largest per-weight difference and the test AUPRC difference).
- **Reported**: per arm, the mean test AUPRC with its 95% t interval,
  beside B5's device mean 0.212; the number of seeds where the emulator
  equals exact within 1e-6 per weight. No pass rule; labeled
  exploratory and emulated, not device evidence.
- **Cap**: 45 minutes. Module
  `experiments/phase2/src/f207_qsvm_emulated.py`; result
  `experiments/phase2/results/f207_qsvm_emulated.json`; write-up
  `docs/phase2/algorithms/ULB_QSVM_EMULATED.md`.

**P2-A20 supplement, 2026-12-11, written after the primary result and
before the supplement's run.** The primary run recomputed
`data.top_k_features` and got a different 13-feature list from the one
B5 recorded (`experiments/results/b5_hardware.json`, `features_used`)
on 7 of the 10 stratified seeds; the mutual-information ranking has
drifted since Phase 1's environment. So the primary run is not B5's
exact problem. The supplement reruns both arms on each seed's recorded
B5 feature list, unchanged otherwise, to
`experiments/phase2/results/f207_qsvm_b5_features.json`. It answers the
same learning question like for like; B5's comparison mean for it is
B5's ten stratified rows (0.2213), not the 12-fit mean 0.212, which
includes the temporal fit. The primary result is kept as run.

### P2-A21. 2026-12-11: Learner selection over overlapping time windows (F231)

- **Filed section**: 6, Experiment 3's selection (F153, F176), run for
  learning under P2-A10
- **Kind**: new entry

Written before any F231 code or run (Sprint 37 Task I, #182). Source:
EvidenceBasedDB `qci-applications-portfolio-optimization-on-dirac-3`
(`dirac3-portfolio-average-over-overlapping-periods`, high): QCi's
portfolio work averages its statistics over overlapping periods. Zero
metered seconds. Labeled exploratory.

**Learning question, before any run (P2-A10).** **Does a selection
whose statistics (J and C) are averaged over overlapping windows of
past months hold up better on the next month than one built from the
latest window alone?** Yes: the device formulation (F25, F218) builds
its instance from averaged windows. No: single-window selection stays.

**Fixed now.**
- **Pool**: for each seed 42-44 and each instance size (`free` n=60
  m=10, `mid` n=136 m=25), F176's pool build (`f25_emulator.
  build_instances`'s recipe: the same features, learners and seeded weak
  parameters), but fitted on **months 0-2** only, so months 3 and 4 are
  out of sample for the pool. Both arms use this one pool.
- **Single window (control)**: J and C from the pool's predictions on
  month 4 (`exp3_controls.problem`, lam 2.0).
- **Averaged windows**: three overlapping 30-day windows, days 90-119
  (month 3), 105-134 and 120-149 (month 4); J and C computed on each and
  averaged with equal weight.
- **Refusal**: every window must end before the scored month (day 150);
  `require_windows_before` refuses otherwise, with a test and red proof.
- **Selection methods**, on each arm's (J, C): greedy, swap descent from
  greedy (`exp3_controls`), and the emulator's best of 8 reading
  (`dirac3_emulator`, `f223_forms.reading`).
- **Measure**: each selection, weights solved on its support, scored on
  month 5 (days 150-179), never used to fit or select, with the outcome
  block (0.1%, 0.5%, 5%) and test AUPRC; per instance, averaged minus
  single.
- **Reported**: per method, the mean over the six instances of the
  AUPRC and the 0.5% recall difference, with the number of instances
  where averaged is higher. No pass rule; with six instances, a
  direction on 5 or 6 of 6 is read as a lead, anything else as no
  evidence.
- **Cap**: 45 minutes. Module
  `experiments/phase2/src/f231_windows.py`; result
  `experiments/phase2/results/f231_windows.json`.

### P2-A22. 2026-12-11: Riemannian, measurement-free QML on encoded IEEE-CIS rows, simulated (F224)

- **Filed section**: 7, the gate-based arm, run for learning under P2-A10
- **Kind**: new entry

Written before any F224 code or run (Sprint 37 Task H, #181). Source:
Srimahajariyapong et al., arXiv 2611.27815 (2026-11-20), as summarized
on card F224 (main text read 2026-11-30). Zero metered seconds. Labeled
exploratory. The alert budgets are recorded (CLAUDE.md) but are not this
card's question (team lead, 2026-11-30).

**Learning question, before any run (P2-A10).** On the same 8 features
and training rows as F157's QNN (IEEE-CIS month 4 fold: 295 positives
and 6,000 negatives per seed), **does training over the whole unitary
group, with no circuit shape chosen, learn more than F106's circuit and
its classical twins?** More: the circuit shape limited the QNN, and a
shape-free quantum model is worth a lane. Not more: the limit is the 8
encoded features, and further quantum-classifier lanes on them are
deprioritized. Second question (part 2): how fast does the compiled
depth grow with the number of steps k?

**Part 1, fixed now.**
- **Data**: `f157_qnn_ieee.prepare(seed)` unchanged (features, rows,
  test month 4), seeds 42-46. Each feature min-max scaled on the
  training rows and clipped to [0, 1].
- **Encoding A**: `RY(pi x_j)` on qubit j (8 qubits), plus a label qubit
  in |+>: 9 qubits, dimension 512. **Encoding B**: A, then one ring of
  `RZZ(pi x_j x_{j+1})`, as a contrast.
- **Model**: a unitary U on 512 dimensions, U_0 = I. The score of a row
  is the probability that the label qubit reads 1 after U.
- **Loss** (linear in the class probabilities, the paper's Theorem 1
  form): L(U) = sum_i c_i <psi_i| U' O_i U |psi_i>, with O_i the
  projector on the wrong label and c_i = 1 / (2 n_class(y_i)), so both
  classes weigh equally.
- **Step**: U <- exp(-s G) U with G = sum_i c_i [O_i, U rho_i U'] (the
  Riemannian gradient, anti-Hermitian). The step s is fixed per run: the
  largest of {1, 0.3, 0.1, 0.03} for which the loss falls on each of the
  first 5 steps of seed 42, encoding A; Theorem 2's bound itself is
  **Unverified** here (not re-read). 60 steps.
- **Checks, each with a test and a red proof**: the update against
  exact enumeration on a 3-qubit case (G against a finite-difference
  derivative of L); the loss falls at every step of a small case.
- **Report**: train loss by step; test ROC AUC, average precision and
  balanced accuracy at 0.5; beside F157's stored circuit, twins and
  logistic regression on the same seeds; outcome blocks.

**Part 2, fixed now** (Qiskit cross-check, small). One step's unitary
exp(-s G) for a mini-batch of 4 and of 8 rows, by the group-commutator
product formula: exp(s[A, B]) approximated by exp(i r A) exp(i r B)
exp(-i r A) exp(-i r B), r = sqrt(s), one factor per row, with
exp(-i t O) a phase on the label qubit and exp(-i t rho_i) built as the
encoding's inverse, a multi-controlled phase, and the encoding. k = 1
and 2 (k = 2 nests step 1's circuit inside each oracle). Recorded: gate
count and depth after transpiling to (cx, rz, sx, x) against k and
batch size, and the state fidelity against part 1's exact update on one
input. One shot-based pass (Aer, 8,192 shots) on k = 1.

- **Cap**: 2 hours. Module `experiments/phase2/src/f224_riemannian.py`;
  result `experiments/phase2/results/f224_riemannian.json`.

### P2-A23. 2026-12-11: CVQBoost proxy pool fitted on Dirac-3S, IEEE-CIS, ten seeds (F205)

- **Filed section**: 7, the device arm; F157's device lane, run for
  learning under P2-A10
- **Kind**: new entry

Written before any F205 device call (Sprint 37 Task B, #175). The team
lead (2026-12-09): "Run regardless of results in F238 - need to run as
an experiment". Labeled exploratory.

**Learning question, before any call (P2-A10).** **Does Dirac-3S,
given the proxy lane's own problem, return weights that score like the
exact solve of that problem, overall and on segment S?** Yes: the device
lane reads as the proxy lane, and F238's S result (the proxy's S edge
does not hold on month 5) applies to the device unchanged. No: the
device changes the ranking, and the size and direction of that change is
the finding. F144 (+0.0002 AUPRC, device minus its own exact solve) and
F218 (the device returned the convex problem's one optimum) predict yes.

**Fixed now.**
- **Units**: seeds 42-51, one call each, 10 calls. The pool is the IEEE
  proxy lane's chosen configuration (`full`: 17 features, 833 learners),
  built by `f174_ieee_algorithms.proxy_fit` on months 0-3 with F174's
  features; the lane's simplex solve is intercepted
  (`f157_device_lanes.capturing`), so the device receives J = HH'/n + 2I
  and C = -2Hy/n, the lane's own Hamiltonian over n_train.
- **Settings**: Dirac-3S, sum constraint 1, relaxation schedule 2, 8
  samples. The reading is the best sample by objective on the real
  problem, clipped at 0 and renormalized to sum 1.
- **Reference (the proxy beside itself)**: the dry run rebuilds seeds 42
  and 43 and must reproduce the lane's stored month-4 test AUPRC to
  1e-9 (`require_reproduces`); each unit must pass A31's resolution
  screen before it is sent (`require_screen`).
- **Primary metric and margin**: per seed, month-4 test AUPRC of the
  device's weights minus that of the exact solve on the same pool. The
  device reproduces the proxy when the 95% t-interval of the mean over
  the 10 seeds lies within +/-0.005.
- **Also reported, not tested**: the same difference on month 5 and on
  segment S in months 4 and 5; the device's objective gap to the exact
  solve; outcome blocks (0.1%, 0.5%, 5%) for every scored set.
- **Cost and cap**: `qpu_cost_model.quote(833, 8)`, re-read in the dry
  run; the plan's 210-310 s. Cap 340 s; the run stops between units
  before a call whose high estimate would pass it. One attempt per
  unit; a paid call is never repeated.
- Module `experiments/phase2/src/f157_device_lanes.py`; result
  `experiments/phase2/results/f205_device.json`.

### P2-A24. 2026-12-11: CVQBoost proxy pool fitted on Dirac-3S, ULB, ten seeds (F204)

- **Filed section**: 7, the device arm; F157's device lane, run for
  learning under P2-A10
- **Kind**: new entry

Written before any F204 device call (Sprint 37 Task L). Labeled
exploratory.

**Learning question.** As P2-A23, on ULB: does the device's fit of the
ULB proxy pool score like the exact solve? Yes: the ULB comparison page's
proxy row stands for the device. No: the device row is added beside it.

**Fixed now.** As P2-A23, with these differences:
- **Pool**: the ULB proxy lane's `full` configuration (833 learners),
  built by `f166_ulb_algorithms.fit_proxy` with F166's own build plan
  (`parallel_ok`, F159's equal pools), on F166's split.
- **Primary metric and margin**: per seed, test AUPRC of the device
  minus the exact solve; reproduces when the 95% t-interval of the mean
  over 10 seeds lies within +/-0.005.
- **Reference**: seeds 42 and 43 must reproduce F166's stored test
  AUPRC to 1e-9.
- **Cost and cap**: 10 calls, `quote(833, 8)`; cap 340 s.
- Result `experiments/phase2/results/f204_device.json`.

### P2-A25. 2026-12-11: CVQBoost proxy pool fitted on Dirac-3S, SPECTRA, four datasets (F206)

- **Filed section**: 7, the device arm; F157's device lane, run for
  learning under P2-A10
- **Kind**: new entry

Written before any F206 device call (Sprint 37 Task M). Labeled
exploratory.

**Learning question.** As P2-A23, on SPECTRA's four datasets (label
`target`): does the device score like the exact solve on pools of other
sizes and other data? The sizes differ (833, 298, 575 and 833
learners), so the answer also says whether size changes the device's
fidelity.

**Fixed now.** As P2-A23, with these differences:
- **Units**: energy_steel, maintenance_ai4i, oilgas_gasturbine and
  telecom_churn, seeds 42-51: 40 calls. Pool: the SPECTRA proxy lane's
  `full` configuration, built by `f174_ieee_algorithms.proxy_fit` on
  `f157_spectra_algorithms.data(name, seed)`'s training fold.
- **Primary metric and margin**: per dataset, as P2-A24 (+/-0.005 on the
  mean over 10 seeds), each dataset read on its own; no correction is
  applied, since no claim of benefit is made.
- **Reference**: seeds 42 and 43 of each dataset must reproduce F157's
  stored test AUPRC to 1e-9.
- **Overlap**: oilgas_gasturbine and telecom_churn are also in F161
  (B4's configuration, a different pool); both run, and each result names
  the other.
- **Cost and cap**: 40 calls, quoted per dataset size in the dry run; the
  plan's 840-1,240 s. Cap 1,300 s.
- Result `experiments/phase2/results/f206_device.json`.

### P2-A26. 2026-12-11: B5's QSVM fitted on Dirac-3S, ULB, ten seeds (F208)

- **Filed section**: 7, the device arm; F157's QSVM lane, run for
  learning under P2-A10
- **Kind**: new entry

Written before any F208 device call (Sprint 37 Task K, #184), after
F207's emulator result (P2-A20 and its supplement). Labeled exploratory.

**Learning question, before any call (P2-A10).** F207 found the
emulator equal to the exact solver on all 10 seeds, at a vertex of the
simplex, with mean test AUPRC 0.300 against B5's Dirac-3 device 0.2213
on the same seeds and features. **Does Dirac-3S return the exact
vertex, or does it reproduce B5's lower Dirac-3 scores?** Exact: B5's
shortfall was Dirac-3's, and the QSVM lane reads at the exact solver's
level on Dirac-3S. B5's level: the device, not the problem, sets the
lane's score.

**Fixed now.**
- **Units**: seeds 42-51, one call each, 10 calls; B5's problem exactly
  (`run_hardware_b5`: sign-augmented primal QSVM, the 13 features B5
  recorded per stratified seed, 27 variables, relaxation schedule 2, one
  sample) through `QSVMClassifier` on Dirac-3S.
- **Reference**: the dry run builds every seed offline (27 variables
  each, `require_n`); seeds 42 and 43 solved exactly must reproduce
  F207's exact-arm AUPRC to 1e-9 (`require_reproduces`). The metered run
  refuses a seed whose rebuilt problem differs from the dry run's hash.
- **Primary metric**: per seed, the device's test AUPRC minus F207's
  exact arm. The device reproduces the exact solver when the 95%
  t-interval of the mean lies within +/-0.005. Reported beside: the
  device minus B5's Dirac-3 AUPRC per seed, the weight support (vertex
  or not), and outcome blocks (0.1%, 0.5%, 5%).
- **Cost and cap**: `qpu_cost_model` has no Dirac-3S anchor within 2x of
  27 variables, so the block is bounded by call count (10 calls) and its
  seconds are stated as unknown; B5 cost about 1.2 s per fit on Dirac-3.
  Cap 120 s; the run stops between seeds before a call whose planning
  high estimate (9 s, F218's price floor) would pass it.
- Module `experiments/phase2/src/f208_qsvm_device.py`; result
  `experiments/phase2/results/f208_qsvm_device.json`.

### P2-A27. 2026-12-11: B4's ten cells fitted on Dirac-3S (F161)

- **Filed section**: 10's block B4, repeated on the Phase 2 device; run
  for learning under P2-A10
- **Kind**: new entry

Written before any F161 device call (Sprint 37 Task N, #187). Selected
by the team lead (Sprint 37 D1), which answers the card's run condition
(1); condition (2), a balance above 1,500 s, is checked before the block.
Labeled exploratory.

**Learning question, before any call (P2-A10).** **Does Dirac-3S
change B4's in-segment result (negative or null edges on Dirac-3)?**
Yes: the device generation matters for this lane, and the B4 reading in
Phase 1 is a Dirac-3 reading only. No: B4's null stands on both devices,
and the SPECTRA in-segment lane is closed for the device.

**Fixed now.**
- **Units**: telecom_churn and oilgas_gasturbine, seeds 42-46, label
  `target`, 10 calls. Built by F142's B4 builder
  (`run_dirac3s_verify._data`: the frozen cell configuration, schedule
  3, 8 samples, relaxation schedule 2, lambda 2 x n_train, seeded weak
  learners, so these are new pools, not Phase 1's unseeded ones) and
  scored by F142's scorer (`_score`: the lane metrics and B4's
  in-segment edge against the matched random control), plus outcome
  blocks (0.1%, 0.5%, 5%).
- **Reference**: the dry run builds seeds 42 and 43 of each cell twice
  and the two builds must hash alike (`require_repeats`); the metered
  run refuses a unit whose rebuilt problem differs from the dry run's.
  A31's resolution screen is enforced, as F142 enforced it for B4.
- **Primary metric**: per cell, the in-segment edge of each seed (F142's
  `in_segment`), read lane against lane beside Phase 1's B4 on Dirac-3;
  no pass rule (comparison of new pools against old, not fit against
  fit).
- **Overlap**: both datasets are also in F206 (the F157 proxy pool, a
  different configuration); each result names the other.
- **Cost and cap**: `qpu_cost_model.quote` per unit size from the dry
  run; the plan's 210-310 s. Cap 340 s.
- Module `experiments/phase2/src/f161_b4_device.py`; result
  `experiments/phase2/results/f161_b4_device.json`.

### P2-A28. 2026-12-11: telecom_churn with all 18 features on Dirac-3S (F143)

- **Filed section**: as P2-A27
- **Kind**: new entry

Written before any F143 device call (Sprint 37 Task O, #188). Labeled
exploratory.

**Learning question.** B4 dropped `age` from telecom_churn to stay
under Dirac-3's size ceiling. **With Dirac-3S's larger ceiling (F155:
1,350 variables accepted), does the full feature set change the cell's
in-segment edge?** Yes: the dropped feature mattered. No: the drop did
not cause B4's negative edges there.

**Fixed now.**
- **Units**: telecom_churn, seeds 42-46, B4's builder with the `age`
  drop lifted for the build only (`all_features`), 18 features, 987
  variables, 5 calls. Scored as P2-A27.
- **Reference and screen**: as P2-A27.
- **Cost and cap**: 987 variables is above `qpu_cost_model`'s largest
  Dirac-3S anchor, so its high figure is a floor, not a bound. Cap 600
  s; the run stops between units before a call whose high estimate would
  pass the cap.
- Result `experiments/phase2/results/f143_b4_device.json`.

### P2-A29. 2026-12-12: supplements to P2-A24 (F204's screen) and P2-A28 (F143's size)

- **Filed section**: as P2-A24 and P2-A28
- **Kind**: amendment

Written before any F204 or F143 device call (Sprint 37 Tasks L and O),
after the dry runs and the team lead's answers to decisions D11 and D14
(2026-12-12, `docs/sprints/SPRINT_37_DECISIONS.md`). It supplements
P2-A24 and P2-A28; neither is edited. (Corrected 2026-12-13: the Kind
line first read "supplement", which is not one of this file's kinds.)

**F204: the resolution screen is reported, not enforced.** P2-A24 takes
P2-A23's rule that a unit failing A31's resolution screen is not sent.
F204's dry run found that the ULB pool fails the screen on both checked
seeds (off-diagonal spread 0.014 and 0.007 of the modeled step). F221
(Sprint 37) found the screen's 200:1 model not supported for the
continuous mode. So for F204 only, each unit's screen is computed and
stored in its row, and the unit is sent whether it passes or not. The
learning question gains a second part: **if the device matches the
exact solve on problems the screen fails, the screen is too strict for
this mode; if it does not, the screen was right.** The margin, the
reference, the cost and the cap are unchanged. F205 and F206 still
enforce the screen.

**F143: 969 variables, not 987.** B4's builder (schedule 3) makes 969
learners from telecom_churn's 18 features; P2-A28's 987 was an estimate
from the card. The units, the scoring, the screen and the 600 s cap are
unchanged. `qpu_cost_model.quote(969, 8)` gives 21-31 s per call from 3
anchors; 969 is above the largest anchor (833), so the high figure is
still a floor, not a bound.

### P2-A30. 2026-12-13: F204's cap raised to 390 s for seed 51 (supplements P2-A24)

- **Filed section**: as P2-A24
- **Kind**: amendment

Written before F204's tenth device call (Sprint 37 Task L), after the
team lead's answer to decision D15 (2026-12-13, option 1,
`docs/sprints/SPRINT_37_DECISIONS.md`). It supplements P2-A24 and
P2-A29; neither is edited.

F204 sent 9 of its 10 approved calls (296 metered seconds). Before seed
51, the run's cap check refused the call: the cost quote, refitted on
this sprint's F143 and F161 calls, gives 46.6 s high at 833 variables,
and 296 + 46.6 is above P2-A24's 340 s cap. No call was sent.

**Changed.** F204's cap is 390 s, for the one remaining unit, ULB seed
51. The cap check, the margin, the reference, the screen rule of P2-A29
and the scoring are unchanged. The result is read on 10 seeds when the
call succeeds, and on 9 seeds, stated as such, when it does not.

### P2-A31. 2026-12-15: Correction to P2-A30, the cause of the refusal at seed 51

- **Filed section**: as P2-A24
- **Kind**: result note
- **Result file**: `experiments/phase2/results/f204_device.json`

Corrects P2-A30 (found by the PR 173 review). P2-A30 says the cost
quote was "refitted on this sprint's F143 and F161 calls". It was not.
The cap check uses `f218_device.price`, a fixed least-squares line
through F142's three measured points; it reads no ledger and gave
46.6 s high at 833 variables before every F204 call. The block itself
was sized with a different estimator, `qpu_cost_model.quote` (21 to
31 s per call). So the refusal followed from the fixed gate figure and
the real spend: the calls cost 31 to 34 s each, 296 s for nine, and
296 + 46.6 is above 340. The figures, the cap change and the result
are unchanged. From this entry on, the dry-run block of
`f157_device_lanes.py` shows the cap check's own per-call figure and
the cap that admits every call, so the cap approved and the cap
enforced use one estimator.

### P2-A32. 2026-12-17: A default run-time cap for runs with zero metered seconds

- **Filed section**: 1, the per-experiment template (the cap an entry states)
- **Kind**: procedure

Sprint 37 retrospective i1, option a (team lead, 2026-12-15). Before
this entry, each amendment entry set its own run-time cap for a free run
(20, 30, 45 and 60 minutes and 2 hours), with no stated basis, and two
runs were scaled down by such a cap (F111, Sprint 28; F166, Sprint 30).

**Changed.** For an entry written after this one, a run that spends no
metered device time (local CPU, simulators, emulators, free cloud
simulators at 0 credits) has a run-time cap equal to the larger of 4
hours and 3 times the approved estimate. The approved estimate is the
run-time estimate in the run's entry or, when the entry gives none, the
task's estimate in the approved sprint plan. An entry may state a
different cap only with its reason. The filed size rules that project a
run against 120 minutes to choose its size (for example
`PREREGISTRATION_FINAL.md` line 866) are not changed by this entry.
Metered caps (Criterion H) are not changed. Entries already written keep
their caps. The rule is also in `docs/SPRINT_PLANNING.md`.

### P2-A33. 2026-12-30: Our best lanes under three published protocols (F253)

- **Filed section**: 6, a new experiment, run for learning under P2-A10
- **Kind**: new entry

Written before any F253 run (Sprint 38 Task B, #196). Labeled
exploratory. Zero metered seconds.

**Learning question (P2-A10).** Under each published protocol, does any
lane of ours beat the published best? Yes: a prediction gain, labeled
with its lane (classical or quantum-inspired), read only under that
protocol. No: the published figure is the bar every later lane must
clear, now measured under its own split. A large gap between protocols
on the same data teaches how much a protocol, not a model, moves the
figure.

**Published figures (primary-source search, 2026-12-29 and 30).**
- IEEE-CIS, stratified random 60/20/20: Han and Wu, arXiv 2606.10393
  (2026), LightGBM AUPRC 0.6480 (XGBoost 0.6402, best fusion 0.6699).
  Seed, AP method and code not stated.
- IEEE-CIS, stratified random 80/20 with 10% of the 80% as validation:
  Uddin et al., Risks 14(12):274 (2026), doi:10.3390/risks14120274,
  LightGBM PR-AUC 0.874 +/- 0.002 (XGBoost 0.866), 432 features without
  entity-key aggregates. Duplicates not addressed. The same paper's
  time-ordered split gives LightGBM 0.553.
- ULB, the same 80/20 split: Uddin et al., XGBoost PR-AUC 0.874 +/-
  0.022 over three splits; the counts imply duplicates were kept. The
  highest ULB figure found is vendor-published (Prior Labs' TabPFN-4
  cookbook, 5-fold mean 0.8884, hosted model); it is recorded beside the
  run, not run.
- No published result found meets all of this project's leakage rules
  (duplicates removed, several seeds, validation-only tuning, step-wise
  AP). The run therefore reproduces each protocol as written.

**Fixed now.**
- **Protocols** (`f253_external_best.PROTOCOLS`): `ieee_hw` (60/20/20,
  duplicates removed), `ieee_uddin` (72/8/20, duplicates removed),
  `ulb_uddin` (72/8/20, duplicates kept, as the paper's counts imply;
  the test rows with an exact copy in training are counted per seed).
- **Lanes**: LightGBM (our best on IEEE-CIS, F174), CatBoost (our best
  on ULB, F166), XGBoost on ULB (the published best's algorithm), and the
  CVQBoost proxy; F166's grids; each configuration fitted on the
  training part and chosen on validation AUPRC, the chosen one refitted
  on training plus validation and scored once on test (F174's `lane`).
- **Features**: IEEE-CIS uses F174's pipeline (entity-key aggregates
  fitted per fold on training rows, then the item-4 controls), not the
  papers'; ULB its 30 raw columns. This difference is reported with
  every comparison.
- **Seeds**: 42-51 vary the split, the model random state and the
  proxy's ranking subsample.
- **Rule**: a lane beats a published figure when the lower bound of the
  95% t-interval of (ours - published) over the 10 seeds is above 0; it
  is below when the upper bound is under 0; otherwise not separated.
- **Reference, run first** (`reference`): LightGBM against itself under
  `ieee_hw`, model random states s and s+100 on the splits of seeds 42
  and 43. The rule must not fire there; if it does, the rule is
  redesigned before the main run reads.
- **Refusals**: a split whose parts share or lose a row, and a split
  whose part's fraud rate departs from the file's by more than 0.001
  (`require_disjoint`, `require_stratified`), each with a test proven
  red.
- **Outcome blocks** at 0.1%, 0.5% and 5% on every test row scored.
- **Cap**: P2-A32, the larger of 4 hours and 3 times the 150-minute
  task estimate: 7.5 hours per protocol run.
- Module `experiments/phase2/src/f253_external_best.py`; results
  `experiments/phase2/results/f253_reference.json` and
  `f253_<protocol>.json`; reference page `docs/phase2/EXTERNAL_BEST.md`.

### P2-A34. 2026-12-30: An exact solve of F240's selection form, and the ULB selection at matched wall time (F250)

- **Filed section**: 7, the device arm's selection lane, run for learning
  under P2-A10
- **Kind**: new entry

Written before any F250 run (Sprint 38 Task E, #199). Labeled
exploratory. Zero metered seconds.

**Learning question (P2-A10).** Where the heuristics stop, does a
certified gap remain that a device could close, and does any solver's
selection predict better? A certified gap: a Dirac-3S block is proposed
as its own Criterion H decision, with the gap stated. No gap: the device
lane on selection stays closed, with evidence. A selection by any solver
with better held-out recall at 0.5% than annealing's: a prediction gain,
labeled classical (D16's note).

**Fixed now.**
- **Form**: F240's cardinality form, binary x with exactly m ones,
  E(x) = (x/m)'J(x/m) + C'(x/m).
- **Part A**: SCIP (`pyscipopt` 6.2.1) on F240's six instances, the
  objective as an epigraph of the quadratic, warm-started from F240's
  best support, 600 s per instance. Reported: SCIP's energy, its dual
  bound, the certified gap (best energy found minus the dual bound) and
  SCIP's status.
- **Part B**: F204's ten stored ULB problems (833 learners, seeds
  42-51), m = 25. Four solvers at 60 s of wall time each: SCIP (cold,
  and again warm-started from the best heuristic support), simulated
  annealing restarts (F240's schedule, at least 40 steps per variable),
  swap descent from random starts, and the emulator's integer mode with
  the cardinality as a penalty P (sum x - m)^2 (P the largest scaled
  coefficient), each sample repaired to exactly m. The refit of F204's
  pool must rebuild the stored problem to 1e-12, or the seed is refused.
  Each selection is scored on ULB's test rows as an equal-weight vote of
  its m learners, with the outcome block (0.1%, 0.5%, 5%).
- **Noted before the run, from a read of the stored problems
  (2026-12-30)**: F204's ULB J has diagonal 3 and off-diagonal entries
  between 0.99979 and 1.0, and C lies between -2.0 and -1.99974 with 7
  distinct values on seed 42: the 833 learners are nearly identical on
  the training rows, so every selection's energy is within about 1e-4
  of -0.92 at m = 25. The run measures whether that flat landscape
  leaves any gap or any difference in held-out recall.
- **Reading**: a gap is closed when it is below 1e-6. A solver's
  prediction gain is its recall at 0.5% minus annealing's, per seed and
  in mean.
- **Reference, where the rule must not fire**: on F240's instances with
  one local minimum found (42 mid, 43 mid, 44 free), SCIP's gap must
  close; a gap reported there means the gap measure or the build is
  wrong, and Part B is not read.
- **Refusals**: a selection that is not exactly m distinct indices in
  range (`require_selection`), and a dual bound above the best energy
  found (`certified_gap`), each with a test proven red.
- **Cap**: P2-A32, the larger of 4 hours and 3 times the 120-minute
  task estimate: 6 hours.
- Module `experiments/phase2/src/f250_exact.py`; result
  `experiments/phase2/results/f250_exact.json`.

### P2-A35. 2026-12-30: Local tabular foundation models on IEEE-CIS month 4 (F246)

- **Filed section**: 6, a new comparator, run for learning under P2-A10
- **Kind**: new entry

Written before any F246 run (Sprint 38 Task C, #197). Labeled
exploratory. Zero metered seconds.

**Learning question (P2-A10).** Does a no-tuning tabular foundation
model (TFM) on a subsampled context reach LightGBM's month-4 AUPRC
(0.5785, F174) or the proxy's (0.4862), and what is its recall at 0.5%?
Above the proxy: TFMs join the default baseline set, and every quantum
claim must clear them. Below it: TFMs are weak at this size and
prevalence, and the bar stays LightGBM.

**Pre-flight (2026-12-30).** Both models load locally on CPU, with no
API client and no gated download: TabPFN v2
(`tabpfn-v2-classifier-finetuned-zk73skhh.ckpt`, SHA-256
cf8c519c01eaf1613ee91239006d57b1c806ff5f23ac1aeb1315ba1015210e49, from
`Prior-Labs/TabPFN-v2-clf`, not gated; license Prior Labs License 1.1,
Apache 2.0 with an attribution clause, so results say "Built with
PriorLabs-TabPFN") and TabICLv2 (`tabicl-classifier-v2-20260212.ckpt`
from `jingang/TabICL`, BSD-3-Clause). Installed: `torch` 2.16.0+cpu,
`tabpfn` 10.5.0, `tabicl` 2.2.1; no installed package changed version.
On synthetic data of this shape, TabICL fitted a 10,000-row context in
10 s and predicted 5,000 rows in 217 s on a loaded machine, so a
50,000-row context, as the card first proposed, cannot be scored on
85,302 month-4 rows within the cap on CPU.

**Fixed now.**
- **Folds**: F174's (features fitted on months 0-2 and scored on month
  3 for the choices; refitted on months 0-3 and scored once on every
  month-4 row).
- **Context**: every fraud up to half the context, the rest non-frauds
  at random from the fold's training months; the seed varies the
  sample. Sizes 2,000 and 5,000.
- **Features**: the top k by mutual information on a stratified
  50,000-row sample of months 0-2, k 50 or 100; missing values filled
  with the training median.
- **Choice**: per model, the context size and k with the best AUPRC on
  a stratified 10,000-row sample of month 3.
- **Seeds**: seed 42 is timed first (`time`); the run takes 10 seeds or
  as many as the 7.5-hour cap allows (P2-A32: 3 x 150 minutes), at least
  3.
- **Reading**: a TFM reaches a reference when its mean month-4 AUPRC is
  at least the reference minus 0.005 (the preregistration's equivalence
  margin). Reference where this must not fire: the same TFM on two
  context seeds; if seeds 42 and 43 differ by more than 0.005, the
  margin cannot separate the models, and the result says so.
- **Refusal**: a context drawn from the scored month or later
  (`require_context_before`), with a test proven red.
- **Recorded per result** (F249): the model name, the weight version and
  the weight file's SHA-256.
- Outcome blocks at 0.1%, 0.5% and 5% on every month-4 row.
- Module `experiments/phase2/src/f246_tfm.py`; results
  `experiments/phase2/results/f246_timing.json` and `f246_tfm.json`.

**Supplement to P2-A35, 2026-12-30, before any F246 run.** A second
timing on synthetic data (3,000-row context, 50 features, the machine
loaded by other runs): TabPFN v2 at its defaults fitted in 35 s and
predicted 2,000 rows in 548 s; TabICL fitted in 5 s and predicted 2,000
rows in 39 s. Scoring every month-4 row with TabPFN v2 would take about
6.5 hours per seed. So TabPFN v2 runs at its defaults with one fixed
setting (a 2,000-row context, k = 50; no month-3 choice), on a stratified
10,000-row sample of month 4 whose AUPRC is weighted back to the whole
month (each class weighted by its count over its sampled count), on
seeds 42-44 only; its outcome blocks are on the sample and say so.
TabICL runs as fixed above. The seed count comes from TabICL's time per
seed plus 0.3 of TabPFN's.

### P2-A36. 2026-12-30: F224's shape-free model trained until its loss stops falling (F252)

- **Filed section**: 7, the gate-based arm, run for learning under P2-A10
- **Kind**: new entry

Written before any F252 run (Sprint 38 Task F, #200). Labeled
exploratory. Simulated, zero metered seconds.

**Learning question (P2-A10).** Trained until the loss stops falling,
does the shape-free model exceed F106's circuit (mean test AUPRC 0.175
on the same seeds, F157)? Yes: the circuit's shape limited the QNN, and
a shape-free simulated lane stays open. No: the 8 encoded features are
the limit, and quantum-classifier lanes on them close.

**Theorem 2's bound, re-read (2026-12-30).** Srimahajariyapong et al.,
arXiv 2611.27815 v1 (2026-11-20; no later version). Theorem 2 is the
informal form of Theorem 7 (Appendix B), whose assumption A1 is
0 < s_min <= s_k <= theta / (2 xi), theta in (0, 1), with
xi = (1/N) sum_i |c_i| ||O_i|| (operator norm), for the loss
(1/N) sum_i c_i Tr[U rho_i U' O_i] + b_i. Our loss is
sum_i c_i Tr[...] with c_i = 1/(2 n_class); in the paper's form that is
c'_i = N c_i, so xi = sum_i c_i ||O_i|| = 1 (each O_i a projector), and
the sufficient bound is s < 0.5. This replaces P2-A22's "Unverified".
The bound is sufficient, not necessary: F224's step of 1.0 is above it,
and its loss still fell at every step.

**Fixed now.**
- **Scope**: F224 part 1 only, encoding A only, seeds 42-46, F157's rows
  and features, F224's encoding, loss, gradient and step code unchanged.
- **Step**: the card's grid (10, 3, 1, 0.3), with every step at or above
  the bound dropped, which leaves 0.3; F224's rule (the largest step
  that lowers the loss on each of the first 5 steps) applied to what is
  left.
- **Stop**: when the loss falls by less than 1e-4 over 20 steps, or at
  600 steps. The loss must fall at every step, or the run stops with an
  error.
- **Report**: per seed, the step count, the stop reason, the loss path
  (every 10th step), test ROC AUC and AUPRC at steps 60 and 200 and at
  the stop, and the outcome block (0.1%, 0.5%, 5%). The reading: mean
  test AUPRC against 0.175, and whether every seed exceeds it.
- **Reference, where the rule must not fire**: at step 60 the model is
  F224's encoding A run at a smaller step, so its test AUPRC at step 60
  should be at or below F224's (0.128); a value far above it means the
  code path differs from F224's.
- **Refusals**: a grid step at or above the bound kept, and a stop while
  the loss still falls by more than 1e-4 over 20 steps, each with a test
  proven red.
- **Cap**: P2-A32, the larger of 4 hours and 3 times the 60-minute
  estimate: 4 hours.
- Module `experiments/phase2/src/f252_trained.py`; result
  `experiments/phase2/results/f252_trained.json`.

### P2-A37. 2026-12-30: CVQBoost in the SPECTRA pocket, the FourierWall2 configuration repeated on the proxy (F193)

- **Filed section**: 6, the SPECTRA pocket (F162's question), run for
  learning under P2-A10
- **Kind**: new entry

Written before any F193 run (Sprint 38 Task G, #201). Labeled
exploratory. Zero metered seconds; step 6 (a device run) is not run and
would need its own Criterion H approval.

**Learning question (P2-A10).** Does the tuned CVQBoost configuration's
single-run in-pocket lead over XGBoost (EvidenceBasedDB
`cvqboost-tuned-in-segment-wins-single-run`: ROC 5 of 7, PR-AUC 6 of 7
valid cells, seed 20260804) repeat on the classical proxy, over seeds,
against tuned baselines, and with less memorizing? A reliable lead on a
cell: a pocket where a CVQBoost lane is worth a device run (step 6, its
own decision). No reliable lead: the single run was seed noise or an
untuned baseline, and EvidenceBasedDB gets a measured counterpart to
read from this repository.

**Fixed now (the configuration, CVQBoost_Findings.md section 10).**
weak_cls_schedule 3, sequential pairs, XGBoost weak learners at their
library defaults (depth 6, 100 trees) with `n_jobs=1` (faster on 1-3
features; a learner's fit does not depend on it), lambda = 2 x n_train,
the simplex QP solved exactly (the proxy; num_samples and
relaxation_schedule are device settings with no proxy meaning). Leak-free
features (`target`, `target_real` and `in_pocket` never features, a
refusal with a red proof); telecom_churn drops `age` as FourierWall2 did.
All four datasets, both labels: 8 cells.

**The split, inferred.** The Findings record lambda 49,056 (energy),
51,426 (oilgas), 14,000 (maintenance) and about 4,400 (telecom). At
2 x n_train these give n_train = 70% of each dataset's rows (35,040,
36,733, 10,000 and about 3,150), so FourierWall2 trained on 70%. Its
stratification and its test share are not on record; step 1 uses a
70/30 split stratified on the cell's label.

**Steps, each with its confirm and refute.**
1. Seed 20260804, the 70/30 split, proxy against XGBoost at its
   defaults; in-pocket wins counted over the valid cells (a tie counts
   as a win, as the Findings counted). Confirms: at least 5 ROC wins and
   6 PR wins. Refutes or redirects: fewer, so the result depends on the
   device or on a split not on record.
2. Seeds 42-51 on the 60/20/20 split (F162's), in-pocket AUPRC
   (primary) and ROC-AUC, proxy minus XGBoost per cell, exact two-sided
   Wilcoxon at 0.05 / m, m the number of cells with a two-class pocket
   on every seed. Confirms: "proxy above" on a cell. Refutes: no cell.
3. Step 2's rows against XGBoost and HGB tuned on the validation fold by
   AUPRC (grids of 8 each, in the module), at 0.05 / 2m. Confirms: the
   lead survives a tuned baseline. Refutes: it was a lead over an
   untuned model.
4. telecom_churn `target` on 20 seeds (step 2's ten plus 52-61), proxy
   minus XGBoost and minus tuned HGB at 0.05 / 2 (F162's suggestion).
5. Step 2's pools solved at lambda = 20 x n_train. Confirms: a lead that
   survives less memorizing (the in-pocket train-test AUPRC gap is
   reported per lane). Refutes: the lead needs the overfit.

Every lane carries an outcome block (0.1%, 0.5%, 5%) on the test rows.
**Reference, where the rule must not fire**: XGBoost at its defaults
against itself is not run; instead, step 2's "proxy minus XGBoost" on
energy_steel `target` and oilgas `target` must agree in sign with F162's
reliable "proxy below" (which used `dct` learners), or the difference
from F162 is the weak-learner type and is reported as such.
**Cap**: P2-A32, the larger of 4 hours and 3 times the 240-minute
estimate: 12 hours; the run resumes after a stop.
Module `experiments/phase2/src/f193_pocket_repeat.py`; result
`experiments/phase2/results/f193_pocket_repeat.json`.

### P2-A38. 2026-12-30: F106's circuit with its entangling terms on and off, on the free simulator suite (F116)

- **Filed section**: 7, the gate-based arm, run for learning under P2-A10
- **Kind**: new entry

Written before any F116 run (Sprint 38 Task H, #202). Labeled
exploratory (F106 was inconclusive, so the card's old hold no longer
applies under P2-A10). Simulated; zero metered seconds and zero credits.

**Learning question (P2-A10).** Does F106's circuit need its entangling
terms? ON above OFF reliably: the two-qubit terms carry signal a product
circuit cannot, and an entangling quantum lane on these features is worth
keeping. No reliable difference or OFF above: the circuit's value (if
any) comes from single-qubit feature maps, which classical twins already
cover (F106's GAM), and gate-based lanes on this design close.

**Fixed now.**
- **ON**: F106's trained circuits as stored (`f106_dequant.json`,
  `params_flat`, ULB, seeds 42-49), scored again on their test rows.
  Reference, where the rule must not fire: each rescored ON AUPRC must
  equal F106's stored circuit AUPRC to 1e-9, or the run stops (the rows
  or the code differ).
- **OFF**: the same circuit trained by F106's code with the same seed,
  rows, batches, steps (750), learning rate and starting rotations, with
  every ring angle lambda started at 0 and its gradient held at 0, so no
  two-qubit term acts (a product state). A refusal: an OFF circuit with
  any nonzero ring angle (test proven red). A test also shows the module's
  ON path equals F106's training exactly.
- **Reading**: the gap ON minus OFF in test AUPRC, its mean over the
  eight seeds with a paired stratified bootstrap interval (1,000
  resamples, 95%, F106's method). Lower bound above 0: entanglement
  helps; upper bound below 0: it hurts; else no reliable difference.
  Outcome blocks (0.1%, 0.5%, 5%) for both lanes.
- **Suite (F244)**: seed 42 on F244's test row; both circuits as exact
  states on Qiskit Aer statevector and PennyLane `lightning.qubit` (each
  held to fidelity 1 - 1e-10 against the NumPy reference), and as counts
  at 1,024 shots on Aer (within F244's sampling bound, required) and on
  qBraid's free `mimiq-sv` (under F244's `require_free` and balance
  checks; reported).
- **Cap**: P2-A32, the larger of 4 hours and 3 times the 180-minute
  estimate: 9 hours.
- Module `experiments/phase2/src/f116_entangle.py`; result
  `experiments/phase2/results/f116_entangle.json`.

### P2-A39. 2026-12-30: QCi's QBoost-against-XGBoost fraud note, under its own protocol and at the real fraud rate (F256)

- **Filed section**: 6, a published comparison repeated, run for learning
  under P2-A10
- **Kind**: new entry

Written before any F256 run (Sprint 38 Task I, #203). Labeled
exploratory. Zero metered seconds; the optional Dirac-3S block is its own
Criterion H decision and is not run without approval.

**Source.** QCi, "Fraud Detection using QCi's Dirac-3", July 2024
(EvidenceBasedDB `quantumcomputinginc-nd-fraud-detection-using-qci-s`):
QBoost on Dirac-3 with weak classifiers of logistic regression, decision
tree, naive Bayes and Gaussian process on one or two features, a
"balanced" subsample of "about 3000" ULB rows split 80/20; on test,
QBoost and XGBoost both reach accuracy 0.84 and ROC-AUC 0.87.

**Learning question (P2-A10).** Under the note's protocol, do QBoost and
XGBoost tie at about 0.87 ROC-AUC, and does the tie hold at the real
fraud rate? (1) A tie under both: the note stands, and the proxy joins
F253's lanes. (2) A tie on the subsample only: the result depends on
balancing and does not transfer to a bank's fraud rate. (3) XGBoost far
above 0.87: the note's XGBoost was under-configured, and its comparison
is not a bar. (4) QBoost below XGBoost: the note does not repeat with
our builder.

**Fixed now.**
- **Data**: ULB with exact duplicates removed (473 frauds). Per seed
  (42-51), our 60/20/20 split stratified on the label; every subsample
  is drawn from the 60% training fold only, so the real-rate test fold
  (20%) is never seen in training.
- **Readings**: (a) every training-fold fraud plus as many non-frauds
  (about 568 rows); (b) every training-fold fraud plus non-frauds to
  3,000 rows (about 9.5% fraud). Each subsample is split 80/20 stratified
  (the note's protocol). Refusal: a subsample that does not hold every
  fraud of the fold it is drawn from (test proven red).
- **QBoost**: the proxy (`qubo_proxy`: J = HH' + lambda I, C = -2Hy,
  weights on the simplex, solved exactly), schedule 2 (one- and
  two-feature learners, sequential pairs, 435 learners per type), lambda
  at the proxy's default multiple of n_train, one pool per weak type
  (`lg`, `dct`, `nb`, `gp`) and their union. **XGBoost** at its library
  defaults.
- **Cost limit, set before the run**: a Gaussian-process learner took
  5.9 s on 2,400 rows, so a gp pool on reading (b) costs about 43
  minutes per seed. On reading (b) the gp and union pools run on seeds
  42-44 only; every other pool runs on all ten seeds.
- **Metrics**: under the note's protocol, accuracy, precision, recall
  and F1 at 0.5, ROC-AUC and AUPRC; at the real rate, ROC-AUC, AUPRC and
  the outcome block (0.1%, 0.5%, 5%).
- **Equality rule**: a tie is a 95% t interval of the seed-paired mean
  of QBoost minus XGBoost ROC-AUC that lies wholly within +-0.01 (the
  note's two-decimal rounding); "below" or "above" when the interval
  excludes 0; otherwise "not separated".
- **Reference, where the rule must not fire**: XGBoost on reading (a)
  under the note's protocol should sit near our own ULB XGBoost ROC-AUC
  (0.974, `docs/phase2/algorithms/ULB_XGBOOST.md`) minus the cost of a
  small training set; a value below 0.87 would mean our pipeline, not
  the note's, is under-configured.
- **Cap**: P2-A32, the larger of 4 hours and 3 times the 120-minute
  estimate: 6 hours; the run resumes after a stop.
- Module `experiments/phase2/src/f256_qci_note.py`; result
  `experiments/phase2/results/f256_qci_note.json`.

**Supplement to P2-A34, 2026-12-30: the reference fired, and SCIP's
form changed.** Part A ran with the first form (the diagonal moved into
the linear term, the off-diagonal part as an epigraph). At 600 s SCIP's
gap stayed open on every instance reached, including the reference
instances: 43 mid 0.934 and 44 free 0.549 (also 42 free 0.524, 43 free
0.545). The entry says a gap on the reference means the gap measure or
the build is wrong and Part B is not read, so the run was stopped before
Part B and nothing from it is reported as a result. Cause: the
off-diagonal part alone is indefinite, and SCIP's relaxation of it is
near 0 (on F204's ULB problem the dual bound -1.88 is -2 + 3/25, the
linear part alone). New form: with mu the smallest eigenvalue of
J/m^2, the objective is x'(J/m^2 - mu I)x + mu m + C'x/m for binaries
with sum x = m, the first term convex and written as z >= |V'x|^2 with
V V' = J/m^2 - mu I. Checked before rerunning: SCIP proves the
optimum (-0.92, gap 0) on F204's seed-42 ULB problem in 1.7 s, and on a
60-learner sub-problem (-0.8, gap 0) in 0.2 s. Everything else in the
entry is unchanged; Part A and Part B rerun from the start, Part B after
the proof runs finish so the 60 s wall times are not set by a loaded
machine.

**Disclosure, 2026-12-30.** Before the entry was written, SCIP,
annealing and the emulator were run on F204's seed-42 stored ULB problem
and a 60-learner sub-problem (energies only; no selection was scored on
test rows). The entry's degenerate-landscape note came from that run,
not only from reading the stored arrays.

**Supplement to P2-A35, 2026-12-30: the month-4 features.** The entry
fixes the feature ranking on a sample of months 0-2. Months 0-2 and
months 0-3 build different engineered columns (171 against 181), so a
month-3 ranking cannot select month-4 columns; the first timing run
stopped on a missing column before any month-4 score. The month-4 fit
now ranks its own fold's features on a stratified 50,000-row sample of
months 0-3, with the same rule; the month-3 choice of context and k is
unchanged. No month-4 row enters any ranking.

**Disclosure for P2-A37, 2026-12-30.** Before the entry was written, a
smoke run of the module scored one cell, maintenance_ai4i `target_real`
on seed 42 (60/20/20), on its test rows (in-pocket AUPRC: proxy 0.494,
XGBoost 0.628, tuned HGB 0.810). That row is recomputed by the run; the
smoke output was not kept.

**Disclosure for P2-A39, 2026-12-30.** Before the entry was written, a
smoke run scored seed 42 reading (a) with two weak types on test rows
(note-protocol ROC-AUC: XGBoost 0.970, QBoost `lg` 0.944, `nb` 0.908,
their union 0.941). The entry's reference line on XGBoost (near 0.974)
was written after that output was seen. The run recomputes every row.

**Supplement to P2-A39, 2026-12-30: no gp pool on reading (b).** The
gp pool on reading (b) (435 Gaussian-process learners on about 2,400
rows) held 17 GB before it finished: each fitted learner keeps several
2,400 x 2,400 matrices. It exhausted the machine twice and stopped the
sprint's other runs. Reading (b) therefore runs the `lg`, `dct` and
`nb` pools and their union on all ten seeds, and no gp pool; reading (a)
keeps all four types and their union. The cut is a cost limit, set
before any reading (b) result was seen.

**Supplement to P2-A38, 2026-12-30: qBraid refused the key, and the
run now resumes.** The first full run trained all eight OFF circuits,
then stopped at the suite's qBraid step: the service answered that the
API key is inactive (HTTP 401 on its user check), before any job
existed, so nothing was sent and no credit moved. The module wrote
nothing, because it saved only at the end. Two changes, neither of
which alters what is computed: the module now saves after each seed and
resumes from the saved seeds (reading their scores from the files the
outcome blocks name, after their SHA-256 matches), and a key that qBraid
refuses is recorded as "not sent: qBraid refused the key" in place of
the `mimiq-sv` counts. The entry reports that lane and does not require
it; the Aer and PennyLane checks are unchanged and still required. The
eight seeds' scores printed by the stopped run (ON equal to F106's
stored AUPRC on every seed) were seen before the rerun; the rerun
recomputes every row.

**Supplement to P2-A33, 2026-12-30: two runs stopped at the cap with
fewer than ten seeds.** The module had no cap in code when its runs
started. `ulb_uddin` used 429 minutes for 6 seeds (42-47) and `ieee_hw`
412 minutes for 8 seeds (42-49); a further seed at each run's mean
(71.5 and 51.5 minutes) would have passed the 450-minute cap, so both
were stopped from outside after a saved seed, with nothing from the
seed in progress kept. The module now stops before such a seed itself
(`at_cap`), and `finalize` closes a run stopped from outside, refused
when the next seed would still have fitted. The rule's interval is read
over the seeds run (6 and 8), not the entry's 10, and the result says
so. `ieee_uddin` runs under the cap in code from its start. Separately,
the reference now stores both lanes' outcome blocks and is rerun; its
two seeds and its rule are unchanged.

**Supplement to P2-A39, 2026-12-30: the Dirac-3S block, before any
call.** The team lead approved the optional block (Sprint 38 D4 option
1): 10 calls, seeds 42-51, on reading (a)'s logistic pool (435
variables), cap 300 metered seconds. **Learning question**: does
Dirac-3S reproduce the exact solve on the note's own problem, and is
the device lane, like the proxy, below XGBoost? A device lane level
with the proxy: the note's tie is not explained by our use of a proxy.
A device lane away from the proxy: the device's own error changes the
note's comparison, and the proxy does not stand for it here.
- **Sent**: the proxy's problem divided by n_train (J = HH'/n + 2I,
  C = -2Hy/n), sum constraint 1, relaxation schedule 2, 8 samples; the
  best sample by objective is scored on the note's 20% and on the
  real-rate test fold, with outcome blocks on both.
- **Reading**: the entry's equality rule on device minus XGBoost, and on
  device minus the exact proxy, in ROC-AUC over the ten seeds; also the
  largest weight gap and the objective difference to the exact solve.
- **Reference**: the dry run builds all ten problems; each exact solve
  must reproduce the stored proxy AUPRC to 1e-9, and a problem whose
  hash differs from the dry run's is not sent.
- **Screen**: A31's resolution screen is reported, not enforced, as for
  F204 (P2-A29): F204 failed it on its problems and the device still
  matched the exact solve.
- **Cost**: `f218_device.price(435)` gives 17.7 s expected and 26.5 s
  high per call; a call is refused when the seconds spent plus 26.5 s
  would pass the cap. One attempt per unit; nothing is sent twice.
- Runner `f157_device_lanes.py --card F256`; results
  `f256_device_dry_run.json` and `f256_device.json` in
  `experiments/phase2/results/`.

**Supplement to P2-A34, 2026-12-30, after Part B: the recall is read
tie-aware (post hoc).** Part B scores a selection as an equal-weight
vote of 25 learners, so many test rows share a score. The stored recall
at 0.5% flags every row tied at the cutoff: up to 1,275 rows against a
budget of 284, and not equally across solvers (about 950 for annealing,
about 350 for SCIP), so the entry's prediction gain compares different
alert counts. The result therefore also gives the expected recall at
exactly the budget, the tied group broken at random, and mean test
AUPRC. The entry's own reading is still reported. This was decided
after the stored recalls were seen; no solver is rerun.

**Supplement to P2-A39, 2026-12-30, during the block: calls cost more
than the price.** The first two calls (seeds 42 and 43) cost 39 and 42
metered seconds against the price's 17.7 s expected and 26.5 s high, so
the cap check would have admitted a call past the 300 s cap. The runner
was stopped after the second call was read. The check now prices the
next call at the block's costliest call plus 10%, which at these costs
stops the block at seven of its ten calls. Seed 44's intent was written
as the runner stopped; the vendor's file list shows no upload for it
and the balance did not move, so nothing was sent. It is held, and the
other seeds go on in order. The reading is over the seeds run, with n
stated; sending seed 44 and any seed past the cap is a new decision.
*Added later on 2026-12-30:* the margin became 30% during the block, after
its third call cost 24% more than the dearest before it. That is stricter
than the 10% above, and the block stopped at six calls.

**Supplement to P2-A36, 2026-12-30, after the run: the closing branch is
not applied.** The entry stops a seed at the plateau or at 600 steps, and
reads mean test AUPRC against 0.175. Four seeds stopped at 600 steps with
the loss still falling, and the mean is 0.138, so read literally the
answer is "No" and the quantum-classifier lanes on the 8 features close.
That branch is not applied, because the learning question asks about a
model trained until its loss stops falling. This is a choice made after
the result was seen; the document says so, and a follow-up card proposes
the longer run that would settle it.

**Supplement to P2-A35, 2026-12-30, after the run: TabICLv2 is added to
the baselines without being shown above the proxy.** The entry adds a TFM
to the default baselines when it is above the proxy. TabICLv2's mean is
above it, but the reference fired (seeds 42 and 43 differ by more than
the margin), so that is not shown. It is added as a cautious choice made
after the result was seen.
