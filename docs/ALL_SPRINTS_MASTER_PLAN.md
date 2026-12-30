# All Sprints Master Plan

Adapted 2026-08-30 from spamfilter-multi's ALL_SPRINTS_MASTER_PLAN.md structure. This document is IN THE REPOSITORY and persists across conversations. Read it before every sprint (Phase 1/2), update it after every sprint (Phase 7.7/8.2).

## Maintenance Guide

- **After each sprint (Phase 7.7 / 8.2)**: update "Last Completed Sprint"; add the sprint's row to "Past Sprint Summary" once its SUMMARY doc exists; prune shipped items from "Next Sprint Candidates"; add retro Category-14 items with new F#s.
- **During Sprint N+1 planning (Phase 3.2.1)**: create `docs/sprints/SPRINT_N_SUMMARY.md` for the just-finished sprint and link it here.
- **IDs**: F# for all features/process/tech-debt items; next available number; never reuse.
- **Estimates**: minutes/hours from recorded actuals; `[no-history]` where uncalibrated.
- `CHECKLIST-Phase2.md` is the LIVE deliverable ledger; this document is the sprint-scoping view over it. Keep them consistent; the checklist wins on deliverable truth, this file wins on sprint sequencing. (`CHECKLIST-Phase1.md` is the CLOSED Phase 1 record and is never updated. The repo-root `CHECKLIST.md` was split into three files on 2026-09-12; `CHECKLIST-Phase2-pre.md` was merged into `CHECKLIST-Phase2.md` and deleted on 2026-10-03, and items 5 and 6 of the six were corrected to match the filed proposal at the same time.)

## Past Sprint Summary

| Sprint | Summary doc | Status | Duration |
|---|---|---|---|
| 1 | docs/sprints/SPRINT_1_SUMMARY.md | [OK] Complete | ~1 day (Aug 30, 2026) |
| 2 | docs/sprints/SPRINT_2_SUMMARY.md | [OK] Complete | ~2 days (Aug 31 - Sep 2, 2026) |
| 3 | docs/sprints/SPRINT_3_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 2-3, 2026) |
| 4 | docs/sprints/SPRINT_4_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 3-4, 2026) |
| 5 | docs/sprints/SPRINT_5_SUMMARY.md | [OK] Complete | ~1 day (Sep 4, 2026) |
| 6 | docs/sprints/SPRINT_6_SUMMARY.md | [OK] Complete | ~1 day (Sep 5, 2026) |
| 7 | docs/sprints/SPRINT_7_SUMMARY.md | [OK] Complete | ~1 day (Sep 5, 2026) |
| 8 | docs/sprints/SPRINT_8_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 6-7, 2026) |
| 9 | docs/sprints/SPRINT_9_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 7-8, 2026) |
| 10 | docs/sprints/SPRINT_10_SUMMARY.md | [OK] Complete | ~1 day (Sep 9, 2026) |
| 11 | docs/sprints/SPRINT_11_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 9-10, 2026) |
| 12 | docs/sprints/SPRINT_12_SUMMARY.md | [OK] Complete | ~2.5 days (Sep 10-12, 2026) |
| 13 | docs/sprints/SPRINT_13_SUMMARY.md | [OK] Complete | ~1 day (Sep 12, 2026) |
| 14 | docs/sprints/SPRINT_14_SUMMARY.md | [OK] Complete | ~2 days (Sep 12-14, 2026) |
| 15 | docs/sprints/SPRINT_15_SUMMARY.md | [OK] Complete | ~1 day (Sep 16, 2026) |
| 16 | docs/sprints/SPRINT_16_SUMMARY.md | [OK] Complete | ~1.5 days (Sep 16-17, 2026) |
| 17 | docs/sprints/SPRINT_17_SUMMARY.md | [OK] Complete | ~1 day (Sep 19, 2026) |
| 18 | docs/sprints/SPRINT_18_SUMMARY.md | [OK] Complete | ~2 days (Sep 22-23, 2026) |
| 19 | docs/sprints/SPRINT_19_SUMMARY.md | [OK] Complete | ~7 days (Sep 23-30, 2026) |
| 20 | docs/sprints/SPRINT_20_SUMMARY.md | [OK] Complete | ~4 days (Sep 30 - Oct 4, 2026) |
| 21 | docs/sprints/SPRINT_21_SUMMARY.md | [OK] Complete | ~3 days (Oct 4 - Oct 6, 2026) |
| 22 | docs/sprints/SPRINT_22_SUMMARY.md | [OK] Complete | ~2 days (Oct 6 - Oct 7, 2026) |
| 23 | docs/sprints/SPRINT_23_SUMMARY.md | [OK] Complete (Tasks C and D done in the Phase 1 repository: `as-filed` tag at 4aa17d2, repository archived; verified 2026-10-13) | ~1 day (Oct 8, 2026) |
| 24 | docs/sprints/SPRINT_24_SUMMARY.md | [OK] Complete | ~2 days (Oct 9-10, 2026) |
| 25 | docs/sprints/SPRINT_25_SUMMARY.md | [OK] Complete | ~4 days (Oct 10-13, 2026) |
| 26 | docs/sprints/SPRINT_26_SUMMARY.md | [OK] Complete | ~5 days (Oct 13-17, 2026) |
| 27 | docs/sprints/SPRINT_27_SUMMARY.md | [OK] Complete | ~2 days (Oct 18-19, 2026) |
| 28 | docs/sprints/SPRINT_28_SUMMARY.md | [OK] Complete | ~4 days (Oct 22-25, 2026) |
| 29 | docs/sprints/SPRINT_29_SUMMARY.md | [OK] Complete | ~5 days (Oct 26-30, 2026) |
| 30 | docs/sprints/SPRINT_30_SUMMARY.md | [OK] Complete | ~6 days (Oct 30 - Nov 4, 2026) |
| 31 | docs/sprints/SPRINT_31_SUMMARY.md | [OK] Complete | ~4 days (Nov 4 - Nov 7, 2026) |
| 32 | docs/sprints/SPRINT_32_SUMMARY.md | [OK] Complete | ~9 days (Nov 8 - Nov 16, 2026) |
| 33 | docs/sprints/SPRINT_33_SUMMARY.md | [OK] Complete | ~3 days (Nov 16 - Nov 18, 2026) |
| 34 | docs/sprints/SPRINT_34_SUMMARY.md | [OK] Complete | ~5 days (Nov 21 - Nov 25, 2026) |
| 35 | docs/sprints/SPRINT_35_SUMMARY.md | [OK] Complete | ~3 days (Nov 28 - Nov 30, 2026) |
| 36 | docs/sprints/SPRINT_36_SUMMARY.md | [OK] Complete | ~9 days (Nov 30 - Dec 8, 2026) |
| 37 | docs/sprints/SPRINT_37_SUMMARY.md | [OK] Complete | ~9 days (Dec 9 - Dec 17, 2026) |

## Last Completed Sprint

**Sprint 37: S on a Later Month, Six Device Blocks, a Non-Convex
Problem, and a Free Gate Simulator Suite** (Dec 9 - Dec 17, 2026; PR
#173). Delivered **F238** (segment S on months 5 and 6: the acceptance
does not hold), **F204**, **F206**, **F208**, **F161** and **F143**
(five Dirac-3S blocks, 1,958 metered seconds, each approved first;
F205's dry run passed and its device block was not run, D9 option 2), **F240** (the non-convex cardinality form), **F221**, **F224**,
**F231**, **F207**, **F239** (the TFM intake; F246 and F249 carded),
**F237** (the recursive-grep hook), **F242** (document guards out of the
local gate), **F244** (the free full-gate simulator suite), **F245**
(circuit optimizers and the QML packages) and the learning documents'
next versions. Manual Validation: D16 option 1 (F250), D17 option 1
(F252), D18 option 1 (F253). Retrospective: i1 to i6 done (i1 as
P2-A32); i7 backlogged as F255. Records: `SPRINT_37_PLAN.md`,
`SPRINT_37_VALIDATION.md`, `SPRINT_37_DECISIONS.md`,
`SPRINT_37_RETROSPECTIVE.md`, `SPRINT_37_SUMMARY.md` (written at the
Sprint 38 refinement, 2026-12-26). Merged to develop by PR #173 and to
main by PR #193.

### Sprint 36: The Dirac-3S Run Beside the Emulator, and Three Gate
Simulators (Nov 30 - Dec 8, 2026; PR #170). Delivered **F222**
(`budget_met` and precision in every budget entry), **F229** (the
dynamic range of every stored device problem), **F233** (the PR 145
review's test-depth items), **F223** (P2-A13: the continuous form with
the native sum constraint, checked on the emulator), **F218** (the
Dirac-3S run, 43.0 metered seconds in 6 calls: the confirmatory test
not met, P2-A17; the problem is strictly convex, Unverified until
F240, so the run could not show an advantage), **F227** (proof mutations in memory), **F197**
(Experiment 5b, exploratory, P2-A16; card F238), **F210**
(`select_proofs.py --refusals`), **F236** (three gate simulators agree,
P2-A14; shot noise moves rank, not recall, P2-A15; F187 re-estimated),
and **F178** closed into a standing step of every sprint. Manual
Validation: A1 to A5 ok; D6 option 2 (the result rebuilt with relative
paths, and a guard); D7 option 1 (F240 carded). Retrospective: i2 to i5
and i7 done; i1 and i6 skipped and tracked. Records:
`SPRINT_36_PLAN.md`, `SPRINT_36_VALIDATION.md`,
`SPRINT_36_DECISIONS.md`, `SPRINT_36_RETROSPECTIVE.md`;
`SPRINT_36_SUMMARY.md` (written 2026-12-09, at Sprint 37 refinement).
Released to `main` by PR #172.

### Sprint 35: The 5% Alert Budget and Experiment 3's Amendment (Nov 25
- Nov 30, 2026; PR #145). Delivered **F217** (the 5% alert budget in
the outcome block, P2-A9), **F220** (experiments run for what they
teach, P2-A10; the Phase 1 and 2 rules are chosen defaults), **F25 part
1** (P2-A11 and the integer-level emulator arm: worse than greedy on all
six instances, P2-A12; the rounding check found the 200:1 rounding kept
1 or 2 distinct off-diagonal values, `f25_rounding.json`, with a dated
correction under P2-A12), **F203** (Q, D and i stored in full, with a
guard), **F219** (the plan shown for approval), and **the F178
update**. Manual Validation: A1 and A4 ok; F224 carded (QML simulated
classically, for learning). Decisions: D3 option 1 (F222), D4 option 1
and D5 option 4 (F223: the best possible Dirac-3S run and the emulator
on exactly the same problem). Retrospective: i1 (`--reopen-task`), i5
and i6 done; F227-F229 and F231-F233 carded; i11 folded into F223; i2,
i8 and i13 skipped and tracked. Zero metered seconds. Records:
`SPRINT_35_PLAN.md`, `SPRINT_35_VALIDATION.md`,
`SPRINT_35_DECISIONS.md`, `SPRINT_35_RETROSPECTIVE.md`;
`SPRINT_35_SUMMARY.md` (written 2026-11-30, at Sprint 36 refinement).

### Sprint 34: After Filing, the Filed Text Kept and First Tested (Nov
22 - Nov 24, 2026; PR #134). Delivered **F201** (the 0.1% alert budget
in the outcome block), **F202** (`--base` compared by commit), **F102**
(the dated amendments file, entries P2-A1 to P2-A8; the sent text
restored as `PREREGISTRATION_SUBMITTED_2026-11-18.md`, a hash test of
the three copies, the hook on their paths and the tag
`phase2-prereg-filed` at b8e2c0e), **F200** (Experiment 3's release
rule met on 42/mid only, P2-A6 to P2-A8), **F198** (F188 extended,
`docs/phase2/F198_EXTENDED.md`), **F197** (Experiment 5b's entry and
saturation check, P2-A3 and P2-A5), the **F157** split into F204-F208,
and **the F178 update** (learning documents 1.7, 1.6 and 1.6).
Manual Validation: F25 released (D8 option 1: amendment, F104's gate,
the two probes and the first run approved for Sprint 35); Experiment 5b
approved for Sprint 35 (D6 option 1); the tag hook only (D7 option 3).
Retrospective: i1, i2, i8 and i10 done; F210, F213-F216 carded; i3 and
i7 skipped and tracked. Zero metered seconds. Records:
`SPRINT_34_PLAN.md`, `SPRINT_34_VALIDATION.md`,
`SPRINT_34_DECISIONS.md`, `SPRINT_34_RETROSPECTIVE.md`,
`SPRINT_34_SUMMARY.md` (written 2026-11-25, at Sprint 35 refinement).
Main PR #144.

### Sprint 33: The Phase 2 Preregistration, Ready to File (Nov 16 - Nov
18, 2026; PR #122). Delivered **F13 and F102** (the PoC plan restated
for a filing without the brief; the preregistration ready to file, with
a drift guard of eleven terms) and **the F178 update** (learning
documents 1.6 and 1.5). Two outside reviews applied (D5, D6; D9's claim
audit, seven read-only reviews). D10: from filing on, recall at the 0.1%
budget is reported beside the 0.5% figure. D11: a hash test of the filed
text at filing. D12: Experiment 3's release rule is computed after
filing. The preregistration is marked FINAL, submitted for filing
2026-11-18, and copied byte for byte to
`experiments/phase2/PREREGISTRATION_FINAL.md`. Retrospective: i2 and i3
done (Task J), i1 tracked, i4 and i5 skipped. Zero metered seconds.
Moved to Sprint 34 (team lead): the filing venue, the lock step and
Experiment 3's release rule. Records: `SPRINT_33_PLAN.md`,
`SPRINT_33_VALIDATION.md`, `SPRINT_33_DECISIONS.md`,
`SPRINT_33_RETROSPECTIVE.md`, `SPRINT_33_SUMMARY.md` (written
2026-11-19, at Sprint 34 refinement). Main PR #133.

