# Sprint 35 Plan: The 5% Alert Budget and Experiment 3's Amendment

**Sprint**: 35 | **Branch**: `feature/20261125_Sprint_35`
**Planned**: 2026-11-28, revised 2026-11-29 (F219, F220) | **Status**:
APPROVED 2026-11-29 (team lead: "Sprint plan approved as amended (with
any comments I provided), proceed with execution."). Draft PR #145.
Issues: A #146, H #147, B #148, C #149, D #150, F #151, E #152, G #153
(closed, done in 73a22b0).
**Scope** (team lead, 2026-11-28, D1 option 1): F217, F203, F25 part 1
(amendment P2-A11 and the emulator arm), the F178 update, and the two
minor items. Added 2026-11-29: F219 (executed) and F220 (Q1 option 1).
**Metered seconds**: 0. No task calls a device or a paid service. The
allocation read (Task F) is an HTTP GET that submits no job
(`experiments/src/check_allocation.py`).

## Objective

**Make the 5% alert budget part of every new scored result, change why
an experiment runs to what it can teach, and make Experiment 3's device
run ready for the team lead's review.**

- The team lead on 5%: "many fraud teams have other tools that may rule
  out some of the 5% or to rank them in different order based on
  customer or account or transaction type... So this gives the team more
  to work with and a better means to prioritize on a wider scale."
- The team lead on why to run (2026-11-29): "I would like to run
  experiments even if they cannot prove successful (better predictions)
  because we can learn something from it." And: "we were not accepted
  into phase 2 ... we are not absolutely restricted to them and will
  adjust as needed - please bring up situations like this for
  decisions".

Work:
- F217: amendment P2-A9, then the 5% block in `outcome_record.record`
  and the guard's term.
- F220: amendment P2-A10 and the rule documents: an experiment runs
  for what it can teach; an unmet release rule labels a run
  exploratory instead of blocking it; every experiment that can score
  rows is scored.
- F25 part 1: amendment P2-A11 under P2-A10, and an integer-level
  emulator run on each instance, measured against exact and greedy and
  scored on the next fold (D2 option 1).
- F203: every question, decision and improvement stored in full, with
  a check.
- F178: the learning documents' per-sprint update.
- Minor items: regenerate the test inventory; read the allocation
  balance.
- F219: done 2026-11-29 (73a22b0).

F218 (the device run) is Sprint 36; F221 (the emulator improved from
the device comparison) follows it.

## Decisions

- **D1** (2026-11-28): option 1.
- **D2** (2026-11-29): option 1, through Q1 option 1.
- **Q1** (2026-11-29): option 1. Full text:
  `docs/sprints/SPRINT_35_DECISIONS.md`.

## Pre-kickoff (Phase 2)

