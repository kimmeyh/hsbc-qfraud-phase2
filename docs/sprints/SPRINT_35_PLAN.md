# Sprint 35 Plan: The 5% Alert Budget and Experiment 3's Amendment

**Sprint**: 35 | **Branch**: `feature/20261125_Sprint_35`
**Planned**: 2026-11-28 | **Status**: DRAFT, for the team lead's approval.
**Scope** (team lead, 2026-11-28, D1 option 1): F217, F203, F25 part 1
(amendment P2-A9 and the emulator arm), the F178 update, and the two
minor items.
**Metered seconds**: 0. No task calls a device or a paid service. The
allocation read (Task F) is an HTTP GET that submits no job
(`experiments/src/check_allocation.py`).

## Objective

**Make the 5% alert budget part of every new scored result, and make
Experiment 3's device run ready for the team lead's review.** The team
lead's reason for 5%, verbatim: "many fraud teams have other tools that
may rule out some of the 5% or to rank them in different order based on
customer or account or transaction type... So this gives the team more
to work with and a better means to prioritize on a wider scale."

- F217: amendment P2-A10, then the 5% block in `outcome_record.record`
  and the guard's term.
- F25 part 1: amendment P2-A9 for the team lead's review, and an
  integer-level emulator run on each instance P2-A9 names (D10).
- F203: every question, decision and improvement stored in full and
  re-asked in full, with a check.
- F178: the learning documents' per-sprint update.
- Minor items: regenerate the test inventory; read the allocation
  balance.

F218 (the device run) is Sprint 36. It cannot start before the team
lead has reviewed P2-A9.

## Decisions

- **D1** (answered 2026-11-28): option 1.
- **D2** (asked with this plan): do F25's emulator results get a test
  score, so they carry the outcome block? Recommended: option 1, the
  next IEEE-CIS fold's evaluation month. Full text:
  `docs/sprints/SPRINT_35_DECISIONS.md`. The tasks below assume
  option 1; option 2's effect is stated.

## Pre-kickoff (Phase 2)