### Sprint 32: Close a Device Question, State Results in Dollars, Tighten
Two Guards (Nov 8 - Nov 16, 2026; PR #116). Delivered **F188, F181,
F185, F194 and the F178 update**, the F150 and F111 drafts updated (not
sent; D2 option 3), the Phase 5 fresh-eyes fixes, D4 (option 3: F25
stays on HOLD with F188's condition; F198 carded), the PR 116 review
fixes and retrospective i1 to i4 (i5 tracked, not done). Zero metered
seconds. F188: at 200:1 the rounded problem's best selection, scored on
the real problem, is worse than greedy on all six IEEE-CIS instances.
F185: at the 0.5% alert count, ranking by expected loss catches about
four times the fraud dollars on IEEE-CIS month 4. F181: the device guard
refuses Dirac-3 in every form, held, keyword and imported. F194: the
refusal gate measures branches. Records: `SPRINT_32_PLAN.md`,
`SPRINT_32_VALIDATION.md`, `SPRINT_32_DECISIONS.md`,
`SPRINT_32_RETROSPECTIVE.md`, `SPRINT_32_SUMMARY.md` (written
2026-11-16, at Sprint 33 refinement). Main PR #121.

### Sprint 31: Make Testing Fast and Sure, Then Read the Ceiling, the
Segments and Dirac-3S
(Nov 4 - Nov 7, 2026; PR #92). Delivered **F179,
F180, F177, F114, F157 (SPECTRA and QNN parts), F121 (Experiment 5),
F155, F95, F178, F13** and the pypdf bump, the Phase 5 fresh-eyes fixes,
the Manual Validation decisions (D16: the CI gate fails only on an
untested refusal; D17: the red proofs of changed files plus a 5% sample
in CI's full job; D18: cards F184-F192), F193 carded, the PR 92 review
fixes and retrospective i1, i2 and i3 (i4 to i7 skipped). 73.0 metered
seconds on Dirac-3S. F114: IEEE-CIS 0.0254 against an achieved 0.0293,
with the calibration warning; ULB not usable. F157: boosted trees first on
all four SPECTRA datasets, and the QNN circuit is dequantized on IEEE-CIS.
Experiment 5: no segment accepted. F155: 1,350 variables accepted. F95: no
evidence for schedule 4. Records: `SPRINT_31_PLAN.md`,
`SPRINT_31_VALIDATION.md`, `SPRINT_31_DECISIONS.md`,
`SPRINT_31_RETROSPECTIVE.md`, `SPRINT_31_SUMMARY.md` (written
2026-11-08, at Sprint 32 refinement). Main PR #109.

### Sprint 30: Measure the Work, Survive the Limits, Then Test the Ceiling
and the Room
(Oct 30 - Nov 4, 2026; PR #74, main PR #91). Delivered **F173, F175,
F168, F174, F176, F169, F170, F171, F172**, the Phase 5 fresh-eyes fixes,
the Manual Validation fixes (D8: TP, FP, TN and FN on the comparison
pages), the CI cut to a 3:08 push job with the red proofs in a full job
(D9), the PR 74 review fixes and retrospective IMP-1 to IMP-5 (D10, all
applied). F177 and F178 carded. Zero metered seconds. F174: on IEEE-CIS
month 4 the order by mean test AUPRC is LightGBM, HGB, CatBoost, XGBoost,
the proxy, SVM, logistic regression; four of six adjacent pairs differ
reliably. F176: below greedy on 3 of 6 IEEE-CIS instances, each by under
2e-05. F169: both plug-ins pass F108's rule. F170: the ULB frauds missed
by all sit among legitimate rows. F171: not shown, because 4 IEEE-CIS
families are compared with 12 ULB families. Records: `SPRINT_30_PLAN.md`,
`SPRINT_30_VALIDATION.md`, `SPRINT_30_DECISIONS.md`,
`SPRINT_30_RETROSPECTIVE.md`, `SPRINT_30_SUMMARY.md` (written at Sprint
31 planning).

### Sprint 29: Make the Tools Repeatable, Then Find the Best Each Model Can Do
(Oct 25 - Oct 30, 2026; PR #63). Delivered **F165, F159, F164, F156,
F160, F166, F158, F167** and the pypdf bump, the PR 63 review fixes
(`provenance.start` refuses a rerun over a recorded result before any
work), the decisions file rule (`SPRINT_n_DECISIONS.md`) and retrospective
IMP-1 to IMP-4 (F172 carded). F169, F170 and F171 carded at Manual
Validation. Zero metered seconds. F159: every parallel pool equals the
serial pool on the validation rows. F156: the Henze-Penrose bound fails,
so F114 stays blocked (F169 next). F160: Experiment 3 has room on
IEEE-CIS, so F25's design reopens there; no solver has yet beaten greedy.
F166: on ULB two adjacent pairs differ reliably (the CVQBoost proxy above
the linear SVM, the SVM above logistic regression). F158: the per-type
cascade is below one model. Records: `SPRINT_29_PLAN.md`,
`SPRINT_29_VALIDATION.md`, `SPRINT_29_DECISIONS.md`,
`SPRINT_29_RETROSPECTIVE.md`, `SPRINT_29_SUMMARY.md` (written at Sprint 30
planning).

### Sprint 28: Experiment Entries First, Then Their First Measurements
(Oct 22 - Oct 25, 2026; PR #46). Delivered **F154, F115, F151, F13
(skeleton), F114, F152, F153, F110, F111, F162**, F146 and F150 drafts,
the pypdf bump, D4 (every device job stored in full, every new result with
its provenance) and retrospective IMP-1, 2, 4, 5 and 6 (F164 carded).
Zero metered seconds. F151: `l2_regularization=1.0` alone stabilizes ULB's
HGB. F152: P1 holds on IEEE-CIS months 4 and 5. F153: the Experiment 3
proxy design fails on all six instances. F110: P1 is false; P2 holds at
833 variables. F111: the KNN lane is not consistent with 0.8108 under
either protocol. F114: still blocked. F162: inside the SPECTRA pocket the
proxy is not reliably above HGB or XGBoost on any cell. Records:
`SPRINT_28_PLAN.md`, `SPRINT_28_VALIDATION.md`,
`SPRINT_28_RETROSPECTIVE.md`, `SPRINT_28_SUMMARY.md` (written at
Sprint 29 planning).

### Sprint 27: Gates Before Reporting, and the Screens That Need No Device
(Oct 18 - Oct 19, 2026; PR #32, main PR #45). Delivered **F149, F104, F102 (section 7;
the card stays open), F112, F130, F103, F109, F6, F106, F107, F108**, an
F146 update (the QCi questions, sent by the team lead 2026-10-18) and
retrospective IMP-3, IMP-6 and IMP-7 (F151 carded). Zero metered seconds.
F112: P1 holds and P2 is equivalent within 0.005. F130: no lever beats HGB
on SPECTRA, and ULB's HGB comparator is unstable (F151). F103 passes on the
real target and the sparse pocket; the dense substrate misses (F150).
F109: the g4 prediction is not falsified. F6: pursue the gate-based arm in
simulation only. F106 is inconclusive. F107: about 10,000 shots per row or
more. F108: no ceiling method is validated. Records: `SPRINT_27_PLAN.md`,
`SPRINT_27_VALIDATION.md`, `SPRINT_27_RETROSPECTIVE.md`,
`SPRINT_27_SUMMARY.md` (written at Sprint 28 planning).

### Sprint 26: Reach Dirac-3S, Measure It, and Make the Proxy Repeatable
(Oct 13 - Oct 16, 2026; PR #21, main PR #31). Delivered **F141, F145, F144, F142, F147,
F126, F105** and two F146 updates (more than the two planned), Task I
(Decision 10: the cross-repo guard covers sibling Claude Code project
directories; EvidenceBasedDB is read freely), Decision 11 (Dirac-3S is the
Phase 2 default device) and retrospective IMP-1 to IMP-5. F142 spent 86.0
Dirac-3S seconds over 5 fits against about 172 planned: on B4 Dirac-3S
returned the reference optimum where Dirac-3 did not, with test AUPRC
unchanged. F144: Dirac-3 does not beat its own proxy on B2. F126's rule
fails. F105's harness passes every leakage audit; no score. Open: QCi
question A6 (output resolution), and F126 and F25 read against Dirac-3S.
Records: `SPRINT_26_PLAN.md`, `SPRINT_26_VALIDATION.md`,
`SPRINT_26_RETROSPECTIVE.md`, `SPRINT_26_SUMMARY.md`.

### Sprint 25: Learn the New Device, Then Build What Runs on Any Device
(Oct 10 - Oct 13, 2026; PR #12, main PR #20). Delivered **F138, F139, F102 (first
draft; the card stays open), F113, F29, F94**, Task G added at Manual
Validation (F146's document; F147 carded), and retrospective improvements
IMP-1 to IMP-4. 172 measured minutes against 750 estimated, zero metered
seconds. Dirac-3S needs a client bump to reach (F141) and a measured fit to
price (F142). F113 found nothing that supports a router; F29 closes; F94
found the training-fold Hamiltonian has many tied optima, so F25 must
choose its ridge weight and build on held-out predictions. F129 closed by
the team lead; F121 needs a new hold condition at Sprint 26 refinement.
Records: `SPRINT_25_PLAN.md`, `SPRINT_25_VALIDATION.md`,
`SPRINT_25_RETROSPECTIVE.md`, `SPRINT_25_SUMMARY.md`.

### Sprint 24: Close the Boundary, Fix the Tooling, Sweep the Lever (Oct 9 -
Oct 10, 2026; PR #2, the first sprint in this repository). Delivered
**F131, F136, F132, F134, F133, F135, F128, F137**, plus retrospective
improvements IMP-1 (one owner for the Dirac-3 balance) and IMP-4. 84
measured minutes against 290 estimated, zero metered seconds. **F128 fired
its premise falsifier**: no leaf value beats HGB with a CI excluding zero
on any dataset; F129 is re-scored at the next refinement. QCi loaded the
account on 2026-10-09 and announced Dirac-3S: F138 and F139 lead Sprint 25
and gate every Dirac-3 card. Records: `SPRINT_24_PLAN.md`,
`SPRINT_24_VALIDATION.md`, `SPRINT_24_RETROSPECTIVE.md` and
`SPRINT_24_SUMMARY.md` (written 2026-10-13, Sprint 25 Phase 3.2.1).

### Sprint 23: Restore the Repository as Filed** (Oct 8, 2026; ran in the
Phase 1 repository, PR #167 there, still draft). Delivered F127's Task A
(restore dry run) and Task B (the sprint record). Its record is on this
repository's `feature/20261007_Sprint_23` at c3d9ec3: plan, validation and
retrospective in `docs/sprints/`. **Tasks C and D (the restore commit and
the `as-filed` tag) ran in the Phase 1 repository**: the `as-filed` tag is
at 4aa17d2 and the repository is archived (verified read-only 2026-10-13).
Its three improvements are carded here as F134, F135 and F136.

Summary: `docs/sprints/SPRINT_23_SUMMARY.md` (written 2026-10-09, Sprint 24
Phase 3.2.1). Its issues #168-171 live in the Phase 1 repository and are
that session's to close; nothing here touches them.

### Sprint 22: Separate the Phases, Then Look for Better Numbers** (Oct 6 -
Oct 7, 2026; PR #159, main PR #166). Delivered **F123, IMP-3, F124, F17, F20, F125**.
256 minutes recorded against 980 estimated, zero metered seconds. The record
is `docs/sprints/SPRINT_22_SUMMARY.md`, with the retrospective and
`SPRINT_22_VALIDATION.md` beside it.

**F124's ranked list is approved and gates every device run**: leaf
regularization first, at parity with HGB on energy_steel only. **Phase 2
moves to its own private repository** (team lead, Manual Validation): F127
is first after the merge, and this repository is then restored as filed and
archived. B2's full device samples are not recoverable (QCi 404).

### Sprint 21: The SPECTRA Block, and a Bar That Can Read It (Oct 4 - Oct 6,
2026; PR #152). Delivered **F90, F100, F101, F122**. 454 minutes against 750
estimated, plus **653 metered seconds** (B5 13 + B4 640), reconciled against
the device balance, 1,675 s to 1,022 s. The record is
`docs/sprints/SPRINT_21_SUMMARY.md`.

**The H5 replication did not reproduce on the device.** The in-segment edge
against the matched control is negative on all 8 scoreable cells, and the
device matches its classical proxy within 0.0072 in-pocket AUPRC on every
cell. energy_steel is `unscoreable`: its matched control is infeasible. HGB
and GA2M beat the proxy on every cell (F100); `in_pocket` is predictable
from the phase features at AUC 0.93-0.99 (F101).

**F123 and F124 were registered by the team lead**: separating Phase 2 files
from Phase 1's, and researching what to try before any further Dirac-3 run.
Every open card that can spend device seconds depends on F124.

### Sprint 20: Make the Suite Readable Again (Sep 30 - Oct 4, 2026; PR #146
to develop, PR #151 to main). Delivered **F97, F93, F98, F99** in 161
minutes against 171, zero metered seconds. The suite went green in a
planning window for the first time, and the close-out hook can no longer be
silenced by a slow network. The record is `docs/sprints/SPRINT_20_SUMMARY.md`.

### Sprint 19: Send the QCi Package Clean (Sep 23-30, 2026; PR #141 to
develop, PR #145 to main). Delivered **F92**. **The package was SENT 2026-09-25
at 12:23 PM** -- that was the objective. Task C was not approved and became
F96, since closed as overtaken; a fresh-context review found fourteen
cross-document disagreements, eight fixed. Zero metered seconds. The record is
`docs/sprints/SPRINT_19_SUMMARY.md`, `SPRINT_19_RETROSPECTIVE.md` and
`SPRINT_19_VALIDATION.md`; this section only points at them.

**THE FOUR PACKAGE DOCUMENTS ARE NOW FINAL** (team lead, 2026-09-27) and will
never change again. The memo is preserved as its `.htm` export with the
`_files` sidecar and as `Phase 1 - QCi memo AS SENT 2026-09-25.md`; its
thirteen wording guards were retired because the draft they read was deleted.
The guards on `QCI_EQC_MODELS_FEEDBACK.md` and `HARDWARE_PLAN_PHASE_2.md`
are KEPT: both sources are present and green, and on frozen text those guards
are the only thing that would notice an accidental edit.

**Known and permanent: the schedule-4 gap.** The memo commits to a ~60 s
schedule-4 check against the 1,681 seconds then held; the attached hardware
plan does not mention it. Verified with `pypdf`: the sent PDF contains 1,681,
7,319, 7,500 and 9,000 and does not contain "schedule 4". Both documents are
final, so this is recorded rather than fixed.

Sprint 18: The First Phase 2 Evidence, and the Cost of the Ask (Sep 22-23,
2026; PR #139 to develop, PR #140 to main). Delivered **F87, F64, F88, F89**,
plus **F91** and a second integer probe round added mid-sprint. F2b deferred to
F90 before execution. The record is `docs/sprints/SPRINT_18_SUMMARY.md` and
`docs/sprints/SPRINT_18_RETROSPECTIVE.md`.

(Rolled 2026-09-23 in the Phase 8 sweep. This section had still described
Sprint 14 through four later sprints, because the Sprint 15, 16 and 17 sweeps
rolled `sprint_status.json` and not this heading. The Sprint 14 narrative that
stood here lives in SPRINT_14_SUMMARY.md.)

**What this document is, and is not** (team lead, 2026-09-15). The official
record of a sprint is five files: `SPRINT_n_PLAN.md`, the review/retrospective,
`SPRINT_n_SUMMARY.md`, `CHANGELOG.md` and `README.md`. This is a PLANNING
document. Its history section is convenience, not the audit trail, and it
REFERENCES those five rather than restating their numbers. Where a number does
appear here it needs to be right once, at backlog refinement, not continuously;
a stale PR number in a completion stub is not a defect worth a commit. Suite
counts are never restated anywhere: run the suite.

Why this is written down: a PR review asked for ten deleted completion stubs to
be restored as "the surviving audit trail". They were not. The summaries are.
Restoring them would have re-created ten copies of numbers owned elsewhere.

## Targeted roadmap (team lead, 2026-09-03; each sprint's scope is re-validated at its own refinement)

| Sprint | Dates | Targeted scope | Gate |
|---|---|---|---|
| 4 | Sep 3-5 | [DONE] F22, F21, F2 (per-block approval), F7 | -- |
| 5 | Sep 4 | [DONE] F8, F9, F27, F26, F28, F19 | -- |
| 6 | Sep 5 | [DONE] F31, F3 prep, F23, F24, F32 | -- |
| 7 | Sep 5-6 | [DONE] F33, F34, QCi/paper update | -- |
| 8 | Sep 6-7 | [DONE] **F3** (IEEE-CIS, all four tasks) + paper updates; F36 attempted and FAILED | -- |
| 9 | Sep 7-8 | [DONE] F4 (H6, measured null), F14, F16; **QCi package SENT** 2026-09-08 09:59 | -- |
| 10 | Sep 9 | [DONE] **F40** (segmentation) re-scoped to F40 only; gate-report undercount fixed (27/120 -> the true 37/163); 8 correctness findings from two adversarial reviews; 13 PR-review findings addressed | F37/F38 deferred to 11 |
| 11 | Sep 9-10 | [DONE] **F41** (A20, mechanism corrected), **F42** (+0.0319 decomposed: the gain is class weighting, not diversity), **F43**, **F44**, **F45**, **F35**, plus **F46** (A21, ceiling LIFTED) and **F47** added mid-sprint; 15 review findings addressed | F37 and the fresh-eyes review deferred to 12 |
| 12 | Sep 10-12 | [DONE] **F2b B2 and B3** on Dirac-3 (23 fits, 968 metered s), **F37**, **F38**, and **F49-F63** from three external reviews. F10 NOT reached | Evidence freeze held; F10 carries to Finalize |
| 13 | Sep 12 | [DONE] **F10**: evidence walk, requirements-matrix walk, confidentiality scan, final render, and the SUBMISSION -- filed 2026-09-12, three days early. F64 selected then withdrawn | **SUBMITTED**; 9 defects found and corrected |
| 14 | Sep 12-14 | [DONE] **F68-F72** plus **F48, F65, F66, F67**; two ADRs accepted for the Evidence Based DB. Two dead hooks found and fixed | **20 review findings**, all addressed; 2 vacuous guards caught by review |

**THE PHASE 1 ROADMAP IS COMPLETE (2026-09-12).** Every row above is [DONE] and
the submission is filed. The table described a run to a deadline; that deadline
has passed in our favor and the roadmap no longer describes any pending work.

What replaces it, recorded so the next refinement does not invent a schedule:
the judging window is **16 Sep to 14 Nov 2026**, with finalists announced
mid-November (Guidelines s2). Nothing we do changes the Phase 1 outcome, and no
backlog item is time-bound any more. The remaining items are tech debt, tooling,
and Phase 2 preparation, and they should be scheduled on value rather than
against a date.

The one exception is **F13, Phase 2 PoC sprint planning**, which becomes live
only on acceptance and is correctly held until then.

**Sprint 12 sequencing, DECIDED 2026-09-09 (Sprint 11 improvement 5) rather than under deadline pressure.** The order is forced by two dependencies, not by preference:

1. **Dirac-3 work first, if any is approved.** It produces new evidence, and evidence changes the documents. Run it in the evening window: measured queue wait is a 0.7s median after 19:00 local against the 52 minutes a 14:33 submission cost
2. **Then F38.** The page cut must run against FINAL content or it runs twice. This is why F38 has grown at every measurement
3. **Then F37.** Making the repository public is IRREVERSIBLE. Nothing that could still change a document should follow it
4. **Then F10**, the submission itself, which depends on all three

If the calendar forces a cut, drop the Dirac-3 work: it is the only one of the four that is not a submission blocker.

Renumbered 2026-09-05: the team lead noted the project is running more than one sprint per day, so F33 took Sprint 7 and F3 moved to Sprint 8 rather than competing for the same hours. A submittable paper exists after Sprint 5; every later sprint adds evidence and re-runs the review loop on the diff. The "still time" gate is a calendar lookup against the Sep 12 evidence freeze.

RESTORED 2026-09-06: this section was destroyed by a card-pruning script during the Sprint 7 close-out (commit c40038d) and again in the Sprint 8 sweep before the loss was noticed. Both scripts deleted from a shipped card's header until the next card header, and a `## ` section heading that fell inside that span went with it. The prune step now stops at any `## ` heading, and this recovery came from commit be1198c.

## Deferred to Phase 2 (team lead, 2026-09-05)

**Does F33 change the Phase 2 priority?** Held until after the submission is
approved. The open question, recorded now so it is not re-derived later: F33
measured the optimizer contributing only +0.0043 over uniform weights even on a
well-constructed pool, while fit-time learner tuning moved absolute accuracy by
+0.0198 at matched size. That is an argument that the leverage in this
formulation sits in pool construction rather than in the optimization step, and
it bears directly on whether the cardinality-constrained integer experiment (F25)
remains the first Phase 2 experiment or yields to pool work. Both readings are
defensible on the current evidence: the integer formulation is the one where a
classical solve is NOT trivially available, so a small optimizer contribution on
a CONVEX problem does not predict a small one on an NP-hard problem. Deciding
now would be deciding without the evidence that Phase 2 exists to gather.

**NEW EVIDENCE 2026-09-11 (Sprint 12, F57/A31), recorded without deciding.** The
200:1 resolution finding bears directly on this question and points toward F25.
On all ten B2 pools the diagonal of J is 510,705 while off-diagonals span at most
20.0, against a resolvable difference of 2,554: nothing in the CONTINUOUS problem
is visible to the device. Quantised at that resolution the off-diagonal collapses
to one distinct value and the minimiser is uniform to 2e-15. The same limit
explains B2's 0.83 weight cosine -- a diffuse optimum over 833 learners averages
0.0012 per weight against a 0.005 resolution and is not representable.

That is an argument that the continuous formulation is the wrong ask of this
hardware, not that the optimizer has little leverage. A device that cannot spread
weight over ~200 learners has a native problem class, and it is
cardinality-constrained selection -- F25. It does NOT resolve the F33 reading
above, which is about where leverage sits rather than which formulation the
device can represent. Both are still open and the decision still waits for
Phase 2.

## Next Sprint Candidates

**Pass 2 scope (team lead, 2026-11-16, Sprint 33 refinement):**
"Will include prep for submission and only what is directly related to
completing the document(s) to be submitted." Which documents is Sprint
33 D1. Pending that answer, the slate assumes the PoC report, stage 3 of
`docs/phase2/PHASE2_POC_PLAN_DRAFT.md` (the report submitted for Review
and Close, from 1 Mar 2027). The cards that feed it are F199, F198, F13,
F102, F197 and F157; every other open card is held out of selection by
this scope, with its priority unchanged here.

**Sprint 34 refinement (2026-11-19).** Pass 1: Sprint 33 rolled; no card
closed (F13 and F102 shipped parts and stay open). The team lead moved
three items to Sprint 34 at Sprint 33's close: the filing venue and the
lock step (F102), Experiment 3's release rule (Sprint 33 D12, carded as
F200) and the 0.1% budget in the outcome block (Sprint 33 D10, carded
as F201). The short review's low note is carded as F202. Pass 2: the
submission scope above is kept; under it F200, F201, F202, F178, F102,
F199, F198, F13, F197 and F157 are ranked, and every other open card
keeps its priority and is held out. Selection: Sprint 34 D1
(`docs/sprints/SPRINT_34_DECISIONS.md`).

**Sprint 35 refinement (2026-11-25).** Pass 1: Sprint 34 rolled
(`SPRINT_34_SUMMARY.md`); F198, F200, F201 and F202 shipped and are
pruned; F197's entry part shipped and its run remains (D6); F102's lock
shipped and only the venue remains, so it is HOLD on the team lead's
answer. Pass 2: the team lead's Sprint 34 answers assign work to Sprint
35 directly: F217 first (D9), F25 with its emulator arm (D8, D10),
Experiment 5b (F197, D6), F203 ("for next sprint"), and F210 and F213
(retrospective i1 and i4). Together about 9.5 hours, so F25 is split
(F218 carries the device part) and those cards are ranked 10 to 26 in
dependency order; F214-F216 follow at 30-34. The submission scope of
2026-11-16 is kept for every other open card, which keeps its priority
and is held out. Selection: Sprint 35 D1
(`docs/sprints/SPRINT_35_DECISIONS.md`). **Selected 2026-11-28, D1 option 1**:
F217, F203, F25 part 1 (P2-A11 and the emulator arm), the F178 update
and the two minor items. Next: Sprint 36 F218, F197 and F210; Sprint
37 F213, F215, F216 and F214. **Added 2026-11-29**: F219 (executed) and
F220 (Q1 option 1); F221 follows F218. The team lead reports the project
was not accepted into Phase 2 (Q1's note); the Phase 1 and 2 rules are
now chosen defaults (F220). **Added 2026-11-29 at Manual Validation**:
F222 (D3 option 1) and F223 (D4 option 1), both Sprint 36 before F218.
**Added 2026-11-30 at Manual Validation**: F224 (the team lead's
request, run for learning), Sprint 37. **Added 2026-11-30 at the
retrospective**: F229 and F233 (Sprint 36, with F223 before F218),
F227 (Sprint 36), F228 (Sprint 37), F231 and F232 (Sprint 38); D5
option 4 and i11 option b rescope F223.

**Sprint 36 refinement (2026-11-30).** Pass 1: Sprint 35 merged to
develop (PR #145) and main (PR #159); every Sprint 35 issue closed;
Last Completed Sprint rolled; F217, F203, F219, F220 and F25 (part 1)
shipped and are pruned (F218 carries Experiment 3's device part);
`SPRINT_35_SUMMARY.md` written.
Pass 2: the slate ranks the cards Sprint 35's answers assigned, in
dependency order: Sprint 36 F222, F229, F233, F223, F218 and F178;
Sprint 37 F227, F197, F210, F228, F221 and F224; Sprint 38 F213, F215,
F216, F214, F231 and F232. Every other open card keeps its priority
under the 2026-11-16 scope, which D2 asks about. Selection: Sprint 36
D1 and D2 (`docs/sprints/SPRINT_36_DECISIONS.md`). **D2 answered
2026-11-30, option 2**: the 2026-11-16 scope is retired; at the Sprint
37 refinement every open card, F199 and F13 included, is ranked by what
it can teach against its cost (P2-A10). **D1 answered 2026-11-30, the
scope as written**: F222, F229, F233, F223, F218, F227, F197, F210 and
F236; F178 becomes a standing step and its card closes (Q1); F13 closed
as complete. Plan: `docs/sprints/SPRINT_36_PLAN.md`.

**Sprint 37 refinement (2026-12-09).** Pass 1: Sprint 36 merged to
develop (PR #170) and main (PR #172); every Sprint 36 issue closed;
Last Completed Sprint rolled; F222, F223, F229, F233, F227, F218, F210,
F197 and F236 shipped and are pruned; `SPRINT_36_SUMMARY.md` written;
the CHANGELOG regrouped by commit date (12-02, 12-04 and 12-05 had sat
under 12-01). Checks: EvidenceBasedDB holds F239's article and its
assertions (2026-12-04), so F239 is eligible; IEEE-CIS months 5 and 6
are labeled, so F238's later month exists. Pass 2: every open card
ranked by what it can teach against its cost (Sprint 36 D2 option 2).
Proposed: Sprint 37 F238 10, F205 12 (only if F238's S edge holds),
F240 14, F239 16, F237 18, F242 20; next F221 30, F224 32, F228 34,
F232 36, F231 38; tooling F213 40, F215 42, F216 44, F214 46; then
F186 50, F184 52, F190 54, F193 56, F192 58, F199 60, F187 62 (needs a
rescope: one 20-qubit fit is about 17.7 hours here), F189 64, F191 66,
F195 68, F196 70, F157 72, F207 74, F204 80, F206 84, F208 86, F161 90,
F143 150; F150 blocked; HOLD unchanged. Card headers keep their
priorities until the team lead answers. Selection: Sprint 37 D1 and D2
(`docs/sprints/SPRINT_37_DECISIONS.md`).

**Sprint 37 selection (team lead, 2026-12-09, D1 as written).** F238,
F205 (run whatever F238 finds), F240, F239, F237, F242, F221, F224,
F231, F207, F204, F206, F208, F161, F143, and two new cards: F244 (the
free full-gate simulator suite) and F245 (a full-gate optimizer and
the QML packages compared). F193 moves to priority 30, Sprint 38 (D3,
2026-12-10); F116 and F117's simulator part leave HOLD for Sprint 38
(D4). F228 is not selected and leaves Sprint 37. The other proposed
priorities above are not applied; they are proposals for the Sprint 38
refinement. Plan: `docs/sprints/SPRINT_37_PLAN.md`.

**Sprint 38 refinement (2026-12-26).** Pass 1: Sprint 37 merged to
develop (PR #173) and main (PR #193); every Sprint 37 issue closed;
Last Completed Sprint rolled; `SPRINT_37_SUMMARY.md` written; the
status file rolled to Sprint 38. Deviation recorded: Sprint 37's
close-out pruned the shipped cards with a script, against 8.2's
by-hand rule, and removed F205 by mistake; F205 was restored the same
day, and no section heading was lost (checked against c64a0a7). F178,
closed 2026-12-01 and kept by no test, is removed by hand. F157 stays
as the index of its device parts until F205 is decided (D2). The F146
update's trigger is met (Sprint 37's device blocks). No CHANGELOG day
is missing: the last non-merge commit is 2026-12-17. Step 8.3: N/A, no
outward artifact depends on Sprint 37's work and the filed documents
are locked. Pass 2: every open card ranked by what it can teach against
its cost. Proposed: Sprint 38 F255 10, F253 12, F246 14, F249 16, F250
18, F252 20; then F193 22, F116 24, F117 26 (simulator part), F232 28;
F190 30, F186 40, F205 50; tooling F215 60, F213 62, F216 64, F214 66,
F228 68; then F184 70, F192 80, F191 90, F189 100 (after F250, which
may cover it), F195 110, F196 120, F187 130 (Too Large: rescope), F157
140 (index); HOLD F199 (D3), F150 (blocked), F102, F146, F30, F117's
hardware step, F118, F119, F120. Card headers keep their priorities
until the team lead answers. Selection: Sprint 38 D1, D2 and D3
(`docs/sprints/SPRINT_38_DECISIONS.md`).

**Sprint 38 selection (team lead, 2026-12-27, D1 as written).** F255
10, F253 12, F246 14, F249 16, F250 18, F252 20, F193 22, F116 24, and
a new card, F256 (QCi's QBoost-against-XGBoost fraud note repeated),
26; the learning-document update as a standing step. D2 option 3: F205
closed, and F157's index with it. D3 option 2: F199 to HOLD. Not
selected: F117's simulator part, F232 and the F146 update keep their
priorities. The other proposed priorities above are not applied; they
are proposals for the Sprint 39 refinement. Plan:
`docs/sprints/SPRINT_38_PLAN.md`.

### Experiments (Stage 3 of the master timeline; submission-ready Sep 8)

(F1 classical evidence campaign and F18 Dirac-3 notes mining: COMPLETED in Sprint 3, merged via PR #13; history in SPRINT_3_SUMMARY.md. Removed from candidates per convention. F1 residual -- the section-6 CVQBoost proxy tuning -- continues as F22.)

(F22 CVQBoost proxy tuning and F2 hardware blocks B1+G0b: COMPLETED in Sprint 4, merged via PR #21; history in SPRINT_4_SUMMARY.md. F21 baseline research and F7 results memo likewise complete. Removed from candidates per convention. F2's remaining blocks B2/B3/B4/B5 continue as F2b below, gated on the QCi grant.)

(F68 freeze the submitted artifacts: COMPLETED in Sprint 14, merged via PR #94.
Both Edit-matcher hooks had never run; fixed, injection-proven, and guarded by
test_hook_registration.py. Removed from candidates per convention.)

(F69 README rebuilt for a public repository: COMPLETED in Sprint 14. Executing it
found an uninstallable lock file and a test that crashed where its peers skipped.
Removed from candidates per convention.)

(F70 CHANGELOG backfilled and wired into the close-out: COMPLETED in Sprint 14.
Workflow step 8.1.1 now runs before backlog refinement. Removed per convention.)

(F73 the submission explained at an 8th-grade level, and F74 its outline:
COMPLETED in Sprint 15. `docs/explainer/THE_SUBMISSION_EXPLAINED.md`, seven
sections, with the falsifier result recorded alongside it in
FALSIFIER_RESULT.md. See SPRINT_15_SUMMARY.md and CHANGELOG.md. Removed from
candidates per convention.)

(F87 the integer-solver sizing probe, F64 the k=17 order-2 ladder cell,
F91 the fourth ladder corner, F88 the false-finding mechanism and F89 the
injection helper: COMPLETED in Sprint 18. See SPRINT_18_SUMMARY.md and
CHANGELOG.md. Removed from candidates per convention.

Three findings outlived their cards and are recorded there:

- **B2's +0.0256 is attributed, not bounded.** F91 supplied the fourth corner:
  subset order carries the gain and feature count contributes nothing
  measurable. `docs/F64_LADDER_DECOMPOSITION.md` owns the figures.
- **Integer cost tracks VARIABLES, not the level budget**, from a controlled
  pair across five measured points. No high-variable point near the ceiling
  was run, so none is quoted. `docs/INTEGER_PROBE_RESULT.md` owns the figures.
- **Three metered calls were made against a two-call approval.** The runner
  had no idempotency check; it now has one, and Criterion H requires it before
  any metered runner's first approval.)

**F93. Reconcile the SPECTRA block: one card, one configuration, one cost -- CLOSED 2026-10-03 (decision made: F90 approved)**
- **CLOSED in the 2026-10-03 refinement.** The team lead approved F90 on 2026-10-03, which is the decision this card waited for; F2b's B4 line and F5 closed into F90 the same day. The card stays in place because `test_spectra_reconciliation.py` requires every SPECTRA record to remain findable and to point at the reconciliation
- **Sprint 20 delivered the reconciliation, not the decision.** All four
  records are now side by side in `docs/SPECTRA_BLOCK_RECONCILIATION.md` with
  their provenance, plus the tension the card did not know about: the sent
  hardware plan quotes 270 s while F90's configuration costs about 1,236 s,
  which is 4.6x the figure in the vendor's hands and 74% of the remaining
  balance. Four options are laid out. The choice is Class 3 and remains the
  team lead's
- Phase: Experiments / Phase 2 evidence (added 2026-09-23, Sprint 18 Phase 8 refinement)
- Platform: docs (SPECTRA, Dirac-3 planning only)
- **Four records describe the same SPECTRA block and disagree.** F2b quotes B4 at 15 fits and ~450 s; F90 at schedule 3, 833 variables, ~1,236 s; F5 (HOLD) at 3 cells x 5 seeds; and the hardware plan sent toward QCi sizes Experiment 5, segment transfer, at 30 fits of 91-136 variables, about 270 s. F90 alone would spend 74% of the 1,681 s balance, while the draft QCi memo tells QCi the balance goes to a schedule-4 check and Experiment 5 at "a few hundred seconds"
- This enables: any metered SPECTRA spend, and an honest F92. This prevents: spending 1,236 s on a block the vendor has been told costs 270 s
- Acceptance: the team lead picks one configuration (schedule 2 at 91-136 variables, or schedule 3 at 833) with the reason recorded; F2b and F5 closed into the survivor; the survivor's cost labeled measured or extrapolated; the hardware plan's Experiment 5 row either matches it or is flagged for F92
- Depends on: nothing. The configuration choice is the team lead's (Class 3)

**F90. F2b at the configuration that can actually show an effect: B5, then B4 at schedule 3 -- CLOSED 2026-10-06 (Sprint 21: B5 and B4 ran; the H5 replication did not reproduce)**
- **CLOSED.** B5 12 fits / 13 s and B4 10 feasible cells / 640 s ran on Dirac-3 on 2026-10-06. The in-segment edge against the matched control is negative on all 8 scoreable cells, and the device matches its classical proxy within 0.0072 in-pocket AUPRC. `docs/B4_B5_HARDWARE_RESULT.md` is the record. The card stays in place because `test_spectra_reconciliation.py` requires every SPECTRA record to remain findable
- Phase: Experiments / Phase 2 evidence. **This is the replication half of Experiment 5, Segment transfer (H5)** (proposal section 5; the 2026-10-03 checklist correction). A failure of H5 is the third condition the proposal names as retiring the approach. The transfer half is F121. Sprints with F100 and F101, which make its result readable
- Platform: SPECTRA, Dirac-3
**The four records are reconciled in `docs/SPECTRA_BLOCK_RECONCILIATION.md` (F93, 2026-10-02), which also records that QCi was SENT 30 fits at 91-136 variables for 270 s. The configuration choice is open and is the team lead's.**
- **SUPERSEDES F2b's sizing.** F2b quotes B4 at "15 fits, ~450 s" from the original grid. That grid was proven wrong by 2.3x at 833 variables in Sprint 12 (assumed ~40 s, cost 91 s), and the schedule choice underneath it was never stated. This card carries the measured figure and names the configuration.
- **APPROVED 2026-10-03 and scheduled for the next sprint** (team lead): he ran SPECTRA on another computer and Dirac-3 won in almost all cases, and directs the analysis matching prior Dirac-3 quantum-enhanced datasets to run next. That result is `[UNVERIFIED -- OFF-REPOSITORY]` here until its configuration, fits, seeds and arm are brought in, which is the next sprint's first task. F2b's B4 line and F5 close into this card. See `docs/SPECTRA_BLOCK_RECONCILIATION.md`
- **THE TUNED CONFIGURATION IS WHAT WINS, AND IT IS NOT THE ONE OUR LOSS FIGURE DESCRIBES.** Consulted for planning only (a prior-campaign findings document the team lead holds outside this repository; nothing copied in, not cited as evidence): the in-segment wins come from schedule 3 with 8 samples, relaxation schedule 2, and a ridge of about 2x the record count, which our own `qubo_proxy.py` already uses (`LAMBDA_MULT = 2.0`). Relaxation schedule 4 cost about 3.8x more per sample for no measurable accuracy gain, and shallower weak learners hurt badly -- so the Sprint 18 instinct to leave schedule at 2 was right for the RELAXATION schedule and wrong only if confused with the WEAK-CLASSIFIER schedule. Two different knobs, similar names
- **CAVEAT TO CARRY, now in the acceptance criterion below**: those in-segment wins came with a train-to-test gap well above XGBoost's on the `target` cells, one case dropping from 0.98 train to 0.59 test. The wins are real and fragile. Any Phase 2 claim from this block must report the train-test gap beside the win. (Corrected 2026-10-03: this bullet said "three to eight times XGBoost's on every `target` cell", copying the summary line of the off-repository findings document. That document's own table gives ratios of 83, 7.6, 8.2 and 1.7, so the summary is wrong at both ends. The ratios come from the 2026-09-30 EvidenceBasedDB check of that document; they are not evidence in this repository)
- **THE ACCURACY FIGURES BELOW ARE PROXY, NOT DEVICE.** Checked 2026-10-03: `experiments/results/spectra_proxy_dry_run.json` holds 15 rows, and the preregistration names the origin at line 46 (FourierWall2, 2026-08-04). **CORRECTED 2026-10-05: the "13 of 13 scored cells" this bullet claimed is 8 of 13.** The five energy_steel rows report a control of 927-950 positives drawn from a complement holding only 832-864, which is impossible: they predate the complement-pool correction (`775942b`) and their controls overlapped the segment they controlled for. energy_steel is `unscoreable` for Phase 1. The 8 feasible cells are all still negative, so the direction holds and the completeness does not. See `docs/SPECTRA_CONTROL_FEASIBILITY.md`. They are sourced -- but every row is `evidence_tag: PROJ`, `metered_seconds: 0`. **This repository has never run SPECTRA on Dirac-3.** So "schedule 2 lost 8 of 8" means the PROXY lost in-segment, and says nothing about the device. The team lead's 2026-10-03 device run does not contradict it; it tests the arm we never tested. The COST anchor in the next bullet is measured and stands
- **B4 runs at schedule 3.** In the prior SPECTRA work, schedule 2 reportedly lost overall 8 of 8 to the classical arm with only ~3 in-segment metrics won; schedule 3 -- which adds three-feature interactions -- took CVQBoost to in-segment ROC 5 of 7 and PR 6 of 7, and to an overall win on energy_steel. Schedule 3 is the accuracy lever. **A schedule-2 block would spend real seconds reproducing a configuration already known to lose, which is not a cheap experiment but a worthless one.**
- **COST. CORRECTED 2026-10-05 at the Sprint 21 capability pre-flight; the variable count and the per-cell sizing were both wrong.** The formula `n + C(n,2) + C(n,3)` is the **`full`** pair-build. `data.qubo_vars` (amendment A2) caps pairs at `n(n-3)/2` for the **`sequential`** build, which the B4 request states is **mandatory on Windows**, so singles+pairs total `C(n,2)` exactly. The cells are therefore **816 / 816 / 560**, not 833 / 833 / 575, and `spectra_proxy_dry_run.json` records exactly those counts. B4 is also THREE cells, not one at a single size, so pricing all 15 fits at one rate was wrong in the expensive direction:
  - **B2 is the anchor and its configuration matches B4's exactly** -- `num_samples=8`, `relaxation_schedule=2`, `weak_cls_schedule=3` -- differing only in `pair_build` (`full`, so 833 vars) and dataset. 11 metered fits, 906 s, **71-92 s/fit, mean 82.4** (`[HW]`, results.json).
  - **B4 at the anchor rate: 10 fits at 816 + 5 at 560 = about 1,084-1,235 s, 65-74% of the 1,681 remaining**, leaving 446-597 s. The low end scales linearly from the anchor; the high end prices every fit at the anchor itself. Provenance: `measured` for the 816 cells (816 is 98% of the anchor's 833), `extrapolated` for the 560 cell, which sits BELOW the anchor where the cost curve is not linear -- the metered rate per variable runs 49-556 ms/var below 100 variables against 99 ms/var at 833, so a floor applies and 560 may cost more than a linear read suggests.
  - **UNRESOLVED COST CONFLICT, and it is a factor of 2.4.** `HARDWARE_REQUEST_B4.md` line 43 prices this block from FourierWall2's measured rollout at **26-34 s/fit for 560-816 vars at this exact ns/rx/schedule**, giving an expected total of ~390-510 s, and cites the preregistration section 10 envelope of ~450 s. Our own B2 measured 76-91 s/fit at the same configuration. Both are described as measured; they cannot both price B4. The B4 request is the document QCi holds a plan against, so this must be settled BEFORE the block runs, not after. B5 running first is what settles it cheaply.
  - **B5 (QSVM, 12 fits): 15-62 s.** Provenance: `extrapolated` from B3's 5.2 s/fit.
  - Run B5 FIRST. It is cheap and it exercises the approval and ledger path before the expensive block.
- **THE A31 READING THAT MUST NOT BE REPEATED.** The Sprint 18 plan first argued that A31's ~200-learner resolution limit made schedule 3 a worse experiment. That is backwards. A31 predicts the MECHANISM -- weight over more than ~200 learners is not representable, so the device returns something sparser -- not a bad OUTCOME. B2 ran at 833 variables with weight cosine 0.83 and produced the campaign's ONLY positive result at scale, +0.0256 on ten of ten seeds. The sparsified answer was better. Whether that repeats on SPECTRA is the actual experiment.
- **Sizing note for any later cell**: telecom_churn at schedule 3 is 987 variables, over the ~940 usable ceiling. It needs one feature dropped (18 -> 17 gives 833) or it cannot run at all. energy_steel (833), oilgas (575) and maintenance (298) fit.
- **Reconcile with F5 BEFORE B4 runs.** F5 (SPECTRA in-segment replication) is the same block from another angle and they must not both be scheduled. F5's HOLD reason names a QCi grant that "has only been acknowledged, not granted"; the grant arrived 2026-09-09 and 1,681 s remained (2026-09-23). That gate was stale and is corrected on the F5 card (Phase 8 sweep, 2026-09-23).
- **Acceptance**: B5 and B4 complete as `[HW]` rows with metered seconds from the response; the in-segment result reported against the matched random-segment control per H5(ii); the schedule-3 configuration stated with its variable count; and the weight cosine recorded, since forced sparsity is the expected mechanism rather than a defect.
- **Acceptance, added 2026-10-03**: (a) the F100 complete classical bar reported on the same rows; (b) repeats reported as mean and standard deviation, not single runs; (c) every returned sample stored, not only the lowest-energy one, so F20's multi-sample ensembling costs no further device time; (d) the train-test gap beside every win
- **Cost against the sent figure**: at the corrected sizing the block is about 4.0-4.6x the 270 s the sent hardware plan states for Experiment 5 (`docs/SPECTRA_BLOCK_RECONCILIATION.md`). After F90, about **446-597 s** of the 1,681 remain, which does not cover Experiment 3; Experiment 3 depends on the additional 7,500 s asked of QCi
- **This is an allocation DECISION, not an estimate.** About 1,084-1,235 s of 1,681 leaves 446-597 s for everything else. It stops for per-block approval with the figure quoted (Criterion H), B5 first and B4 separately.
- Depends on: **nothing outstanding.** Per-block team-lead approval was given 2026-10-05 for B5 and B4 together, with all Dirac-3 calls directed to wait for the 18:00 local window. (Corrected TWICE, and the second correction was mine to make: on 2026-10-04 this line said "reconciliation with F5", which F5's closure on 2026-10-03 had already satisfied. My replacement then said the card was BLOCKED on the off-repository result being "brought in" -- but **the configuration was already brought in on 2026-10-03** and is the bullet four lines above: schedule 3, 8 samples, relaxation schedule 2, ridge 2x the record count. `spectra_segment.FROZEN_CELLS` encodes exactly that, and so does B2's `hw_config`, which is why 82.4 s/fit anchors at all. I had turned a CITATION restriction -- those AUC figures are not evidence in this repository -- into a MISSING INPUT, which is a different thing. B4 generates its own `[HW]` numbers and never needed the off-repository ones.)

**F2b. Hardware campaign, remaining blocks B4 and B5 -- CLOSED 2026-10-03 into F90**
- **CLOSED in the 2026-10-03 refinement.** B4's line closed into F90 earlier the same day, and F90's title is "B5, then B4", so the B5 line here duplicated it. Nothing is lost: B5 runs first inside F90. The card stays in place because `test_spectra_reconciliation.py` requires every SPECTRA record to remain findable
- Phase: Experiments
- Platform: Dirac-3
- **B1 + G0b DONE** (Sprint 4, 120 QPU s). **B2 DONE** (Sprint 12, 11 fits, 906 s, A24). **B3 DONE** (Sprint 12, 12 fits, 62 s, A23 after the A22 withdrawal and matched re-run). Only B4 and B5 remain
- **B4's line here is CLOSED into F90 (2026-10-03).** Its "15 fits, ~450 s" was from the original grid, with the schedule never recorded, so the figure could not be repaired -- there is no way to tell what it was costing. F90 carries the measured cost. **B5** (QSVM sign-augmented, 12 fits, ~15 s) remains here and is cheap enough to run inside any remaining balance
- B4 overlaps **F5** (SPECTRA in-segment replication), which sits in HOLD. They are the same block from two angles and should be reconciled before either is scheduled
  **The four records are reconciled in `docs/SPECTRA_BLOCK_RECONCILIATION.md` (F93, 2026-10-02), which also records that QCi was SENT 30 fits at 91-136 variables for 270 s. The configuration choice is open and is the team lead's.**
- Neither is a submission blocker. Both are post-submission work on the current calendar
- Depends on: per-block team-lead approval (Criterion H); allocation balance
- **The billing rule is now validated far outside its anchors.** B2's first fit at 833 variables, degree 3 cost 91 metered seconds where the grid assumed ~40. `ceil(sum(runtime))` predicted it exactly (runtime sum 90.152 s, balance 2929 -> 2838). Per-sample cost 11.27 s against B3's ~0.6 s, an **18.8x** step. Use measured per-sample cost, not the original grid, for any B4 estimate


(F65 per-fit artifact write: COMPLETED in Sprint 14. Also fixed a dry run that
overwrote committed evidence. Removed from candidates per convention.)

(F77 build the Evidence Based DB, F75 the 20-paper ADR checkpoint, and F76 the
shared-vocabulary guard: MOVED to the `kimmeyh/EvidenceBasedDB` repository
2026-09-16 by the team lead. All three are that repository's work, not this
one's. F77 builds its store; F75 reviews its schema against its own papers; F76
guards ITS ADR-0004 and ADR-0005, whose live copies live there. The copies here
are frozen and carry a banner saying so. Tracked in that repository's own
backlog. Removed from candidates per convention.)

(F78 the PowerShell-to-Python conversion, F79 the retrospective gate, and F80
the open-question falsifier re-run: COMPLETED in Sprint 16. See
SPRINT_16_SUMMARY.md and CHANGELOG.md. Two findings outlived their cards and are
recorded there: F79's defect was an exemption never revoked rather than a
missing check, and the confidentiality scan reported clean on any single-line
file. Removed from candidates per convention.)

(F82 the escape-eaten class, F83 the venv parity question, F84 the environment
in the row schema, F85 the gate-report rename and F86 the QCi post-submission
package: COMPLETED in Sprint 17. F81 CLOSED by the team lead. See
SPRINT_17_SUMMARY.md and CHANGELOG.md. Removed from candidates per convention.

Four findings outlived their cards and are recorded there rather than here:

- **F83's Appendix C question resolved in the document's favor.** "Python
  3.12, Linux" is accurate AND enforced in code -- run_hardware.py and
  tune_proxy.py hard-exit on any non-POSIX platform, because the full-pair pool
  build needs fork. No submitted document needed correcting. The suite is now
  identical on both platforms; the count is not restated here, per
  `docs/VENV_PARITY.md`, which owns that evidence. Run the suite.
- **The cross-repository guard had never run in CI.** 15 of its 17 cases
  skipped on non-Windows for a PowerShell reason that stopped applying when
  F78 converted the hooks. CI is ubuntu-latest, so the boundary rule was
  enforced on one workstation and nowhere else.
- **render_all.py rebuilt the three SUBMITTED PDFs on any invocation**, and the
  first fix's override flag was used within minutes to get an unrelated test
  running. No override exists now.
- **The QPU arithmetic does not subtract**, and the reconciliation is at
  docs/QPU_RECONCILIATION.md so it is not re-derived a fourth time.)

**F36. Pandoc Lua filter: floating tables for the submission PDFs -- CLOSED 2026-09-07, FAILED**
- **VERDICT: the filter works; the problem it was built for did not exist.** The premise (preserved in the review doc, because it is wrong in an instructive way) rested on a CHARACTER-COUNT page-fill measurement, and a table-heavy page always looks short by that measure. Measured as vertical extent, every page cited below was already full: 724 / 680 / 680 / 682pt of a 792pt page, zero free space anywhere. The appendix was over its limit because it had too much content
- **Failed criterion 1** (appendix 3 pages with the filter, 4 without): 4 and 4. **Failed criterion 6** (other documents unchanged), which is worse: floating tables in a table-dense document COSTS a page, taking gate_report.pdf from 3 to 4. Criteria 2, 3, 4, 5 and 7 pass
- Filter RETAINED but UNREGISTERED at `scripts/pandoc/float-tables.lua`, opt-in through `render-pdf.ps1 -LuaFilter`, which nothing passes. `render-all.ps1` is unchanged. Do not enable it without reading `docs/reviews/f36-float-tables-outcome.md`
- **What the card actually produced, and it is worth more than the filter**: `scripts/page-fill-report.py` now measures vertical extent in points instead of counting characters, and excludes the page-number folio, which sat at the same depth on every page and so made every page report zero free space -- including a nearly empty last page, the one case the tool exists to flag. `experiments/src/test_page_fill_report.py` covers both defects and all four tests fail against the previous implementation
- **The appendix DID reach 3 pages**, by the team lead's two suggestions: set pipe-table column widths from the longest cell each column holds (every table used `|---|---|`, giving "30" and "[SIM]" the same width as a sentence; removed 9 of 20 spilled lines with no content change), and move reference material to the public repository. It has since gone back to 4 with the B.1 compound-falsification statement, tracked as F38
- **Process lesson**: the card's dry run could not have failed. Deleting five tables removes their content AND their space, so the document was always going to shrink. It never distinguished "tables take room" from "tables waste room". A check that cannot fail is not evidence

The original card body is pruned as shipped. Its premise, the seven
acceptance criteria and the full failure analysis are preserved in
docs/reviews/f36-float-tables-outcome.md.

(F38 appendix to 3 pages AND proposal to 6: COMPLETED in Sprint 12, merged via PR #75.
proposal 6 of 6, appendix 3 of 3, team profile 1 of 1. Removed from candidates per convention.)

(F39 Evidence Based Database investigation and design: COMPLETED in Sprint 14 as
ADR-0014, ACCEPTED with early-innovation status and a 20-paper checkpoint.
Building is a SEPARATE card and is not authorised by the ADR. Removed per
convention; F75 actions the checkpoint.)

### Phase 2 (pre-notification preparation and the committed experiments)

Added in the 2026-10-03 refinement, which merged `CHECKLIST-Phase2-pre.md` into
`CHECKLIST-Phase2.md` and carded every Phase 2 item that had no card. Source:
the team lead's Phase 2 planning documents (held outside this repository;
consulted for planning, not cited as evidence). Priority order follows the
team lead's 2026-10-03 decision that field advancement leads if it conflicts
with the track outcome: F90 and the cards that make it readable first, then the
preregistration framework that gates all reporting, then the zero-cost screens,
then the builds for the committed experiments. Estimates are `[no-history]`.

(F123 phase separation, F124 SPECTRA lever research, F125 close-out hook ref,
F17 Dirac-3 emulator and F20 soft votes: COMPLETED in Sprint 22, merged via
PR #159 (main PR #166). See SPRINT_22_SUMMARY.md and CHANGELOG.md. Removed
from candidates per convention. F124's approved ranked list,
`docs/phase2/SPECTRA_IMPROVEMENT_RESEARCH.md`, now gates every device card
below: rank 1, leaf regularization, is tested first. F17's follow-up is F126;
F123's layout is superseded by F127.)

(F141 Dirac-3S client support, F142 the Dirac-3S verify block, F144 the
proxy twin of B2, F145 seeded pool builds, F147 the evidence-library query
tool, F126 the sparsity rule and F105 the IEEE-CIS harness: COMPLETED in
Sprint 26, merged via PR #21 (main PR #31). F142 spent 86.0 Dirac-3S seconds
over 5 fits; on B4 Dirac-3S returned the reference optimum. F126's rule
failed; F105 reports no score until F102 names its entry. See
SPRINT_26_PLAN.md, SPRINT_26_VALIDATION.md, SPRINT_26_RETROSPECTIVE.md and
CHANGELOG.md. Their gates on other cards are marked spent below (Pass 1,
2026-10-18). Removed from candidates per convention.)

(F149 the F142 runner tests, F104 the resolution gate, F112 Experiment 1's
intervals, F130 the lever screens, F103 the Tier 1 known-answer check, F109
the six-dataset ladder, F6 the gate-based arm analysis, F106 the
dequantization check, F107 the shot budget and F108 the ceiling harness:
COMPLETED in Sprint 27, merged via PR #32 (main PR #45), zero metered
seconds. Selected 2026-10-18 with an F146 update; the QCi questions were
sent 2026-10-18. F102's section 7 also shipped; the card stays open.
Findings that bind other cards are recorded on them: F150 (F103's dense
substrate), F151 (F130's ULB comparator), F114 (F108 validated no method),
F116 (F106 inconclusive). See SPRINT_27_PLAN.md, SPRINT_27_VALIDATION.md,
SPRINT_27_RETROSPECTIVE.md and CHANGELOG.md. Removed from candidates per
convention (Pass 1, 2026-10-19).)

(F154 outcome records, F151 the ULB HGB comparator, F152 Experiment 2,
F153 Experiment 3's proxy design, F111 the Loke harness, F110 Experiment
6's scaling, F162 the in-pocket head-to-head and F115 integer cost
scaling: COMPLETED in Sprint 28, merged via PR #46 (main PR #62), zero
metered seconds. F13's skeleton and F146's update also shipped; both
cards stay open. F114 and F150 stayed blocked. Findings that bind other
cards are recorded on them: F25 and F160 (F153's design fails), F159
(F110's serial build is the cost), F161 (F162 justified no device block),
F114 and F156 (calibration does not move the estimate), F157 (F151's
stable HGB, F154's outcome rule). See SPRINT_28_PLAN.md,
SPRINT_28_VALIDATION.md, SPRINT_28_RETROSPECTIVE.md and CHANGELOG.md.
Removed from candidates per convention (Pass 1, 2026-10-25).)

(F165 a resumed run keeps its id, F159 the parallel pool build, F164
Phase 2 figures resolve, F156 the Henze-Penrose bound, F160 Experiment
3's room on IEEE-CIS, F166 F157 part 1 on ULB, F158 fraud types and F167
the PoC plan draft: COMPLETED in Sprint 29, merged via PR #63 (main PR
#73), zero metered seconds. Findings that bind other cards are recorded
on them: F114 and F169 (F156 fails), F25 (F160 reopens its design on
IEEE-CIS), F157 (F166 is part 1), F170 and F171 (F158 step 3), F13
(F167's draft), F168 (F165 spent). F172 and F173 carded by the
retrospective. See SPRINT_29_PLAN.md, SPRINT_29_VALIDATION.md,
SPRINT_29_DECISIONS.md, SPRINT_29_RETROSPECTIVE.md and CHANGELOG.md.
Removed from candidates per convention (Pass 1, 2026-10-30).)

(F168 agent work survives a usage limit, F173 the commit's own task
timer, F175 timers stop counting breaks, F172 the Sprint 29 review's
coverage gaps, F176 below greedy on IEEE-CIS, F169 the second ceiling
estimator, F170 ULB's missed frauds' neighbors, F171 F158 step 3 on
IEEE-CIS and F174 F157 part 2 on IEEE-CIS: COMPLETED in Sprint 30,
merged via PR #74 (main PR #91), zero metered seconds. Added during the
sprint: CI's red proofs moved to a full job on ready for review (F177's
CI part, Task L). Findings that bind other cards are recorded on them:
F114 (F169 passes; unblocked), F157 (F174 is part 2), F25 (F176).
F177, F178, F179 and F180 carded during the sprint. See
SPRINT_30_PLAN.md, SPRINT_30_VALIDATION.md, SPRINT_30_DECISIONS.md,
SPRINT_30_RETROSPECTIVE.md and CHANGELOG.md. Removed from candidates per
convention (Pass 1, 2026-11-04).)

(F180 the deep analysis of all testing, F177 the suite by risk, F179
the status file's lock, F114 the ceiling on real data, F155 the
Dirac-3S variable-ceiling probe, F95 relaxation schedule 4 and F121
Experiment 5's transfer half: COMPLETED in Sprint 31, merged via PR #92
(main PR #109), 73.0 metered seconds on Dirac-3S (F155 6.0, F95 67.0).
F157's SPECTRA and QNN parts, F178's first versions and F13's update
also shipped; those cards stay open. F150 was not run (D4: asked again
at this refinement). Findings that bind other cards are recorded on
them: F143 (F155 meets its hold condition), F161 (F157 SPECTRA and
F95), F157 (an open item, carded as F196), F114's ULB figure (carded as
F195), F121's saturating measure (carded as F197). F184-F193 carded
during the sprint (D18 and EvidenceBasedDB's request); F194 carded
from the short review of the retrospective commits. Retrospective i6
and i7 were answered "d": tracked in `SPRINT_31_RETROSPECTIVE.md`, not
carded. See SPRINT_31_PLAN.md, SPRINT_31_VALIDATION.md,
SPRINT_31_DECISIONS.md, SPRINT_31_RETROSPECTIVE.md and CHANGELOG.md.
Removed from candidates per convention (Pass 1, 2026-11-08).)

(F188 the rounding test, F181 the Dirac-3S-only guard, F185 the
cost-weighted alert budget and F194 the refusal gate's branches:
COMPLETED in Sprint 32, merged via PR #116 (main PR #121), zero metered
seconds. F178's update shipped; that card stays open. The F150 and F111
drafts were updated and not sent (D2 option 3). F25 stays on HOLD with
F188's condition (D4 option 3); F198 carded. Retrospective i5 tracked in
`SPRINT_32_RETROSPECTIVE.md`, not carded. See SPRINT_32_PLAN.md,
SPRINT_32_VALIDATION.md, SPRINT_32_DECISIONS.md,
SPRINT_32_RETROSPECTIVE.md, SPRINT_32_SUMMARY.md and CHANGELOG.md.
Removed from candidates per convention (Pass 1, 2026-11-16).)

(Sprint 33, merged via PR #122 (main PR #133), zero metered seconds:
F13's restatement for a filing without the brief, F102's draft ready to
file with its drift guard, and the F178 update. No card closed: the
preregistration was submitted for filing 2026-11-18 and F102 keeps the
venue and the lock step; F13 keeps the brief's terms. F200 and F201
carded from Sprint 33 D12 and D10, F202 from the short review.
Retrospective i1 tracked, i4 and i5 skipped, in
`SPRINT_33_RETROSPECTIVE.md`. See SPRINT_33_PLAN.md,
SPRINT_33_VALIDATION.md, SPRINT_33_DECISIONS.md,
SPRINT_33_RETROSPECTIVE.md, SPRINT_33_SUMMARY.md and CHANGELOG.md
(Pass 1, 2026-11-19).)

**F146. Dirac-3 and Dirac-3S understandings, suggested improvements and QCi questions: keep current (~0.5h per update, zero metered) Priority HOLD (permanent)**
- Phase: Phase 2, standing (added 2026-10-13 by the team lead during Sprint 25 Manual Validation)
- Platform: N/A (document)
- The living document is `docs/phase2/DIRAC_UNDERSTANDINGS.md`. First draft 2026-10-13: what we understand about each device, each item labeled Measured, QCi states, Independent, Inferred or Unverified; nine suggested improvements for Dirac-3S; two questions pending since 2026-09-25 and twelve not yet sent. It owns the QCi question list
- **Permanent. It never closes.** It re-opens for an update when any of these happens: QCi answers a question or sends new material; QCi publishes a new guide, client release or benchmark; F141 bumps the clients; F142's first Dirac-3S fit returns; a sprint finds a fact that changes an item. Each update adds a revision-log row
- Sending anything to QCi is the team lead's action; anything sent is filed in the gitignored `docs/qci_package/`
- Acceptance per update: the triggering fact placed under the right label with its source; the revision log updated
- Depends on: the triggers above
- **Sprint 27 Task L (2026-10-18)**: a send-ready draft of P1-P2 (follow-up) and A1-A12 is at `docs/qci_package/F146_QCI_QUESTIONS_DRAFT.md` (gitignored, not sent). None dropped: F142 bears on A3, A6 and A12 but answers none, so those three now cite the measurement. Its message body passes `scripts/outward_readability.py`; the two hits are in the notes marked for deletion. Sending is the team lead's action
- **Sent 2026-10-18** by the team lead (filed in `docs/qci_package/`); section 4 of `DIRAC_UNDERSTANDINGS.md` records it. The next F146 update is QCi's answer
- **Answered 2026-10-20** (update 2026-10-21): QCi answered A1-A12 and P2; P1 was referred to the eqc-models contact and stays open. Recorded in section 4 of `DIRAC_UNDERSTANDINGS.md`. Consequences for other cards are on F143 (A1), F25 (A4), F30 (A5) and F153 (A7)
- **Update due (Pass 1, 2026-12-26)**: the trigger "a sprint finds a fact that changes an item" is met by Sprint 37: the device reproduced the exact solve on every lane (F204, F206, F208, F161, F143), F143 built 969 variables, not 987, and F221 found the 200:1 resolution model unsupported for the continuous mode. The document was last updated 2026-10-22. Offered in Sprint 38 D1 options 2 and 3 (~30m)
- **P1 answered 2026-10-21** by QCi's eqc-models contact, and closed (recorded 2026-10-22, `DIRAC_UNDERSTANDINGS.md` section 4). No question is pending (corrected 2026-10-25, Sprint 29 planning: the line above still read "stays open")

(F138 Dirac-3S research, F139 the re-run review, F113 the oracle-gap test,
F29 sample-size insensitivity and F94 Experiment 3's classical controls:
COMPLETED in Sprint 25, merged via PR #12 (main PR #20). F102's first draft
also shipped; the card stays open as a living draft. See
SPRINT_25_PLAN.md, SPRINT_25_VALIDATION.md, SPRINT_25_RETROSPECTIVE.md and
CHANGELOG.md. Findings that bind other cards are recorded on them: F141-F145
carded by F139 and F29; F25 carries F94's design findings; F129 closed on
F139's recommendation. Removed from candidates per convention.)

(F127 Phase 2's own repository, Phase 1 restored as filed and archived:
COMPLETED. Steps (2)-(5) ran in Sprint 23 and here; steps (6) and (7) ran in
the Phase 1 repository, verified read-only 2026-10-13: the `as-filed` tag is
at 4aa17d2 and the repository is archived. Removed from candidates per
convention.)

(F131 hermetic CI-status test, F136 task start times, F132 this repository's
boundary, F134 pre-commit blocks without patterns, F133 job_id on device rows,
F135 complete decision options, F128 the leaf-regularization sweep and F137
the pypdf bump: COMPLETED in Sprint 24, merged via PR #2 (main PR #11). See
SPRINT_24_PLAN.md, SPRINT_24_RETROSPECTIVE.md and CHANGELOG.md. Selected
2026-10-09 (D1 option 1; D5 added F137). D4 made `develop` the GitHub
default branch; it was briefly `main` on 2026-10-10 and is `develop` again.
**F128 fired its premise falsifier**: no `min_samples_leaf` value beats HGB
with a CI excluding zero on any dataset (`docs/phase2/SPECTRA_IMPROVEMENT_RESEARCH.md`
section 6). Removed from candidates per convention.)

(F140 CI on release PRs into `main`: CANCELED 2026-10-13 by the team lead
at Sprint 25 selection. "None of the 100 PR's so far ... has never been a
match", so CI on the release PR would duplicate the `develop` run for no
value. Removed from candidates.)

(F129 rank-1 device pilot, energy_steel with leaf regularization on Dirac-3: CLOSED 2026-10-13 by the team lead at Sprint 25 Manual Validation, on F139's recommendation (`docs/phase2/F139_RERUN_REVIEW.md`). F142's B4 verify twin answers its fidelity question on Dirac-3S, on a resolvable Hamiltonian with Dirac-3 rows already on record. No metered seconds were spent on it. Removed from candidates; F121's hold condition, which waited for it, needs a new one at the next refinement.)

**F102. Phase 2 preregistration framework (~10m remaining, zero metered) Priority HOLD (the filing venue, team lead)**
- **Pass 1 (2026-11-25)**: Sprint 34 Tasks C and D shipped the rest of section 7's filing steps: the amendments file (P2-A1 to P2-A8), the sent text kept as `experiments/phase2/PREREGISTRATION_SUBMITTED_2026-11-18.md`, `experiments/src/test_phase2_prereg_filed.py` hashing the three copies, and the tag `phase2-prereg-filed` at b8e2c0e. The one open item is the venue (Q1: "not known yet"): when the team lead names it, a dated amendment entry records it (about 10 minutes). HOLD until then
- **Pass 1 and 2 (2026-11-19)**: Sprint 33 made the draft ready to file; it was marked FINAL and submitted for filing 2026-11-18 (team lead), and copied to `experiments/phase2/PREREGISTRATION_FINAL.md`. What remains is section 7's filing steps: record the venue, then the lock step (a tag at the filing commit, `experiments/src/test_phase2_prereg_filed.py` hashing both copies above a "## Amendments" heading placed after the revision log, with a proof, and the document-of-record hook), about 60 minutes. Priority 30 to 20. **Blocked on the venue**: section 7 runs the lock after the venue is recorded
- **Pass 2 (2026-11-16)**: priority 30 unchanged, under the submission scope. The report cites each experiment's entry; the open item is the filing date, which is the team lead's
- **Pass 1 (2026-10-25)**: Sprint 28 wrote section 6 entries for Experiments 2, 3, 4 and 6 (F152, F153, F111, F110), and for F154 and F162. Experiment 5 has no entry; its transfer half is F121, on HOLD. The filing date is still open (team lead)
- **Sprint 27 Task C (2026-10-18, #35)**: section 7's items done or dated in `experiments/phase2/PREREGISTRATION_DRAFT.md`. arXiv:2604.18837 re-read: nested CV, Wilcoxon and the 0.0625 floor at 5 pairs are the paper's; the bootstrap interval, family-wide Bonferroni and normalized AUPRC are this project's (the paper reports no interval and applies Bonferroni once). New sections 2a (one Bonferroni family per experiment; seeds needed per family size) and 2b (equivalence against a margin, default 0.005 AUPRC). Section 5 recomputed by code (`f102_downsized_pair.json`): seed 42's 855 + 278 reproduces; 88-94% of pocket positives kept; the interval 3-7% wider, not "about 4%" on every seed. Experiment 1's entry (F112) written before its intervals. Still open: entries for Experiments 2-6 as their cards are selected; the filing date (team lead)
- **Sprint 26 (team lead, Decision 1 option 1, 2026-10-14)**: not selected. F142 and F144 each write their own section 6 entry in the Phase 2 draft before their runs; this card stays open for the framework
- Phase: Phase 2 preparation (the checklist's Deliverable)
- Platform: docs
- A per-experiment preregistration template and one reporting standard for every Phase 2 result: nested CV, Wilcoxon signed-rank, Bonferroni correction and multi-seed sensitivity (arXiv:2604.18837); AUPRC normalized by its closed-form floor with AUROC beside it; the F104 resolution screen as a gate before any metered block; and the two meanings of "order 3" stated (weak learners over feature triples in pool construction, against a QUBO that is quadratic on the device)
- This enables: every Phase 2 card below reporting honestly. This prevents: results seen before the protocol is fixed
- **MUST SPECIFY THE IN-SEGMENT CONTROL AS A DOWNSIZED MATCHED PAIR (team lead, 2026-10-05).** Phase 1's H5(ii) control draws a size-and-rate-matched segment from the complement, and on energy_steel that is arithmetically impossible: the pocket holds 918-950 of the test fold's positives while the complement holds 832-864, on all five seeds (`docs/SPECTRA_CONTROL_FEASIBILITY.md`). Phase 2 fixes this by **downsizing BOTH sides** to what the complement supports, keeping size and rate matched on each: 855 positives + 278 negatives per side on seed 42, retaining 88-94% of the pocket's positives, with the AUC interval widening by only about 4%. Verified feasible on all five seeds.
  - **Both sides then become random draws, so the comparison is REPEATED** (about 20 draws) and reported as a mean with its spread. Phase 1 draws the control once against a fixed segment, which cannot distinguish a real in-segment effect from one that depends on which rows were drawn. Repeating costs nothing: it is classical computation over device output already paid for.
  - **Why this is specification and not a retrofit.** `experiments/PREREGISTRATION.md` stays FROZEN and is NOT amended: section 11 forbids an amendment that changes a gate's pass/fail criterion, and H5(ii)'s control IS that criterion, so the change would be a reported DEVIATION. Phase 1 reports energy_steel `unscoreable` instead, which the gate table already has a column for. The design is motivated by a STRUCTURAL property of the dataset (the pocket's share of positives), not tuned against any result, and Phase 2's SPECTRA data does not exist yet. This paragraph exists so a reviewer sees the distinction was made deliberately rather than discovered later.
  - A Phase 2 preregistration binds only from its filing (a November date, to be set), so this file may be revised freely until then.
- **A living draft (team lead, 2026-10-13, Sprint 25 selection)**: this card creates a DRAFT that is updated across several sprints until Phase 2 is approved and a filing date is set. Sprint 25 delivers the first draft, not the filed document. **First draft committed 2026-10-13: `experiments/phase2/PREREGISTRATION_DRAFT.md`**; its section 7 lists what remains before filing. The card stays open
- Acceptance: the template committed; each later experiment card names its preregistration file before it runs. `experiments/PREREGISTRATION.md` stays FROZEN; this is a new document. The downsized-matched-pair control and the repeated-draw reporting are both written into it, with the feasibility arithmetic and the reason it is not a Phase 1 amendment
- Depends on: nothing

**F150. SPECTRA substrates rebuilt to the authors' construction, and the F103 check repeated (~30m request draft; rebuild ~2h after the reply [no-history], zero metered) Priority 41, blocked**
- Phase: Phase 2 preparation (cross-domain study; added 2026-10-18 by the team lead with Sprint 27 Decision 1)
- Platform: SPECTRA
- Sprint 27's F103 rebuilds the paper's sparse pocket and dense substrate from its description. This card builds the same two substrates as the authors construct them, as close a duplicate as their details allow, and repeats the four published values: JOINT minus GA2M +0.37 and +0.00, HGB minus GAM +0.15, joint ratio 9.9
- Acceptance: each value against the paper's with F103's tolerances; each difference from F103's rebuild named and explained
- Depends on: the authors sending how the substrates are constructed (the construction request in `CHECKLIST-Phase2.md`, still open); F103 spent (corrected 2026-10-19, Pass 1: shipped in Sprint 27)
- **Pass 1 (2026-11-08)**: carried from Sprint 31 (D4, "delay to next sprint"); whether the construction request was sent is asked again as Sprint 32 D2. **Answered 2026-11-08 (D2 option 3)**: not sent and not sent now; the draft is updated as Sprint 32's last task, after F178. Still blocked

**F157. Best achievable result per algorithm per dataset, every metric, one document each (~epic; size at refinement [no-history], proxy and classical first) -- CLOSED 2026-12-27 (its last part, F205, closed: Sprint 38 D2 option 3)**
- **CLOSED 2026-12-27**: F205, its last part, closed (Sprint 38 D2 option 3). Its device lanes are on F204, F206, F207 and F208's pages; its classical and proxy lanes under `docs/phase2/algorithms/`
- **Pass 1 (2026-12-26)**: F204, F206, F207 and F208 shipped in Sprint 37; only F205 remains. The index closes when F205 is run or closed (Sprint 38 D2)
- **Split 2026-11-22 (Sprint 34 Task H, #142, D4 option 1)**: the remainder is carded as F204 (Dirac-3S CVQBoost, ULB), F205 (Dirac-3S CVQBoost, IEEE-CIS), F206 (Dirac-3S CVQBoost, SPECTRA), F207 (QSVM on the emulator, ULB) and F208 (QSVM on Dirac-3S, ULB). The classical and proxy lanes on ULB, IEEE-CIS and SPECTRA, and the dequantized QNN on IEEE-CIS, are done. This card stays as their index until refinement closes it; each part is selected on its own
- **Pass 2 (2026-11-19)**: priority 50 to 70. What remains (device lanes, QSVM) needs metered approval and the PoC's terms
- **Pass 2 (2026-11-16)**: priority 30 to 50, under the submission scope. Its classical and proxy parts are the report's reference lanes and are done; what remains (device lanes, QSVM) needs metered approval and the PoC's terms
- **Pass 3 (2026-11-05, Sprint 31 Tasks F and G)**: the SPECTRA part shipped (four datasets, 32 pages under `docs/phase2/algorithms/`; the RBF SVM scored under the D14 amendment; the proxy fifth or sixth of seven on every dataset) and the QNN part shipped (dequantized, `docs/phase2/F157_QNN_IEEE.md`). Remaining: the device lanes and QSVM, each a card when selected. One open item, not carded: energy_steel seed 42's RBF SVM is constant on validation and ranked on test, stated as not explained on its page; refinement decides whether it gets a card. Priority 30 unchanged. (Pass 1, 2026-11-08: carded as F196)
- Phase: Phase 2 (added 2026-10-23 by the team lead, Sprint 28 Manual Validation, after F151 and F152)
- Platform: ULB, IEEE-CIS, then the other datasets already used
- For each algorithm (HGB, LightGBM, XGBoost, CatBoost, logistic regression, SVM, CVQBoost proxy and device, QSVM, QNN), find the best settings under one protocol per dataset, and record the alternatives tried and why each was kept or dropped. Every result reports TP, FP, TN and FN at the 0.5% alert budget and at validation-chosen thresholds, precision, recall, specificity, F1, MCC, balanced accuracy, AUC-PR and ROC-AUC, each with its interval over seeds
- Output: one document per dataset per algorithm under `docs/phase2/algorithms/`, plus one comparison page per dataset that references them (numbers live in the result files, per the official-record rule)
- Split at refinement into one card per dataset; device lanes need per-block approval (Criterion H)
- Depends on: F102 for reporting; the F154 outcome rule supplies the confusion counts (corrected 2026-10-25, Pass 1: F154 is spent, shipped in Sprint 28 as a standing rule in CLAUDE.md)
- **Pass 1 (2026-10-30)**: part 1, ULB, shipped as F166 in Sprint 29 (`docs/phase2/algorithms/`, pages from `scripts/f166_docs.py`). Part 2, IEEE-CIS, carded at Pass 2 as F174
- **Pass 1 (2026-11-04)**: part 2 shipped as F174 in Sprint 30 (`docs/phase2/algorithms/IEEE_COMPARISON.md`, 10 seeds; XGBoost, SVM and logistic regression are deterministic on fixed months, so their seeds repeat one result). Remaining: device lanes and QNN, and the other datasets already used, each a card when selected

**F184. Data used, or usable, for fraud investigation (~90m [no-history], zero metered) Priority 25**
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from the team lead's A1 review of the learning documents)
- Platform: N/A (research document)
- What banks, card networks and investigators record; which fields the public datasets (ULB, IEEE-CIS, SPECTRA) lack; which of the team lead's suggestions (card, customer and advertising identifiers and histories, address, product, merchant, customer device, social media) are lawful and obtainable
- Acceptance: a document under `docs/phase2/` with each field's source cited, its lawful basis or the reason it is not usable, and whether a public dataset holds it; claims from EvidenceBasedDB cite their entry
- Depends on: nothing

**F186. Card-testing sequences (~90m [no-history], zero metered) Priority 22**
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1)
- Platform: IEEE-CIS (ULB has no card field)
- On an IEEE-CIS card-holder key: small-then-large pairs within 24 hours, their fraud rate, and the lift of velocity features at the 0.5% budget
- Acceptance: the key's definition and its known limits stated; the pair count and fraud rate with an interval; the velocity features' lift on the month-4 test set, with an outcome block
- Depends on: nothing

**F187. A circuit with all three quantum properties and many non-Clifford gates (~120m [no-history], simulation only, zero metered) Priority 45**
- **Rewritten 2026-12-11 (F244)**: widths 8 to 16 on the suite F244 checked on F106's circuit (`experiments/phase2/src/f244_suite.py`, `docs/phase2/F244_SUITE.md`) (Aer statevector and MPS, both exact against the reference in F244), trained on a row sample sized from F236's timing. At 20 qubits, a trained circuit may be evaluated on `mimiq-mps` (free, 8,192 shots accepted on 8 qubits in F244); training there, one job per forward pass, is not workable, and its cost and limits at 20 qubits are unverified. Compiled with Qiskit level 1 (F245: two-qubit count unchanged, single-qubit gates halved). Priority 45
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from the team lead's A1 request for an experiment with superposition, entanglement and interference on all the datasets; draft design in the quantum computing expert learning document, section 7)
- Platform: simulator; ULB, IEEE-CIS month 4 and SPECTRA's four datasets on the quantum-enhanced `target` label
- Widths 8 to 20, non-Clifford count stepped past exact statevector cost; compared with the six F106 twins, HGB and a kernel surrogate. Gate-based hardware only if a circuit beats every twin, under its own approval. Related to F116 and F117 (HOLD)
- Acceptance: an experiment entry written before any run; every arm scored at the 0.5% budget with outcome blocks; the twin comparison reported per dataset, including where no circuit beats a twin
- Depends on: nothing
- **Re-estimated 2026-12-02 (Sprint 36 D4 option 2, from F236's timing)**: one row of F106's 3-layer architecture costs, on this laptop's CPU, 0.17 s at 20 qubits on Qiskit Aer (0.45 s `lightning.qubit`, 3.2 s `default.qubit`) and 0.074 s at 12 qubits (0.0074 s `lightning.qubit`). One F106-style fit (750 steps of 512 rows) is therefore about 17.7 hours of forward passes at 20 qubits, before any gradient, and about 0.8 hours at 12 qubits on `lightning.qubit`. As scoped, F187 does not fit a sprint at 20 qubits on this machine. To rank at the Sprint 37 refinement: widths capped at 12-14 qubits, a smaller training sample, a GPU or cloud simulator, or a design that does not train by gradient on every row. The timing script is not in the repository; its figures are in `docs/sprints/SPRINT_36_DECISIONS.md` D4

**F189. Solver sweep on the first design (~45m [no-history], zero metered) Priority 50**
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from EvidenceBasedDB's ranked memo)
- Platform: ULB instances, classical solvers
- F176's solvers and a cardinality-penalty sweep on the ULB instances
- Acceptance: each solver's objective per penalty value per instance, in a result file with provenance
- Depends on: nothing

**F190. Equal-feature comparison (~60m [no-history], zero metered) Priority 35**
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from EvidenceBasedDB's ranked memo)
- Platform: ULB, IEEE-CIS
- Every classical lane on the proxy's 17 features, so the classical and quantum arms see the same inputs
- Acceptance: each lane's score at the 0.5% budget on the 17 features beside its full-feature score, with outcome blocks
- Depends on: nothing

**F191. Kernel copy and qubit sweep (~120m [no-history], zero metered) Priority 55**
- **Rewritten 2026-12-11 (F244)**: the kernel values come from exact states on the suite F244 checked on F106's circuit (`experiments/phase2/src/f244_suite.py`, `docs/phase2/F244_SUITE.md`) (Aer statevector or `lightning.qubit`), and one width's kernel is checked against shot estimates on Aer and `mimiq-sv`. Priority 55
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from EvidenceBasedDB's ranked memo)
- Platform: simulator, fraud features
- A classical surrogate for any quantum kernel, and kernel concentration from 2 to 14 qubits on fraud features
- Acceptance: the surrogate's score beside the quantum kernel's at the 0.5% budget; the off-diagonal kernel variance per qubit count
- Depends on: nothing

**F192. Bank-scale timing (~120m [no-history], zero metered) Priority 40**
- Phase: Phase 2 research (added 2026-11-06, Sprint 31 D18 option 1, from EvidenceBasedDB's ranked memo)
- Platform: classical, synthetic rows at bank scale
- Classical training and scoring at 1, 10 and 100 million rows, beside a quantum step's loading and shot cost
- Acceptance: measured classical times on this machine with its specification stated; the quantum figures cited to their source, marked as estimates
- Depends on: nothing

**F193. CVQBoost in the SPECTRA pocket: the FourierWall2 configuration repeated (~4h [extrapolated], zero metered for steps 1-5) Priority 22, Sprint 38**
- Phase: Phase 2 research (added 2026-11-07, requested by EvidenceBasedDB Sprint 16 Manual Validation Q4 = 1, the team lead approving the request; follows F162)
- Platform: proxy (CVQBoost on the classical solver); SPECTRA, all 4 datasets x both labels (`target`, `target_real`)
- Why: EvidenceBasedDB stores `cvqboost-tuned-in-segment-wins-single-run` (LOW): on the tuned SPECTRA rollout, one run, seed 20260804, CVQBoost led XGBoost inside the pocket on ROC-AUC in 5 of 7 valid cells and on PR-AUC in 6 of 7 (a 1.000 tie on energy_steel `target_real` counted as a lead). Source: `D:\Data\Harold\EvidenceBasedDB\References\2026-08_Kimmey_CVQBoost-Findings.md`, sections 10 and 11; the document calls the edge "fragile" and says "Firming it up needs repeats". F162 (`docs/phase2/F162_IN_POCKET.md`) found no reliable lead over ten seeds, but it differs from the document: `dct` weak learners (the document: XGBoost, depth 6, 100 trees, on 1 to 3 features), label `target` only, three cells (no maintenance_ai4i), XGBoost at library defaults. FourierWall2's split and XGBoost settings are not on record. So EvidenceBasedDB links neither F162 nor B4 as contradicting the claim
- Steps, cheapest first; each step's confirm and refute stated in the entry before it runs:
  1. Exact single-run repeat: weak_cls_schedule 3, num_samples 8, relaxation_schedule 2, lambda_coef = 2 x n_train, XGBoost weak learners, leak-free features, seed 20260804, all 8 cells. Confirms: the proxy reproduces 5 of 7 and 6 of 7. Refutes or redirects: it does not, so the result depends on the device or on a split not on record
  2. Seed repeat of 1: ten or more seeds, the same cells, in-pocket ROC-AUC and AUPRC, proxy minus XGBoost, paired Wilcoxon at F162's family level. Confirms: a reliable "proxy above" on a cell. Refutes: no cell reliably above
  3. Step 2 against a tuned XGBoost and HGB. Confirms: the lead survives a tuned baseline. Refutes: it was a lead over an untuned model
  4. telecom_churn only, more seeds (F162: "a telecom-only entry (m = 2, more seeds) is what would decide it")
  5. Regularization check (the document's section 11: in-pocket train AUC about 0.98 to 1.00 against test 0.59 to 0.90): step 2 with a larger lambda or a smaller weak-learner pool. Confirms: a lead that survives less memorizing. Refutes: the lead needs the overfit
  6. Device run only if step 2 or 4 shows a reliable lead, and only under the team lead's metered approval (Criterion H). F162: "nothing here justifies one" as things stand
- Cost basis: F162 took about 28.5 minutes for ten seeds on three cells with `dct` learners (3.1 minutes for seed 42). XGBoost weak learners on 8 cells are unmeasured; step 1 measures one seed first and sets the cap for steps 2-5
- Acceptance: an experiment entry written before step 1; every row with an outcome block and provenance; each step's reading against its stated confirm and refute; the result at a named commit, which EvidenceBasedDB reads from this repository (nothing is sent back)
- Depends on: nothing (step 6 depends on steps 2 or 4 and an approval)

**F195. A usable ULB ceiling: the plug-in estimator calibrated (~90m [no-history], zero metered) Priority 60**
- Phase: Phase 2 preparation, ceiling methodology (added 2026-11-08, Pass 1, from F114's open item)
- Platform: ULB
- F114 (Sprint 31) gave IEEE-CIS a ceiling and said ULB's figure, 0.00016, is not usable (`docs/phase2/F114_REAL_CEILING.md`); its next step for ULB was a calibrated plug-in, not carded until now. F108's harness validates the method first. The main risk: Sprint 28 Task G found an isotonic-calibrated plug-in on HGB did not move the estimate on F108's main arm (`docs/phase2/F114_CALIBRATED_PLUGIN.md`); this card calibrates F169's LightGBM estimator, which that test did not cover
- Acceptance: the calibrated method passes or fails F108's rule before it touches ULB; if it passes, the ULB figure with its interval and the same warnings as F114; if it fails, the result says so and ULB has no ceiling on record
- Depends on: nothing

**F196. energy_steel seeds 42 and 49: the RBF SVM ranks on one fold and not the other (~30m [no-history], zero metered) Priority 65**
- Phase: Phase 2 (added 2026-11-08, Pass 1, from F157's open item)
- Platform: SPECTRA energy_steel
- `docs/phase2/algorithms/ENERGY_STEEL_SVM.md` states two cases as not explained: on seed 42 the RBF scores carry no ranking on validation and do on test; on seed 49 the reverse. Its one guess, the date columns parsed per fold (which raise a format warning), is untested. Find the cause and whether any other seed or dataset is near it
- Acceptance: the cause named with the evidence, or "not found" with what was checked; the page's sentence replaced by the finding; no result file rewritten
- Depends on: nothing

**F199. PoC report skeleton: one section per commitment, its sources and its gaps (~60m [no-history], zero metered) Priority HOLD (no submission known; Sprint 38 D3 option 2)**
- **HOLD 2026-12-27 (team lead, Sprint 38 D3 option 2)**: no submission is known since the project was not accepted into Phase 2; the card returns when the team lead names a reader for the report
- **Pass 2 (2026-11-19)**: priority 10 to 30. Deferred from Sprint 33 (D3); the filed preregistration is now its main source. Its "Depends on" stays: which documents are submitted is not yet known (Sprint 33 D3, Q2)
- Phase: Phase 2, PoC write-up (added 2026-11-16, Pass 2, from the team lead's scope: prep for submission)
- Platform: docs
- The PoC report is stage 3 of `docs/phase2/PHASE2_POC_PLAN_DRAFT.md` and has no file yet. A skeleton now shows, before the PoC's runs, what the report can already say and what is missing. New file `docs/phase2/POC_REPORT_DRAFT.md`: one section per commitment in the filed proposal, Experiments 1-6 (section 5) and the gate-based arm and router acceptance (section 7). Each section names its preregistration entry, its result files and documents, its state (measured, null, held or not started), and its gaps, each gap naming the card that closes it or "no card"
- This enables: every later sprint picks its card from a named gap in the report. This prevents: a write-up stage that finds its gaps in week 12
- Acceptance: the file has the eight sections; every figure resolves to a tracked result file (`test_phase2_figures_resolve.py` reads `docs/phase2/`); `scripts/outward_readability.py` run and its hits fixed or listed; the assumptions it rests on cite the PoC draft's register ([A1] to [A8])
- Depends on: Sprint 33 D1 (which documents are to be submitted). F13 closed as complete 2026-11-30 (team lead, Sprint 36 planning)

**F228. The two tests that fail only under parallel load, diagnosed (~45m [no-history], zero metered) Priority 34**
- Phase: test infrastructure (Sprint 35 retrospective i4 option a, 2026-11-30)
- Scope: reproduce Sprint 35's Phase 5 load-only failures (`test_evidence_immutability.py`, a pygments regular-expression error; `test_closeout_plan_gate.py`, a module that would not import in a hook subprocess) under `-n auto`; find each cause; fix it, or move the file to `SERIAL_FILES` with the cause written beside it. Test impact: 0 s, or a few seconds if a file moves to the serial run (best guess)
- Acceptance: each cause recorded; three consecutive parallel runs of both files pass
- Depends on: nothing

**F232. Fraud-ring features from maximum cliques, classical first (~150m [no-history], zero metered) Priority 25 (not selected for Sprint 38)**
- Phase: Phase 2, run for learning (Sprint 35 retrospective i10 option a, 2026-11-30)
- Source: EvidenceBasedDB `wang-2026-motzkin-straus-optimization-entropy-computing`: `wang2026-motzkin-straus-theorem-statement` (low), `dirac3s-capacity-9980-variables` (low), `wang2026-spurious-maximisers` (low)
- Learning question: does group structure (rows linked by shared identifiers) carry fraud signal our row features miss? If yes, a Dirac-3S version (Motzkin-Straus on its native sum constraint) is carded with its own Criterion H approval; if no, graph features are deprioritized
- Scope: link IEEE-CIS rows that share card fields, address, email domain or device into a graph built from the training months only (no test months: leakage); find large cliques by the Motzkin-Straus program with projected gradient; add clique membership and size to HGB; score on the next month beside HGB without them, with the outcome block. Test impact: about +5 s (best guess)
- Acceptance: an amendment entry with the learning question before the run; the graph's months checked by a refusal with its test and red proof; result with provenance, labeled exploratory
- Depends on: nothing

**F205. F157 part: CVQBoost on Dirac-3S, IEEE-CIS, ten seeds (~90m plus device time; 310-340 metered s) -- CLOSED 2026-12-27 (Sprint 38 D2 option 3)**
- **CLOSED 2026-12-27 (team lead, Sprint 38 D2 option 3)**: its learning question (does the device reproduce the proxy's segment S ranking?) is answered by F238 (routing S to the proxy closed) and Sprint 37's device lanes (the device reproduced the exact solve on every lane). No device seconds spent. The dry run stays as a result file
- **Pass 1 (2026-12-26)**: header corrected (it still named Sprint 37 and the 210-310 s quote). Cost re-quoted from F204's measured 31-34 s per call at 833 variables: 310-340 s for ten calls; balance 6,362 s (read 2026-12-14). Sprint and priority asked as Sprint 38 D2
- Phase: Phase 2, F157 device lane (split from F157 at Sprint 34 Task H)
- Platform: Dirac-3S
- The IEEE-CIS proxy lane's chosen pool (17 features, 833 learners, `docs/phase2/algorithms/IEEE_CVQBOOST_PROXY.md`), fitted on Dirac-3S on seeds 42-51 on months 0-3, scored on month 4, as F174
- Cost: as F204, 21-31 s per fit, 210-310 s for ten fits
- Acceptance: as F204, on `docs/phase2/algorithms/IEEE_COMPARISON.md`'s protocol
- **Targeted 2026-12-02 (team lead, confirmed "1. Yes")**: Sprint 37, after F238 and only if F238 finds S's edge holds on the later month. The device fits are also scored on segment S for month 4 and for F238's month, beside the proxy. Learning question: does the device reproduce the proxy's S ranking? F144 (device minus its own exact solve +0.0002 AUPRC) and F218 (the device returned the strictly convex problem's one optimum) predict it does, so the run tests whether the S lead survives on hardware, not a quantum advantage. Re-quote the cost and read the allocation balance at the time (owner: `experiments/results/allocation_reads.json`)
- Depends on: per-block approval (Criterion H); F238's result
- **Selected 2026-12-09 (team lead, Sprint 37 D1): "Run regardless of results in F238 - need to run as an experiment".** F238's result no longer decides whether it runs; it still supplies the later month on which the device fits are scored. Priority 12, Sprint 37
- **Not run in Sprint 37 (team lead, 2026-12-11, D9 option 2: "Do not run F205 this sprint").** Its dry run passed (`experiments/phase2/results/f205_device_dry_run.json`). The card stays open; its sprint and priority are set at refinement. Its cost is now read from F204's measured calls (31 to 34 s each at 833 variables), not the 21-31 s quote

**F246. A local tabular foundation model beside the champion and the proxy, IEEE-CIS month 4 (~150m [no-history], zero metered) Priority 14, Sprint 38**
- Phase: Phase 2, run for learning (Sprint 37 D7 option 1, team lead 2026-12-12; from F239, `docs/phase2/F239_TFM_INTAKE.md`)
- Learning question: does a no-tuning tabular foundation model (TFM) on a subsampled context (every fraud plus stratified non-frauds, at most 50,000 rows) reach LightGBM's AUPRC (0.5785) or the proxy's (0.4862) on IEEE-CIS month 4, and what is its recall at 0.5%? Above the proxy: TFMs join the default baseline set and every quantum claim must clear them. Below it: TFMs are weak at this size and prevalence.
- Scope: TabICLv2 (BSD-3-Clause) and TabPFN v2 (Apache 2.0 weights, with attribution), local inference only; a feature cut to at most 100 features, ranked on month 3; context size and feature cut chosen on month 3; seeds 42-51 vary the context sample; outcome blocks; torch and the TFM packages added as an optional dated group in the lock file
- Follow-ons, carded only after this card's result: F247 (the TFM edge against context size: 2,000, 10,000 and 50,000 rows, LightGBM refit on the same subsample, ~90m) and F248 (a TFM lane on segment S, or as one learner in the proxy's pool, ~60m)
- Acceptance: an amendment entry with the learning question before the run; one result with provenance and outcome blocks; labeled exploratory where P2-A10 says so
- Depends on: nothing

**F249. A guard for TFM runs (~45m [no-history], zero metered) Priority 16, Sprint 38**
- Phase: tooling (Sprint 37 D7 option 1, team lead 2026-12-12)
- Scope: a test fails a TFM result whose provenance lacks the model name, the weight version and its SHA-256, and a TFM module that imports an API client (`tabpfn_client`, `neuralk`, an NIM endpoint)
- Acceptance: each check proven red
- Depends on: F246

**F250. An exact solve of F240's selection form, and the 833-learner ULB selection at matched wall time (~120m [no-history], zero metered) Priority 18, Sprint 38**
- Phase: Phase 2, run for learning (Sprint 37 D16 option 1, team lead 2026-12-15; from `docs/phase2/F240_NONCONVEX.md`)
- Learning question (P2-A10): where the heuristics stop, does a certified gap remain that a device could close, and does any solver's selection predict better? A certified gap: a Dirac-3S block is proposed as its own Criterion H decision, with the gap stated. No gap: the device lane on selection stays closed, now with evidence. A selection by any solver (the emulator included) with better held-out recall at 0.5% than annealing's: a prediction gain, labeled classical (D16's note: a gain by any method counts, kept apart from a quantum gain)
- Scope: (a) SCIP (`pyscipopt` 6.2.1, in the lock) solves the cardinality form exactly on F240's 6 instances; (b) the same form built from F204's stored ULB problems (833 learners), m fixed in the entry before the run, solved at matched wall time by SCIP (its dual bound gives the certified gap), annealing, swap descent and the emulator's integer mode (`dirac3_emulator.solve_integer`); every solver's selection scored on held-out rows with the outcome block
- Cap: retrospective i1's rule for zero-metered runs (Sprint 37 i1 option a)
- Acceptance: an amendment entry with the learning question before the run; one result with provenance and outcome blocks; labeled exploratory where P2-A10 says so
- Depends on: nothing

**F252. F224's shape-free model trained until its loss stops falling (~60m [no-history], zero metered) Priority 20, Sprint 38**
- Phase: Phase 2, run for learning (Sprint 37 D17 option 1, team lead 2026-12-15; from `docs/phase2/F224_RIEMANNIAN.md`). F251 is left unused (Sprint 37 D8 option 2 named it for a different card)
- Learning question (P2-A10): trained until the loss stops falling, does the shape-free model exceed F106's circuit (test AUPRC 0.175)? Yes: the circuit's shape limited the QNN, and a shape-free simulated lane stays open. No: the 8 encoded features are the limit, and quantum-classifier lanes on them close
- Scope: F224 part 1 only, encoding A only, seeds 42-46, the same rows and features; the step grid extended to (10, 3, 1, 0.3), keeping F224's rule (the largest step that lowers the loss on each of the first 5 steps); training stops when the loss falls by less than 1e-4 over 20 steps, or at 600 steps. The entry first re-reads the paper's Theorem 2 step-size bound (P2-A22 marks it Unverified) and drops any grid step above it; the module's check that the loss falls at every step stays on
- Run time: about 3 minutes per seed at 60 steps (F224), so up to about 30 minutes per seed at 600 steps (best guess, linear in steps); seeds run in parallel. Cap: retrospective i1's rule
- Acceptance: an amendment entry with the learning question before the run; one result with provenance and outcome blocks; labeled exploratory where P2-A10 says so
- Depends on: nothing

**F253. Our best lanes against the best published results, under their own protocols (~150m [no-history], zero metered) Priority 12, Sprint 38**
- Phase: Phase 2, run for learning (Sprint 37 D18 option 1, team lead 2026-12-17; the goal "better predictions than the best known result outside our work, by any method")
- Learning question (P2-A10): under the published protocol, does any lane of ours beat the published best? Yes: a prediction gain, labeled with its lane (classical or quantum-inspired). No: the published best is the bar every later lane must clear, now measured
- Scope: (a) a fresh primary-source search for the best leakage-free published AUPRC on ULB and IEEE-CIS, each result recorded with its protocol (split, duplicates, metric method, tuning); (b) for each result whose protocol is documented (at least the IEEE-CIS 60/20/20 stratified study), our best classical lane and the CVQBoost proxy run under that protocol, seeds 42-51, with outcome blocks; (c) the reference page `docs/phase2/EXTERNAL_BEST.md`, which every later result compares against
- Cap: retrospective i1's rule for zero-metered runs
- Acceptance: an amendment entry with the learning question before the run; one result with provenance and outcome blocks; each published figure cited with its source and date; labeled exploratory where P2-A10 says so
- Depends on: nothing

**F255. Red proofs run in a disposable copy of the repository (~120m [no-history], zero metered) Priority 10, Sprint 38**
- Phase: tooling (Sprint 37 retrospective i7 option d, team lead 2026-12-17)
- Problem: a stopped proof run (TaskStop, a closed terminal) skips `injection.py`'s `finally` restore and leaves a mutated, vacuous guard in the tracked tree (once, 2026-12-15, `test_decisions_stored_in_full.py`)
- Scope: proofs run in a detached `git worktree` at a short temp path (the scratchpad path is too long for the device-sample file names), with the uncommitted files copied over it, made once per gate run (measured 16 s on 2026-12-16); `injection.py` refuses to write any file in a tree that has no `.proof_copy` marker; a stale copy is deleted and made again at the next run's start. F227's in-memory mode is unchanged
- Not verified: whether any proof needs a gitignored file the worktree does not hold; the card runs every proof in the copy and fixes or lists each failure
- Test impact: about +16 s per gate run
- Acceptance: a write to the tracked tree by `injection.py` is refused -> its test, proven red; every proof passes in the copy
- Depends on: nothing

**F256. QCi's QBoost-against-XGBoost fraud note repeated under its own protocol, then at the real fraud rate (~120m [no-history], zero metered; an optional Dirac-3S block) Priority 26, Sprint 38**
- Phase: Phase 2, run for learning (team lead, 2026-12-27, Sprint 38 D1: "Can we add a backlog item for this sprint to match what was done here")
- Platform: ULB (the Kaggle credit card fraud set, the note's dataset); the CVQBoost proxy; optional Dirac-3S
- Source: QCi, "Fraud Detection using QCi's Dirac-3", July 2024 (EvidenceBasedDB `quantumcomputinginc-nd-fraud-detection-using-qci-s`; assertions `qci-fraud-qboost-vs-xgboost-table`, `qci-fraud-conclusion-similar-to-xgboost`, `qci-fraud-regularization-definition`; the PDF read 2026-12-27). The note: QBoost (Neven et al. 2009) on Dirac-3, the objective sum_s |sum_i w_i h_i(x_s) - y_s|^2 + lambda sum_i w_i^2 with sum_i w_i = 1; weak classifiers of logistic regression, decision tree, naive Bayes and Gaussian process, each on one or two features; a "balanced" subsample of "about 3000" rows, 80% train and 20% test; on test, QBoost and XGBoost both accuracy 0.84 and ROC-AUC 0.87 (QBoost precision 0.96, recall 0.70; XGBoost 0.87 and 0.78)
- Our proxy already implements that objective and constraint (`experiments/src/qubo_proxy.py`: J = HH^T + lambda I, C = -2Hy, sum 1), and eqc-models 0.22.1 builds the four weak types (`lg`, `dct`, `nb`, `gp`)
- **Protocol gaps, fixed in the entry before any run**: ULB holds 492 frauds (473 after our deduplication), so a balanced set cannot hold about 3000 rows. Two readings are run: (a) every fraud plus an equal number of non-frauds (about 950-980 rows); (b) every fraud plus non-frauds to about 3000 rows (about 16% fraud). Not stated in the note, and set in the entry: lambda, the XGBoost settings (library defaults), the feature set (all 30), the weak type per pool (each of the four, and their union), and the seeds (42-51 vary the subsample and split)
- Learning question (P2-A10): under the note's protocol, do QBoost and XGBoost tie at about 0.87 ROC-AUC, and does that tie hold on the real fraud rate? (1) A tie under the note's protocol and at the real rate (our 60/20/20 test fold, outcome blocks at 0.1%, 0.5% and 5%): the note's claim stands, and the proxy joins the lanes F253 compares. (2) A tie on the subsample only: the note's result depends on balancing, and "similar to XGBoost" does not transfer to a bank's fraud rate. (3) XGBoost far above 0.87 (our own ULB XGBoost reaches mean test ROC-AUC 0.9744 over 10 seeds, `docs/phase2/algorithms/ULB_XGBOOST.md`): the note's XGBoost was under-configured, and its comparison is not a bar. (4) QBoost below XGBoost: the note does not replicate with our builder
- Equality rule, in the entry: a tie is |QBoost - XGBoost| at most 0.01 ROC-AUC (the note's two-decimal rounding), read from the 10-seed paired mean with its 95% interval
- **Optional Dirac-3S block (Criterion H)**: 10 calls, one per seed, on reading (a)'s best pool, re-quoted from its variable count before the stop and shown for approval; F204 found the device equal to the exact solve on ULB, so the proxy is expected to stand for the device. Declining the block leaves the card complete
- Acceptance: an amendment entry with the learning question, both readings and the equality rule before the run; refusal: a subsample with fewer frauds than the training pool holds is refused -> its test, proven red; one result with provenance; accuracy, precision, recall, F1 and ROC-AUC under the note's protocol, AUPRC beside them, and outcome blocks at the real rate; labeled exploratory where P2-A10 says so
- Depends on: nothing

**F213. The figure check reads the amendments file (~30m [no-history], zero metered) Priority 26**
- Phase: tooling (Sprint 34 retrospective i4, option a, 2026-11-24)
- Platform: N/A (`experiments/src/test_phase2_figures_resolve.py`)
- P2-A6 quoted two figures from an unrecorded scratch check; P2-A8 had to withdraw them (about 20 minutes, Sprint 34 review finding 3)
- Scope: the test also reads `experiments/phase2/PREREGISTRATION_AMENDMENTS.md`; each entry's figures resolve in the result file the entry names
- Test impact: about +1 s per suite (best guess: one more document parsed)
- Acceptance: a figure in an entry that is absent from its named result fails the test, proven red; existing entries pass or are listed as known with a reason
- Depends on: nothing

**F214. The inventory check compares the test counts (~30m [no-history], zero metered) Priority 34**
- Phase: tooling (Sprint 34 retrospective i5, option a, 2026-11-24)
- Platform: N/A (`experiments/src/test_test_inventory.py`)
- `docs/testing/F180_TEST_INVENTORY.md` says "do not edit by hand" and was edited by hand in Sprint 34; two of its Tests counts are stale and nothing detected it
- Scope: the test compares each file's Tests count with pytest's collection for that file
- Test impact: about +15-20 s per suite (best guess: one collection pass)
- Acceptance: a wrong count fails the test, proven red
- Depends on: the inventory regenerated (Sprint 35 minor item)

**F215. Every commit for a task needs that task's timer running (~30m [no-history], zero metered) Priority 30**
- Phase: tooling (Sprint 34 retrospective i6, option b, 2026-11-24)
- Platform: N/A (`.githooks/commit-msg`, `scripts/check_commit_issue.py`)
- Today the hook requires a running timer for `feat:` and `fix:` commits only. Sprint 34 timed G at 9 of 60 planned minutes and H at 2 of 45, because their `docs:` commits ran with no timer or under another task's
- Scope: a commit naming a task issue requires that issue's task timer, whatever its type, `docs:` included
- Test impact: about +1 s per suite (best guess: a few hook cases)
- Acceptance: a `docs:` commit naming an issue whose task is not timed is refused, proven red; one with the timer passes
- Depends on: nothing

**F216. The tag hook reads the command word by word (~60m [no-history], zero metered) Priority 32**
- Phase: tooling (Sprint 34 retrospective i9, option a, 2026-11-24; D7 option 3)
- Platform: N/A (`.claude/hooks/block_frozen_history_rewrite.py`)
- Sprint 34's code review found 4 delete shapes the pattern match missed, and the security review 5 more ways past it: git global options, grouped flags such as `-fd`, quoted refspecs, `update-ref --stdin` and `push --mirror`
- Scope: split the command with `shlex`, skip git's global options, and check each argument against the filing tags
- Test impact: about +2 s per suite (best guess: about 15 parity cases)
- Acceptance: one test per shape above, each refused and proven red; the allowed look-alikes (reading a tag, listing tags) passed
- Depends on: nothing

**F257. Decisions, Improvements and Requests: one method, one register per sprint, fixed option letters (~150m [no-history], zero metered) Priority 27, Sprint 39**
- Phase: tooling and process (team lead, 2026-12-29, during Sprint 38 planning: "Minor function updates that need to be added to the backlog and target for next sprint - Please implement updates to Decisions, Improvements... as outlined in [the kit prompt] with minor exceptions you propose for differences in this repository")
- Platform: N/A (docs and `experiments/src/test_decisions_stored_in_full.py`; a new reply parser in `scripts/`)
- Source: the kit prompt `IMPLEMENT_DECISIONS_AND_IMPROVEMENTS.v2.md` (SHA-256 6b2b7121fd3f1abf15752c1c3dc2d2446267d632ed76cf832fd2c8afce4b8814), given from the team lead's downloads folder; an ignored copy is kept in `wip/kits/`. The card is written to stand without it
- Today: D and Q items live in `docs/sprints/SPRINT_n_DECISIONS.md`, answered by digit (CLAUDE.md, "if the team lead cannot answer by typing `1`, the format is wrong"); retrospective i items live in the retrospective, lettered a to z with free meanings; there is no Request kind; `test_decisions_stored_in_full.py` (F203) checks the fields `D_FIELDS`, `Q_FIELDS` and `I_FIELDS`
- Scope, what the kit adds:
  - Four kinds: Decision (dN; a question a person must answer is a Decision, so Q folds into d), Improvement (iN, a lasting change, with cause and prevention analysis), Request (rN, an action only a person can take, no options, never a secret value), and Assumption (a gap filled in a person's scope, shown as a Y/N Decision)
  - Fixed option letters: a best approach now, b the same in the backlog, c and d the second approach now and in the backlog, e to i other choices, j measure first, k skip and track (owner and trigger), l skip and close; each approach with one Pros and one Cons line, and a Feasible line (source and date) when it depends on another party
  - One field order for d and i: recommendation line, Source, Decision (or Cause for i), Change, Why now, Value (over 20 sprints for a lasting change: gross and net active and elapsed savings, kept apart), Alternative, Risk, Success, Options, Reply line
  - One register per sprint: an index table (key, status, owner, next action); each item under `### S39-d1` with a matching `<!-- END S39-d1 -->`; statuses Open, Answered, Implemented, Verified (Requests: Requested, Done, Verified) and Deferred, Tracked, Skipped, Superseded, Withdrawn; replies kept verbatim with the reading beside them; corrections appended, never rewritten
  - Reply forms: `d1.a`, `d1 a`, `1. a`, one per line, `r1 done`, plain instructions and "all as recommended"; a "Read as:" echo when a reply is prose, qualified or not the recommended letter; silence is never assent
  - Prepare-then-ask: a cheap, reversible option (30 minutes or less) may be built and verified uncommitted before asking, marked "Prepared and verified", and discarded if not chosen
  - An instruction to act inside a "qq", "FYI" or "Note" message is a direct instruction: record it and carry it out
  - A resume display after a restart or summary: open items in full under "Blocks now" and "Blocks later", each led by a "What waits" line; skipped when nothing is open
  - The display: each item in a fenced `text` block with literal `- ` markers and two-space nesting
- Proposed exceptions for this repository (kit rule -> repository rule -> proposal):
  - Option letters -> CLAUDE.md requires an answer by typing a digit -> **not minor: this reverses a standing CLAUDE.md rule.** Proposal: adopt the kit's letters for items asked from Sprint 39 on, and replace the CLAUDE.md "typing a digit" text and the unindented-options rule with the `dN.a` form; items asked before Sprint 39 keep their numbers, and the parser still reads `d2. 3` for them
  - Field set -> `D_FIELDS` requires What, Why it matters, Kind, Cost, Recommendation, Options -> new field set for Sprint 39 and later registers only; `Kind` (Prevention or Workaround, a team lead rule from Sprint 29) is kept as one line inside Change; old files, and the hash exemptions in the test, are not touched or migrated
  - One register -> i items live in the retrospective -> `SPRINT_n_DECISIONS.md` stays the file name and becomes the one register for d, i and r; the retrospective links to its i keys
  - IDs -> existing keys are uppercase D1 and Q1 -> new keys are lowercase and qualified (S39-d1); old keys unchanged
  - Prepare-then-ask -> plan approval, issues before task files, Criterion H, the protected documents and the no-writes-during-gate rule -> prepare-then-ask never overrides any of them: never a metered device call, never a protected file, nothing outside `wip/` while a gate runs
  - Kit section 10 tests every case -> Sprint 37 D6 option 2 (a format guard on an ordinary document ships without a red proof) -> the parser and the register-index check are code and get red proofs; the rendering checks are done once by eye and recorded
  - Kit examples -> the kit's historical example links another organization's repository, and this repository is public -> no kit text, example or link is copied; the examples are written locally and live outside any live register
  - The status footer -> not in the kit -> still ends every decision-point reply, after the `text` block
- Rule locations to change (git grep, 2026-12-29): `CLAUDE.md` (Things Claude Should NOT Do, first entry and its sub-bullets), `docs/SPRINT_PROCESS.md`, `docs/SPRINT_EXECUTION_WORKFLOW.md`, `docs/SPRINT_PLANNING.md`, `docs/SPRINT_CHECKLIST.md`, `docs/SPRINT_RETROSPECTIVE.md` (step 5), `.github/copilot-instructions.md`, `experiments/src/test_decisions_stored_in_full.py`; the memory notes on question format are updated in the same session. No hook parses decisions
- New files: `docs/DECISIONS_METHOD.md` (the one authoritative method, templates and local examples) and `scripts/parse_replies.py`
- Test impact: about +2 s per suite (best guess: parser fixtures and one register check)
- Acceptance: the method document exists and every rule location above points to it; the register check fails a key indexed but missing, a key present twice, a missing END marker, and a Sprint 39+ d or i item missing a field -> each test proven red; the parser reads each accepted reply form and refuses an ambiguous bare number -> fixtures, proven red; one d, one i, one r and one Assumption rendered in the terminal and checked by eye for literal hyphens and nesting; the Sprint 38 records are unchanged
- Depends on: nothing

**F258. Backlog refinement shown in three parts: the recommendation, every item, and every item's detail (~150m [no-history], zero metered) Priority 29, Sprint 39**
- Phase: tooling and process (team lead, 2026-12-29, the same message as F257: "Please implement updates to Backlog Refinement as outlined in [the kit prompt] with minor exceptions you propose for differences in this repository")
- Platform: N/A (`docs/BACKLOG_REFINEMENT.md`, `docs/ALL_SPRINTS_MASTER_PLAN.md`, `docs/VELOCITY_LOG.md`; a display check in `experiments/src/`)
- Source: the kit prompt `IMPLEMENT_BACKLOG_REFINEMENT.v2.md` (SHA-256 5627b5e9c6116d1bea105d950adeb1c1599ee797edbb05678e84fce5c1bf40e3), kept as an ignored copy in `wip/kits/`. The card is written to stand without it
- Today: refinement runs twice in Phase 8 (Pass 1 completeness, Pass 2 scope); the slate is a summary index of header lines, then cards grouped by phase; completed cards are removed; readiness includes the learning question for experiment cards (P2-A10)
- Scope, what the kit adds:
  - A reconciliation report before any candidate: counts closed, open issues reconciled, always-included items with their age, totals by priority, blocked and stale counts, corrections and gaps
  - The display, saved to a file and shown in chat, identical: (1) Recommendation in numbered execution groups, each card with ID, title, description, value, estimate, platform, readiness and priority, ending with "Departs from" and "Decisions needed at planning"; (2) All backlog items, one bullet each in dependency-adjusted priority order, then HOLD items with reasons; (3) Details, nine fields per item (Priority, Estimate, Phase, Platform, Issue, Summary, Scope / Acceptance, Depends on, Readiness), then HOLD details, then open d, i and r items in full (F257's format)
  - Placement rules kept as a short numbered list owned by the team lead (defaults: 1 owner commitment, 2 always-included, 3 prerequisites first, 4 remaining work beside its open card, 5 periodic reviews), each moved card naming its rule
  - Readiness states: Ready, Needs Clarification, Needs Research, Blocked, Too Large, Needs Refinement; HOLD with reason, owner and release trigger
  - A carrier card for a partly delivered card, placed directly after it
  - A premise check for a recommended card whose evidence is older than three sprints or that depends on another party: "Premise verified <date>: <how>"
  - Estimate anchors per task kind: the median actual of the last five measurements times about 0.8 to 1.4, recomputed at each retrospective
  - Scope replies: "approve 1-4", "all but 3", "1-2 and 4", "all as recommended", or pasted lines, where a line that matches the start of an item selects the whole item, only non-matching text is direction, and an item no line matches becomes a Y/N Assumption; a "Scope read as:" echo; a late addition is included with a delta line and no Decision unless asked
- Proposed exceptions for this repository (kit rule -> repository rule -> proposal):
  - Issue field on every card -> the F#-only rule (Sprint 2): no issue number appears in a candidate presentation, and issues exist per sprint task, not per card -> drop the Issue field; Details has eight fields; "Issue #N" stays the ID only for an issue with no card
  - Delivered cards kept with their disposition -> completed cards are removed, and history lives in the sprint summary and git -> keep removal; the disposition goes in the refinement file and `SPRINT_n_SUMMARY.md`
  - Display in priority order -> master plan cards are stored under phase headings -> storage keeps the phase headings; the display orders by priority and names each card's phase
  - Nine fields on every card -> about 50 open cards use the header line plus Phase, Platform and Depends on -> no bulk migration (about 50 cards x 5-10 minutes = 4-8 hours, beyond the 1-2 hour sprint target); a card gains Summary, Readiness and "Last reviewed" when it is next touched or recommended; the header line (estimate, metered seconds, priority) stays, because Criterion H needs the seconds in sight; experiment cards keep the learning question
  - Details for every item on screen -> about 50 cards make a display of several hundred lines -> on screen: Details for recommended, new, changed and HOLD-changed cards; the saved file holds Details for all, and the status line names it. The team lead may refuse this exception and take the full display
  - Always-included class (dependency-bot updates and security findings) -> the repository has no Dependabot configuration and pip-audit is not installed -> the class is security findings from pip-audit at High or above (F258 adds pip-audit to the development lock with a dated header line); outdated packages are reported but not always-included, because a major bump such as numpy 2 is a scope choice; age limit 2 sprints; the registry is PyPI
  - Estimate anchors table -> `docs/VELOCITY_LOG.md` already records planned and actual minutes per task with a kind column -> the anchors table goes at the top of the velocity log, one row per kind (tooling, docs, experiment with no device, device lane, learning documents), computed by a script from the log rows
  - Kept as they are: the Pass 1 and Pass 2 split (the kit's reconciliation is Pass 1's report), the learning-question readiness rule, numeric priorities in steps of 10 and 2, and the `docs: Backlog refinement - <date> - <summary>` commit
- Test impact: about +3 s per suite (best guess: one display check and the scope-reply fixtures)
- Acceptance: `docs/BACKLOG_REFINEMENT.md` holds the display rules once and the checklist and Phase 8 workflow link to it; the display check fails a card in Recommendation missing from Details, an ID present twice, a moved card with no rule, a carrier away from its card, a HOLD card outside the HOLD section, and a saved file that differs from the shown display -> each proven red; the scope-reply parser (F257's module) reads each form above, and the pasted-line rules have fixtures -> proven red; the anchors table is generated from the log; the Sprint 40 refinement is the first run under the new rules (F258 itself runs in Sprint 39, after the Sprint 39 refinement)
- Depends on: F257 (the register, the IDs and the reply parser)

### Paper (Stages 4-6)

### Finalize (Stages 7-8)

(F198 F188 extended, F200 Experiment 3's release rule, F201 the 0.1% alert budget, F202 the push gate's `--base` check: ALL COMPLETED in Sprint 34, merged via PR #134 (main PR #144); history in SPRINT_34_SUMMARY.md. Removed from candidates per convention.)

(F35 interpretation-layer tests, F41 mechanism correction (A20), F42 review findings, F43 IEEE-CIS AUC-ROC, F44 figure resolution, F45 evidence guard, F46 QCi grant and ceiling probe (A21), F47 metered-call wrapper: ALL COMPLETED in Sprint 11, merged via PR #66 (main PR #70); history in SPRINT_11_SUMMARY.md. Removed from candidates per convention.)

(F66 Copilot reviewer-request procedure: COMPLETED in Sprint 14, and CORRECTED
again during it: the working call is GraphQL requestReviews with botIds, not
userIds, and REST returns HTTP 200 while attaching nothing. Removed per convention.)

(F48 shell-metacharacter hook: COMPLETED in Sprint 14 after three iterations, each
correction driven by a false positive against a real command. Removed from
candidates per convention.)

(F71 CHECKLIST restructure and F72 reference-paper library: COMPLETED in Sprint 14.
See SPRINT_14_SUMMARY.md and CHANGELOG.md. F72's design is ADR-0015, whose live copy
moved to EvidenceBasedDB; its build is F77. Removed from candidates per convention.)

### External (team-lead-owned, parallel)

(F11 QCi sponsorship letter send: COMPLETED by the team lead 2026-08-30. F12 portal verification and F15 best-practices/ADR review: COMPLETED in Sprint 2, merged via PR #2; history in SPRINT_2_SUMMARY.md. All three removed from candidates per convention.)

(F4 H6 representation arm, F14 eqc-models feedback package, and F16 minimal CI: COMPLETED in Sprint 9, merged via PR #53 (main PR #54); history in SPRINT_9_SUMMARY.md. All three removed from candidates per convention.)

### HOLD Items (post-submission)

**THE HOLD CONDITION EXPIRED 2026-09-12 when the submission was filed.** Every
item below was held for one reason -- it must not compete with the submission --
and that reason is gone. They are NOT automatically live: "no longer blocked" is
not "selected", and the team lead sets priority. But they should be read as
candidates at the next refinement rather than skipped as held. (F39 was on this list and is
now done: ADR-0014 was accepted in Sprint 14 and its build is F77.)

Flagged rather than re-prioritized: re-scoring nine cards is a scope decision,
not a sweep correction.


**F5. SPECTRA in-segment replication, block B4 -- CLOSED into F90 (2026-10-03)**
- **CLOSED.** F93's reconciliation established that F5, F2b's B4 line and F90 are the same block from three angles. The team lead approved the block on 2026-10-03 and F90 is the surviving card. Nothing here is lost: F5's angle was in-segment replication at 3 cells x 5 seeds, which F90's card now carries as a sizing input rather than a separate item
- Phase: Experiments (moved to HOLD by team lead 2026-09-08 at Sprint 10 refinement)
- Platform: SPECTRA, Dirac-3
- 3 strongest cells x 5 seeds; random-segment negative control machinery reused for fraud transfer
- **Why HOLD**: originally, the QCi grant, then only acknowledged. **That reason is stale**: the grant arrived 2026-09-09 and 1,681 s remained (2026-09-23). The live reason is that F90 is the same block from another angle and must be reconciled with it before either is scheduled (corrected in the Phase 8 sweep, 2026-09-23)
  **The four records are reconciled in `docs/SPECTRA_BLOCK_RECONCILIATION.md` (F93, 2026-10-02), which also records that QCi was SENT 30 fits at 91-136 variables for 270 s. The configuration choice is open and is the team lead's.**
- Depends on: QCi grant; F2 approval pattern

**F30. Concurrent Dirac-3 submission with bounded in-flight requests (~4h build + 1h dry run) Priority HOLD**
- **QCi answer (2026-10-20, A5)**: Dirac-3 and Dirac-3S are two separate devices, both running 24x7, and the account can use either. There are no special-queue hours
- **F138 re-check (2026-10-13)**: `eqc-models` 0.22.1 describes Dirac-3S as "special queues", with no stated hours. The queue measurements below were taken on `dirac-3` and may not apply to `dirac-3s`
- Phase: Phase 2 preparation / infrastructure (team-lead request 2026-09-04)
- Platform: Dirac-3 (offline-testable; gated live vetting of 2-3 calls only)
- **Default device is now Dirac-3S (2026-10-16, Sprint 26 Decision 11).** Live vetting goes to Dirac-3S. F142 measured its queue under 1 s on all five jobs, all late at night, so this card's premise (queue wait dominates) is unmeasured on Dirac-3S in the daytime
- Dirac-3 queues one job at a time, so a 4-5 QPU s fit cost ~85 s of wall clock in Sprint 4; nearly all elapsed time is queue wait. Multiple requests CAN be enqueued concurrently, via separate processes or async submission inside one program
- Design: a BOUNDED window (default 4) of in-flight requests, topping up by one as each completes. Metered calls cannot be wasted, so the window is deliberately small: a reboot or network failure risks only the in-flight requests, never a 20-call block
- Crash safety: a durable job ledger records submission intent and job ids before each call, so a restart retrieves results for in-flight jobs instead of re-billing them
- Preserves every existing guard: spend caps computed against projected spend INCLUDING in-flight requests, frozen identical-config retry rule, B1 hash verification, unparseable-billing charge
- Fully tested offline first (fake client simulating queue latency, out-of-order completion, crash-restart, failed job, unreadable billing); only then 2-3 real calls at window size 2, on explicit approval
- Full card drafted at docs/sprints/drafts/F30_CARD_DRAFT.md
- **Measured queue behavior, 2026-09-09**: the F46 probe submitted at 14:33 local was still queued 52 minutes later, having spent ~97 CPU-seconds on its local pool build. Flat CPU against growing wall clock is the signature of queue wait, not computation. The team lead reports the queue is ALMOST ALWAYS EMPTY AFTER 5PM LOCAL, so wall-clock cost is a function of WHEN a block runs, not what it computes
- **The team lead's intent for this card**: enqueue 4 or more jobs at once so they run CONSECUTIVELY, raising the odds they execute back to back rather than each paying a fresh queue wait. That is a different and stronger value case than the throughput argument below
- Value was judged to arrive with Phase 2 volume (81+ fit grids), and that judgment was made against a free tier with 163 spent seconds. With 3,000 granted seconds (F46) and queue wait as the binding cost rather than device seconds, the case is stronger: whenever a session needs more than one or two fits, serial submission wastes most of the wall clock. Still not recommended BEFORE submission, on calendar grounds alone
- Depends on: nothing to build; live vetting needs F141, spent (corrected 2026-10-18, Pass 1: shipped in Sprint 26) (corrected 2026-10-13, Pass 1: the F138-then-F139 gate and the F124 rank-1-first gate are both spent); live vetting needs team-lead approval (Criterion H)


**F116. G2 entanglement ablation on the SV1 simulator (~3h [no-history]) Priority 24, Sprint 38**
- **Rewritten 2026-12-11 (F244, Sprint 37 D4 option 1)**: runs on the suite F244 checked on F106's circuit (`experiments/phase2/src/f244_suite.py`, `docs/phase2/F244_SUITE.md`): the ablation's two circuits (entangling terms on and off) as exact states on Aer statevector and PennyLane `lightning.qubit`, each held to fidelity 1 - 1e-10 against the NumPy reference, and as counts at 1,024 shots on Aer and on qBraid's free `mimiq-sv` (zero credits, through `require_free` and the balance check). Circuits compiled with Qiskit level 1 (F245). Priority 44, Sprint 38
- Phase: Phase 2, gate-based arm (added 2026-10-03). Joint entangling terms ON against OFF, all else identical, with a paired bootstrap CI on the gap
- HOLD until F106 shows the circuit is not dequantized. **2026-10-19 (Pass 1): F106 reported inconclusive in Sprint 27** (not shown dequantized, and level with GAM, GA2M and HGB inside wide intervals), so the hold condition is neither met nor ruled out. Whether a larger test fold should settle F106 first is a Pass 2 scope question
- **2026-12-09 (team lead, Sprint 37 D1: "Take all the full-gate hardware simulators off of HOLD")**: leaves HOLD when F244 lands, at the priority and on the suite Sprint 37 D4 sets; F244 rewrites this card for the suite
- **2026-12-10 (Sprint 37 D4 option 1, with the team lead's addition "take the other full-gate simulator backlog items off hold for next sprint")**: off HOLD now, priority 44, Sprint 38. F244 rewrites it for the suite in Sprint 37
- **Changed 2026-11-30 (team lead: "full-gate experiments on pennylane simulator and qiskit simulators")**: the ablation runs on free local simulators through F236 (PennyLane, Qiskit Aer and the NumPy reference), not on SV1, so it needs no paid Braket time. Under P2-A10 an inconclusive F106 no longer holds it: the run is labeled exploratory. Its priority is set at the Sprint 37 refinement (Sprint 36 D2 option 2). Depends on: F236 part 1

**F117. G4 noise as regularizer: DM1 simulator, then the cheapest hardware (~4h + paid Braket time) Priority 46 (simulator part), not selected for Sprint 38; hardware step HOLD**
- **Rewritten 2026-12-11 (F244)**: the simulator part runs on the suite F244 checked on F106's circuit (`experiments/phase2/src/f244_suite.py`, `docs/phase2/F244_SUITE.md`): the error sweep as depolarizing noise on Aer's density-matrix method (checked exact against the reference in F244), plus the IQM Garnet noise model (`fake_garnet.py`) as a named-device point, whose distance from the exact distribution F244 measured (TVD 0.18 at 8,192 shots on F106's circuit). Priority 46 (simulator part), Sprint 38; the paid hardware step stays HOLD
- Phase: Phase 2, gate-based arm (added 2026-10-03). Per-gate error rates 0.000 to 0.015; the published prediction for a tuned baseline is degradation
- HOLD: Phase 2, needs paid Braket time and F116
- **2026-12-09 (team lead, Sprint 37 D1: "Take all the full-gate hardware simulators off of HOLD")**: the simulator part leaves HOLD when F244 lands, at the priority and on the suite Sprint 37 D4 sets; F244 rewrites this card for the suite. The "cheapest hardware" step stays HOLD
- **2026-12-10 (Sprint 37 D4 option 1, with the team lead's addition)**: the simulator part is off HOLD now, priority 46, Sprint 38. The paid "cheapest hardware" step stays HOLD
- **Changed 2026-11-30 (same request as F116)**: the simulator part runs free and locally through F236: the per-gate error sweep (0.000 to 0.015) as depolarizing noise on Qiskit Aer's density-matrix method and PennyLane's `default.mixed`, the two checked against each other at a few rates. Only the "cheapest hardware" step still needs paid Braket time and stays HOLD. Priority of the simulator part set at the Sprint 37 refinement. Depends on: F236 part 1; F116

**F118. Latency benchmark p50/p95/p99 against the 100-300 ms envelope (D10) (~unknown) Priority HOLD**
- Phase: Phase 2, resourcing (added 2026-10-03, from the checklist). Phase 1 states the envelope as a target, not a measurement
- HOLD until the Phase 2 brief

**F119. Calibration layer fit (D1) (~unknown) Priority HOLD**
- Phase: Phase 2, resourcing (added 2026-10-03, from the checklist). Phase 1 specifies the layer and does not fit it
- HOLD until the Phase 2 brief

**F120. Structural feedback audit: delay, censorship, corruption, decline rate (~unknown) Priority HOLD**
- Phase: Phase 2, ceiling methodology (added 2026-10-03). Proxies for the four impairments in the payments-network regret floor (arXiv:2605.27557); that paper gives no estimation procedure
- HOLD: most proxies need sponsor data that a public dataset does not carry. Say so plainly where one cannot be estimated