- Sprint 34 merged to `develop` (PR #134, 2026-11-25) and released to
  `main` (PR #144). Issues #135-#143 are closed.
- `origin/develop`'s tree is identical to the Sprint 34 tip d113d5f.
  CI is green on 8cc1613 (draft PR #145).
- Dependency scan, 2026-11-28: `pip-audit` on the lock file finds no
  known vulnerability. No bump is proposed. Note for F218: `eqc-models`
  0.22.1 has 0.22.3 available.

## Plan-to-branch-state verification (3.2.2.1)

Checked 2026-11-28 and 2026-11-29. Read-only, zero metered, not
evidence.

- **F217: confirmed.** `outcome_record.py` has `ALERT_BUDGET = 0.005`
  and `LOW_BUDGET = 0.001`; the guard's `low_budget_problem` is the
  form the 5% term copies. The last entry is P2-A8.
- **F220: confirmed.** The submitted text says "The device arm (F25)
  does not run until this release rule is met" (Experiment 3) and that
  a design that fails means "no device quote is carried forward". It
  defines exploratory work (section 1). P2-A10 changes how these rules
  apply; the submitted text is not edited.
- **F25: confirmed, one finding (D2, answered).** `dirac3_emulator.py`
  has `exact` and `emulate` modes, continuous only. Experiment 3's
  results hold no test score, and the Hamiltonian is built on the
  evaluation month's predictions, so the score uses the next fold.
- **F203: confirmed.** No test reads a decisions or retrospective
  file's fields.
- **F178: confirmed.** Versions 1.7, 1.6 and 1.6.
- **Minor items: confirmed.** `scripts/test_inventory.py`;
  `check_allocation.py --record`.

Amendment order in the file: P2-A9 (A), P2-A10 (H), P2-A11 (B).
**Renumbered 2026-11-29 at Task A's start**: the amendments file's form
check (`test_phase2_prereg_amendments.py`) requires numbers with no gap
in the order written, so the earlier labels (F25's amendment as P2-A9,
the 5% entry as P2-A10, the run rule as P2-A11) could not be kept. Each
entry's content is unchanged; only its number follows the order of
writing. The decisions files carry a dated note.

### Show each rule can fire (Sprint 25 IMP-2, Sprint 28 IMP-5)

- **F217's term**: a scored file not on the filing list and without
  the 5% figures fails; a file on the list passes; a file with them
  passes. Each is proven red. Every scored file on disk today is on the
  list, so the term is green at the start.
- **F25's integer mode**: on small cases (up to about 10 variables) it
  matches exact enumeration. Reference where the check must fire: the
  continuous `exact` mode, whose answer is off the integer grid. Each
  refusal is in a named `require_*` function with its own test, proven
  red (Sprint 34 i1).
- **F203's check**: a D entry lacking any one of What, Why it matters,
  Kind, Cost, Recommendation or Options fails, one test per field; Q
  and i likewise. Each is proven red. Older files either pass or are
  listed as exempt, a list that may only shrink.
- **F220 and F178**: no rule; the hash test of the submitted text and
  `test_learning_docs.py` stay green.

## Tasks

| Task | Card | What | Est | Runtime | Depends on |
|---|---|---|---|---|---|
| A | F217 | P2-A9 first; then `outcome_record.record` writes the 5% block; the guard gains the term with its filing list; no result rewritten | 45 | - | - |
| H | F220 | P2-A10 (the run rule, the exploratory label, the learning question, scoring everywhere); CLAUDE.md, `SPRINT_PLANNING.md` and `BACKLOG_REFINEMENT.md` say the same, and that the Phase 1 and 2 rules are now chosen defaults raised as decisions | 45 | - | A |
| B | F25 | P2-A11 under P2-A10: the learning questions (emulator against exact, greedy and later Dirac-3S, and what each gap would change), the instances, the metric and margin, F218's calls and seconds cap, the emulator measures, and the test score on the next fold; shown for review | 30 | - | H |
| C | F25 | The integer-level mode (16 levels, 200:1, 8 samples), tested against exact enumeration; each instance run; per instance, the objective gap to exact, learners shared and sample spread for exact, greedy and the emulator; greedy's and the emulator's selections scored on the next fold with the block at 0.5%, 0.1% and 5%; a result file with provenance | 110 | first instance timed; cap 15 minutes for all six, else stop and report | A, B |
| D | F203 | The check above | 45 | - | - |
| F | minor | Regenerate the inventory from the Phase 5 full run (10); one allocation read with `--record` (5) | 15 | - | - |
| E | F178 | Each document's next version; F217, F220 and C's result where the documents describe them | 45 | - | A, C, H |
| G | F219 | Done 2026-11-29 (73a22b0): the plan shown for approval and open items re-asked in full | 15 | - | - |

**Derived total: 350 minutes of work** (45 + 45 + 30 + 110 + 45 + 15 +
45 + 15), of which G's 15 is spent. C is 75 (the emulator arm) plus 25
(the next-fold score, D2) plus 10 (the measures against exact, Q1).
`[no-history]`: H, B, C and D. F217's basis is F201 (planned 45,
measured 48). Phase 3, the reviews and the retrospective are not in
these figures.

**About 5.8 hours against the 1-2 hour target.** D, F and G do not
depend on the others.

### Task order

1. **A** (F217).
2. **H** (F220): the new rules before the amendment written under them.
3. **B** (P2-A11): before the emulator runs; git records the order.
4. **C** (the emulator arm).
5. **D** (F203).
6. Phase 5: the suite by risk, **F** (the inventory from that run, the
   allocation read), the plan's criteria walked, fresh-eyes review of
   C's result before its write-up.
7. **E** (F178), last, in parallel with the reviews.

## Acceptance criteria

- P2-A9 is committed before the code; a new scored file without the
  5% block fails the guard, proven red; no existing result rewritten.
- P2-A10 is committed before P2-A11; CLAUDE.md, `SPRINT_PLANNING.md` and
  `BACKLOG_REFINEMENT.md` state the run rule, the exploratory label,
  scoring everywhere and the chosen-defaults rule; the submitted text's
  hash test is green.
- P2-A11 is committed before C's first run, states its learning
  questions and every field of filed commitment 2, and is listed for the
  team lead's review at Manual Validation.
- The integer mode matches exact enumeration on every small case; each
  refusal has its own test, proven red.
- One result per instance, with provenance, giving for exact, greedy
  and the emulator the objective gap to exact, learners shared and
  sample spread, and each scored selection's block at 0.5%, 0.1% and 5%.
- F203's check fails an entry missing any required field, one test per
  field, each proven red.
- The learning documents are at their next versions and
  `test_learning_docs.py` is green.
- The inventory is regenerated; one allocation read is recorded.

## Risks

- **The next fold may not be buildable in about 25 minutes.** C checks
  it first; if not, C stops and reports, and the team lead decides.
- **Exact on the six instances.** Exact enumeration works on small
  cases only. On the six instances "exact" is the best classical answer
  found (SCIP within its cap, or greedy), a bound and not a proven
  optimum; the result says which.
- **The emulator is not the device.** It models the 16-level grid and
  the 200:1 resolution, not the device's physics. P2-A11 says so.
- **Exploratory results read as claims.** P2-A10 requires each
  exploratory result to carry the label wherever it is cited.
- **Sprint length.** About 5.8 hours. If time runs short, the team lead
  decides what moves (Class 3).