- Sprint 34 merged to `develop` (PR #134, 2026-11-25) and released to
  `main` (PR #144). Issues #135-#143 are closed.
- `origin/develop`'s tree is identical to the Sprint 34 tip d113d5f.
  This branch carries d113d5f plus the Manual Validation and refinement
  commits (62310c4, d9cb5be; documents only). CI's full job is green on
  d113d5f's tree; the draft PR starts a run on this branch.
- Dependency scan, 2026-11-28: `pip-audit` on the lock file
  (`--disable-pip --no-deps`, through `uvx`) finds no known
  vulnerability. `uv pip list --outdated` lists 36 newer versions, none
  marked security. No bump is proposed. Note for F218: `eqc-models`
  0.22.1 has 0.22.3 available; the device client is not changed in
  this sprint.

## Plan-to-branch-state verification (3.2.2.1)

Each card was checked against the repository on 2026-11-28. Probes
were read-only, zero metered, not evidence.

- **F217: confirmed.** `outcome_record.py` has `ALERT_BUDGET = 0.005`
  and `LOW_BUDGET = 0.001` with `LOW_BUDGET_KEY`.
  `test_outcome_record_required.py` has `low_budget_problem` and
  `low_budget_violations`, the form the 5% term copies. The last
  amendment entry is P2-A8, so the new entries are P2-A10 (F217) and
  P2-A9 (F25), as recorded at Manual Validation: P2-A10 is committed
  first, and the file's order states it.
- **F25: confirmed, one finding (D2).** `dirac3_emulator.py` has
  `exact` and `emulate` modes, continuous only (`LEVELS = 200`
  quantization of a FISTA simplex solve); no integer mode. The
  instances are F176's six IEEE-CIS instances (`f176_below_greedy.py`,
  `f188_rounding.py`). **Finding**: their results hold no test score,
  so the outcome guard (`holds_score`) asks for no block, and the
  Hamiltonian is built on the evaluation month's predictions, so those
  rows cannot test the selection. D2 asks how to proceed.
- **F203: confirmed.** CLAUDE.md's first entry and
  `SPRINT_EXECUTION_WORKFLOW.md` invariant 11 name decisions only. No
  test reads a decisions or retrospective file's fields.
- **F178: confirmed.** The documents are at versions 1.7, 1.6 and 1.6.
- **Minor items: confirmed.** `scripts/test_inventory.py` writes
  `docs/testing/F180_TEST_INVENTORY.md` (`test_test_inventory.py`).
  `check_allocation.py --record` appends to
  `experiments/results/allocation_reads.json`, the one place the
  balance lives.

### Show each rule can fire (Sprint 25 IMP-2, Sprint 28 IMP-5)

- **F217's term**: a scored file not on the filing list and without
  the 5% figures fails; a file on the list passes; a file with the
  figures passes. Each is proven red. Reference: every scored file on
  disk today is from before P2-A10, so the term is green at the start.
  The list is a copy of the 0.1% list plus any scored file added since,
  and it may only shrink.
- **F25's integer mode**: on small cases (up to about 10 variables),
  its answer matches an exact integer solve by enumeration. Reference
  where the check must fire: the continuous `exact` mode on the same
  cases, whose answer is not on the integer grid. Each refusal (levels
  out of range, a sum constraint the grid cannot meet, an unknown mode)
  is in a named `require_*` function with its own test, proven red
  (Sprint 34 i1).
- **F203's check**: a D entry lacking any one of What, Why it matters,
  Kind, Cost, Recommendation or Options fails, one test per field; a Q
  entry lacking What or Options fails; an i entry likewise. Each is
  proven red. Reference: Sprint 34's and 35's decisions files and
  Sprint 34's retrospective must pass, or the check names the old
  files it exempts, a list that may only shrink.
- **F178**: `test_learning_docs.py`'s existing checks.

## Tasks

| Task | Card | What | Est | Runtime | Depends on |
|---|---|---|---|---|---|
| A | F217 | P2-A10 in `PREREGISTRATION_AMENDMENTS.md` first (5% beside 0.5% and 0.1% from that commit on, with the team lead's reason); then `outcome_record.record` writes the 5% block as F201 did for 0.1%; the guard gains the term above with its filing list; no result file rewritten | 45 | - | - |
| B | F25 | P2-A9: the setting, the instances, the metric and margin, the family, the call count and seconds cap for F218, the emulator comparison and its metric, and (D2 option 1) the test score on the next fold; committed and shown for review | 30 | - | A |
| C | F25 | The integer-level mode in `dirac3_emulator.py` (16 levels per variable, the 200:1 resolution, 8 samples), tested against exact enumeration; each P2-A9 instance run on it; with D2 option 1, greedy's and the emulator's selections scored on the next fold with the outcome block (0.5%, 0.1%, 5%); a result file with provenance | 100 | first instance timed; cap 15 minutes for all six, else stop and report | A, B |
| D | F203 | CLAUDE.md, invariant 11 and `SPRINT_RETROSPECTIVE.md` step 5 name Q, D and i; the check above | 45 | - | - |
| E | F178 | Each document's next version and change list; F217's rule and F25's emulator result where the documents describe them | 45 | - | A, C |
| F | minor | Regenerate `F180_TEST_INVENTORY.md` from a full local report (10); read the allocation balance with `--record` (5) | 15 | - | - |
| G | F219 | Added 2026-11-29 by the team lead and executed before approval, as permitted: CLAUDE.md, the checklist (Phase 3) and the workflow (invariant 11, 3.7) say the plan is presented on the screen for approval and every open Q, D and i is re-asked in full before its answer is asked | 15 | - | - |

**Derived total: 295 minutes of work**, the sum of the task estimates
(45 + 30 + 100 + 45 + 45 + 15 + 15). Each is its card's estimate except C:
F25's emulator arm is 75 (the middle of 60-90) plus D2 option 1's 25.
`[no-history]`: B, C and D. F217's basis is F201 (planned 45, measured
48). Phase 3, the reviews and the retrospective are not in these
figures.

**The sprint is about 4.9 hours against the 1-2 hour target.** The team
lead chose this scope knowing it was over (D1). D and F do not depend
on the others, so the elapsed time is less than the sum.

**Effect of D2 option 2**: C is 75 minutes and scores nothing; B and
F25's card say Experiment 3 holds no test score. Total 270.

### Task order

1. **A** (F217): before any new scored result.
2. **B** (P2-A9): before the emulator runs, so its settings are fixed
   first; git records the order.
3. **C** (the emulator arm).
4. **D** (F203).
5. **F** (minor items). The inventory is regenerated from the Phase 5
   full local run, so it runs there.
6. Phase 5: the suite by risk, the plan's criteria walked, fresh-eyes
   review of C's result before its write-up.
7. **E** (F178), last, in parallel with the reviews.

## Acceptance criteria

- P2-A10 is committed before the code change; a new scored file
  without the 5% block fails the guard, proven red; no existing result
  is rewritten.
- P2-A9 is committed before Task C's first run and names every field
  of filed commitment 2; it is listed for the team lead's review at
  Manual Validation.
- The integer mode matches exact enumeration on every small test case;
  each refusal has its own test, proven red.
- One emulator result per P2-A9 instance, with provenance; with D2
  option 1, each scored selection carries the outcome block at 0.5%,
  0.1% and 5%.
- F203's check fails a Q, D or i entry missing any required field, one
  test per field, each proven red.
- The learning documents are at their next versions and
  `test_learning_docs.py` is green.
- The inventory is regenerated; one allocation read is recorded.

## Risks

- **The next fold may not be buildable in the time (D2 option 1).**
  Task C checks it first. If the learners' predictions on the next
  month cannot be built in about 25 minutes, C stops and reports, and
  the team lead decides.
- **The emulator is not the device.** Its integer mode is a model of
  the 16-level grid and the 200:1 resolution, not of the device's
  physics. P2-A9 says so, and F218's verdict is against greedy, not
  against the emulator.
- **Results seen before the amendment.** P2-A9 is committed before C
  runs; git records the order.
- **Sprint length.** About 4.9 hours of work. If time runs short, the
  team lead decides what moves (Class 3).
