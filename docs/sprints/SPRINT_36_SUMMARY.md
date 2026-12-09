# Sprint 36 Summary: The Dirac-3S Run Beside the Emulator, and Three Gate Simulators

**Sprint**: 36 | **Dates**: 2026-11-30 to 2026-12-08
**Branch**: `feature/20261130_Sprint_36`
**PR**: #170 to `develop`, merged 2026-12-09. Released to `main` by PR #172.
**Issues**: #160-#169 (Tasks A-J) and #171 (Task L, the retrospective
improvements, D8 and the close-out)
**Cards**: F222, F229, F233, F223, F218, F227, F197, F210, F236, and
F178 closed into a standing step of every sprint
**Metered seconds**: **43.0**, in F218's block (6 Dirac-3S calls,
approved as D3).

Sources: `SPRINT_36_PLAN.md`, `SPRINT_36_VALIDATION.md`,
`SPRINT_36_DECISIONS.md`, `SPRINT_36_RETROSPECTIVE.md`, git history
`e56e3f3..64c9d67`, PR #170. Written at the Sprint 37 refinement,
before planning (3.2.1). The master plan is not a source.

## The objective, and where it stands

**Run Experiment 3 on Dirac-3S beside the emulator, on exactly the same
problem, and start gate-based experiments on free simulators.** Done.
The device run answered its question, and the answer was decided by
the problem, not the device.

- F223 chose the continuous form with the native sum constraint (P2-A13):
  it keeps the most data after the rounding (worst instance 0.880
  correlation; both integer forms 0).
- F218 ran that form on Dirac-3S: 6 calls, 43.0 s. The confirmatory
  test is not met (42/mid: the device 3.84e-4 worse than greedy), and
  the device is below greedy and the best classical answer on all six
  instances (P2-A17, `docs/phase2/F218_DEVICE.md`).
- On this form the problem is strictly convex (the review's figures,
  Unverified until F240), so a classical solver finds the same optimum
  and the run could not show an advantage. F240 (D7) looks for a
  non-convex problem before more device time.
- Experiment 5b (F197): the proxy is accepted on segment S only, HGB
  nowhere, W not scored; exploratory under D5 (P2-A16). F238 checks S on
  a later month.
- F236: three simulators agree on F106's circuit to fidelity
  1 - 6.4e-15 (P2-A14); shot noise moves the circuit's rank among its
  twins, not recall at the budget (P2-A15). F187 re-estimated: one
  20-qubit fit is about 17.7 hours on this laptop.

## What was delivered

- **Task A (F222, #160)**: `budget_met` and precision in every new
  budget entry, with a guard.
- **Task B (F229, #161)**: the dynamic range of every stored device
  problem (`f229_dynamic_range.json`); F218's six ranged from their
  stored arrays after the run.
- **Task C (F233, #162)**: the PR 145 review's test-depth items.
- **Task D (F223, #163)**: P2-A13, the form, and the emulator on it.
- **Task E (F218, #164)**: the Dirac-3S run, its write-up and P2-A17.
- **Task F (F227, #165)**: proof mutations in memory.
- **Task G (F197, #166)**: Experiment 5b's run and write-up.
- **Task H (F210, #167)**: `select_proofs.py --refusals`.
- **Task I (F236, #168)**: the simulators, the shot-noise run and the
  page `docs/phase2/F236_SIMULATORS.md`.
- **Task J (F178, #169)**: the learning documents' update, now a
  standing timed task of every sprint.
- **Task L (#171)**: retrospective i2-i5 and i7; D8 option 1 (CI runs
  no red proofs and has no time limit).

## What the reviews found

- **Fresh-eyes reviews**: Experiment 5b and F218, each before its
  write-up.
- **Phase 5**: 38 figures the figure guard could not resolve, and a
  stale F229 result (fixed; retrospective i2).
- **CI**: 10 untested refusals over two pushes, before F210 existed.
- **PR #170**: four findings, fixed in ab063cf (F218's resume, the
  absolute-path guard, replace reasons, review figures relabeled
  Unverified). Three lower-confidence items were not fixed (i6, skipped
  and tracked). Copilot: no open issues.
- **Improvement commits**: one short review, nine findings; seven fixed
  with dated notes, one minor left, one (i2's trigger) left to the team
  lead.
- **Close-out**: CI's full job was cut twice by its 20-minute limit
  while it reran 101 proof files (D8). A proof made stale by F210 was
  found while proving D8's change.
- **CI**: green on 64c9d67, the `test` job included.

## Decisions

- **At planning**: D1 (the scope as written), D2 option 2 (the
  2026-11-16 submission scope retired), Q1 option 1 (F178 a standing
  step), i1 option b (F237).
- **During execution**: D3 option 1 (F218's block approved), D4 option
  2 (F236 part 2 as shot noise), D5 option 1 (Experiment 5b
  exploratory).
- **At Manual Validation**: A1 to A5 ok; D6 option 2 (the result
  rebuilt with relative paths, and a guard); D7 option 1 (F240 carded).
- **At the retrospective**: "i1. e i2. a - only runs when a document
  changes and never in full-suite i3. a i4. c i5. c but I disabled the
  security plugin already  i6. e i7. a".
- **At close-out**: "d8. 1 d9. 1" (CI runs no red proofs and has no
  time limit; F242 carded).

## Effort

The ten planned tasks were estimated at 970 minutes. With the shared
45-minute review session counted once (i4 c), their recorded active
minutes total 635 (A 31, B 27, C 12, D 52, E 217, F 30, G 56, H 12,
I 159, J 39). Task L, unplanned, took 88 active minutes. Rows are in
`docs/VELOCITY_LOG.md`.

## Next sprint readiness

Sprint 37 runs on `feature/20261209_Sprint_37`, cut from develop. Its
scope is chosen at the Sprint 37 refinement (Sprint 37 D1). Every open
card is ranked by what it can teach against its cost (Sprint 36 D2
option 2).
