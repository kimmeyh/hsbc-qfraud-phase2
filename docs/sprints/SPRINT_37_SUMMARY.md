# Sprint 37 Summary: S on a Later Month, Six Device Blocks, a Non-Convex Problem, and a Free Gate Simulator Suite

**Sprint**: 37 | **Dates**: 2026-12-09 to 2026-12-17
**Branch**: `feature/20261209_Sprint_37`
**PR**: #173 to `develop`, merged 2026-12-26. Released to `main` by PR #193.
**Issues**: #174-#191 (Tasks A-R) and #192 (Task T, the retrospective
improvements and the close-out). Task S (the PR 173 review fixes) was
timed under the review rule and had no issue of its own.
**Cards**: F238, F240, F239, F237, F242, F221, F224, F231, F207, F204,
F206, F208, F161, F143, F244, F245, and the learning documents' update
(a standing step). F205's dry run passed and its device block was not
run (D9 option 2); the card stays open.
**Metered seconds**: **1,958** on Dirac-3S, in five blocks, each
approved first (Criterion H): F208 12, F143 210, F161 296, F204 328
(296, then 32 for seed 51 under D15), F206 1,112. Balance 8,320 s
before, 6,362 s after. **qBraid credits**: zero (F244, D5).

Sources: `SPRINT_37_PLAN.md`, `SPRINT_37_VALIDATION.md`,
`SPRINT_37_DECISIONS.md`, `SPRINT_37_RETROSPECTIVE.md`, `CHANGELOG.md`
entries 2026-12-09 to 2026-12-17, git history `1cc8b71..39ebb43`, PR
#173. Written at the Sprint 38 refinement, before planning (3.2.1). The
master plan is not a source.

## The objective, and where it stands

**Learn whether Experiment 5b's segment S holds on a month the proxy
never saw, and run the CVQBoost and QSVM device lanes as experiments;
find a selection problem where Dirac-3S could matter; and stand up a
free full-gate simulator suite with an optimizer in front of it.** Done,
except F205's device block (not run, D9 option 2).

- **Segment S does not hold** (F238, `docs/phase2/F238_S_HELDOUT.md`):
  month 5 mean edge +0.083 with a 99% cluster interval that covers 0,
  month 6 -0.165. Routing S to the proxy is closed.
- **The device reproduces the exact solve on every lane run** (F204,
  F206, F208; F161 and F143). Every in-segment edge on B4's cells stays
  negative on Dirac-3S, with or without the dropped feature, so the
  SPECTRA replication lane closes on both device generations.
- **No non-convex room found yet** (F240,
  `docs/phase2/F240_NONCONVEX.md`): the cardinality form is non-convex
  on 3 of 6 instances, but every annealing seed closes its gap (at most
  6.4e-5). F250 solves it exactly in Sprint 38 (D16).
- **The emulator matches the device** (F221): with no rounding and 2,000
  steps it lands on Dirac-3S's best sample on all six F218 instances.
- **Free full-gate suite** (F244, `docs/phase2/F244_SUITE.md`): five
  exact simulators agree with the NumPy reference; four free qBraid
  cloud simulators are within the sampling bound. No circuit optimizer
  removes a two-qubit gate from F106's circuit (F245). The shape-free
  model was undertrained (F224; F252 continues it).

## What was delivered

- **Task A (F238, #174)**: segment S on months 5 and 6, P2-A18.
- **Task B (F205, #175)**: the dry run (seeds 42 and 43 reproduce F174);
  device block not run (D9 option 2).
- **Task C (F240, #176)**: the non-convex cardinality form, P2-A19.
- **Task D (F239, #177)**: the TFM intake; F246 and F249 carded (D7).
- **Task E (F237, #178)**: the recursive-grep hook.
- **Task F (F242, #179)**: document guards out of the local gate; D6
  option 2 (which document guards need a red proof).
- **Task G (F221, #180)**: the emulator's settings fitted to F218's
  device samples.
- **Task H (F224, #181)**: the Riemannian, shape-free model, P2-A22.
- **Task I (F231, #182)**: selection over time windows, P2-A21; no lead.
- **Task J (F207, #183)**: B5's QSVM on the emulator, P2-A20.
- **Task K (F208, #184)**: the QSVM on Dirac-3S, 12 s.
- **Task L (F204, #185)**: the ULB proxy pool on Dirac-3S, 328 s,
  P2-A29 and P2-A30 (P2-A31 corrects P2-A30's stated cause).
- **Task M (F206, #186)**: SPECTRA on Dirac-3S, 1,112 s.
- **Task N (F161, #187)** and **Task O (F143, #188)**: B4's cells on
  Dirac-3S, 296 s and 210 s, P2-A27 and P2-A28.
- **Task P (F244, #189)**: the free simulator suite; F116, F117, F187
  and F191 rewritten for it.
- **Task Q (F245, #190)**: circuit optimizers and the QML packages.
- **Task R (#191)**: the learning documents' next versions, updated
  again on 2026-12-14 for the device results.
- **Task S**: PR 173 review fixes.
- **Task T (#192)**: retrospective i1-i6 applied (i1 as P2-A32), F253
  and F255 carded, close-out.

## What the reviews found

- **Fresh-eyes review (Tasks A and C)**: one code defect (F238's
  completeness check would have refused every rerun), two wrong figures
  and four overclaims in F238's and F240's pages. All fixed and dated.
- **Phase 5**: two guards failed in the full parallel run, fixed in
  07b933b.
- **CI**: red three times on guards the local gate did not select
  (`test_complete_checked`, the `.env` reader and an untested module,
  P2-A29's kind line and unranged responses), and 33 changed refusal
  lines no test ran. Each was fixed. Retrospective i2 makes the pre-push
  gate run the refusal check.
- **PR #173**: seven findings and one Copilot item, fixed in 3958cfb and
  3fa3ac2.
- **Improvement commits**: one short review, one finding (a checklist
  line), fixed in 455319f.
- **CI**: green on 39ebb43, the `test` job included.

## Decisions

- **At planning**: D1 (the scope as written), D2 option 2, D3 option 1
  (F193 to Sprint 38), D4 option 1 (F116 and F117 off HOLD for Sprint
  38), D5 option 1 (qBraid's free simulators).
- **During execution**: D6 option 2, D7 option 1 (F246, F249), D8 option
  3 (no card after F240), D9 option 2 (F205 not run), D10 to D14 option
  1 (five device blocks approved), D15 option 1 (F204's seed 51).
- **At Manual Validation**: D16 option 1 (F250), D17 option 1 (F252),
  D18 option 1 (F253).
- **At the retrospective**: "i2 ... a", "i3 ... c", "i4 ... a", "i5 ...
  a", "i6 ... a", "i7 ... d"; i1 option a (answered at Manual
  Validation). i7 became F255.

## Effort

The 18 planned tasks were estimated at 1,845 minutes and recorded 842
active minutes (0.46). N and O ran in parallel, and the log counts
their shared time in full in both rows, so 842 counts that time twice.
The 12 tasks with no device block ran at 342 of 1,365 minutes (0.25).
The six device-lane tasks (B, K, L, M, N, O; B's block was not run)
ran at 500 of 480 (1.04), with approval and queue waits outside the
active time. Unplanned: Task S 27 minutes, Task T 51 minutes. Rows are
in `docs/VELOCITY_LOG.md`.

## Next sprint readiness

Sprint 38 runs on `feature/20261226_Sprint_38`, cut from the Sprint 37
branch (6.6) and brought level with develop. Its scope is chosen at the
Sprint 38 refinement (Sprint 38 D1).
