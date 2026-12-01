# Sprint 36 Plan: The Dirac-3S Run Beside the Emulator, and Three Gate Simulators

**Sprint**: 36 | **Branch**: `feature/20261130_Sprint_36`
**Planned**: 2026-11-30 | **Status**: APPROVED 2026-12-01 (team lead:
"Sprint plan approved as amended"; i1 answered b, so Task K is out).
**Scope** (team lead, 2026-11-30, D1 as written): F222, F229, F218,
F233, F223, F227, F197, F210 and F236; F178 as a standing step of every
sprint, then its card closed (Q1); F13 closed as complete (done in this
plan's commit). Task K is out: i1 was answered b (card F237, Sprint 37).
**Metered seconds**: up to about 795 s on Dirac-3S, in Task E only:
the two cost probes (2 calls, about 195 s, extrapolated from Dirac-3)
and the first run (6 calls, 600 s cap). Both were approved in advance
(Sprint 34 D8). Under D5 option 4 the run's block is still shown to the
team lead for approval before the first call. The allocation balance
was 8,363 s on 2026-11-30.

## Objective

**Run Experiment 3's best possible problem on Dirac-3S and on the
emulator, exactly the same problem on both, and see how they agree or
differ; and stand up three free gate-based simulators that check each
other.**

- The team lead on D5 (2026-11-30): "it only matters that we run the
  best possible run on Dirac-3S and as exact as possible on the
  emulator so we can see how they are the same or different."
- The team lead on F236 (2026-11-30): "would like to do full-gate
  experiments on pennylane simulator and qiskit simulators."

Work:
- The device chain: F222 (the outcome block says when ties made a
  budget miss), F229 (the dynamic range of every device problem), F233
  (tests for the code F223 reruns), F223 (the form Dirac-3S accepts that
  keeps the most data, run on the emulator), then F218 (the same form
  on Dirac-3S).
- F197: Experiment 5b, built and run.
- F236: PennyLane, Qiskit Aer and the NumPy reference, checked against
  each other on F106's circuit, then on F187's larger one.
- Tooling: F227 (proof mutations in memory, so proof runs overlap) and
  F210 (a refusal check at each task's end). Task K (i1) moved to
  F237, Sprint 37.
- F178: the learning documents' update, now a standing step (Q1).

## Decisions and open items

- **D1** (2026-11-30): the scope as written above.
- **D2** (2026-11-30): option 2; the 2026-11-16 scope is retired.
- **Q1** (open): how F178 is handled from now on.
- **i1** (2026-12-01): option b; card F237, Sprint 37. Task K is out.
- Full text: `docs/sprints/SPRINT_36_DECISIONS.md`.

## Pre-kickoff (Phase 2)

- Sprint 35 merged to `develop` (PR #145, 95b28a7) and released to
  `main` (PR #159). Issues #146-#158 are closed.
- `origin/develop`'s tree is identical to the Sprint 35 tip 783465d,
  which passed CI's full job (run 46529449835) and the pre-push gate.
- A local `pytest experiments/src -n auto` run on 2026-11-30 stopped with
  26 setup errors, all from the suite's own refusal of red proofs inside
  xdist workers ("Run proofs without -n"): the invocation was wrong, not
  the code. Phase 5 runs the suite through `scripts/select_proofs.py`.
- Dependency scan, 2026-11-30: `pip-audit` on the lock file finds no
  known vulnerability. Task I adds `pennylane`, `qiskit` and
  `qiskit-aer` (a bump with its dated lock-header line). `eqc-models`
  is 0.22.1.

## Plan-to-branch-state verification (3.2.2.1)

Checked 2026-11-30. Read-only, zero metered, not evidence.

- **F222: confirmed.** `outcome_record.py` writes `n_budget` and
  `n_flagged` per budget; no `budget_met` or precision field yet.
- **F229: confirmed, one finding, re-estimated 30 to 60.** The device
  store (`experiments/phase2/results/device_samples/`, 33 files: B4,
  B5, F142, F95, F155) keeps each response and the problem's hash, not
  its coefficients. The range needs each problem rebuilt from its
  generator and matched to the stored hash (`device_store.problem_sha256`).
  Task B times one rebuild first; a problem whose rebuild exceeds 5
  minutes is recorded as not rebuilt, with the reason.
- **F233: confirmed.** `run()`, `emulator_arm` and `instance_row` in
  `f25_emulator.py` have no direct tests.
- **F223: confirmed.** `rounding_kept` exists; the last amendment is
  P2-A12, so F223's is P2-A13.
- **F218: confirmed, one finding.** No integer-solver runner exists.
  `run_dirac3s_units.py` already has the send path F218 needs (ledger,
  lock, intent before send, `device_store.saving`, one attempt per
  unit); Task E reuses it for the integer solver
  (`experiments/src/integer_path.py`, `DEVICE_LEVEL_CEILING`).
- **F227: confirmed, one finding, re-estimated 90 to 120.** 71 test
  files hold proofs: 58 run a pytest subprocess (`run_pytest`) and 13
  reload the module in process. The in-memory mutation must cover both,
  so the hook is a module finder used in process and passed to the
  subprocess.
- **F197: confirmed.** P2-A3 (the measure) and P2-A5 (its saturation
  check) exist; `exp5_router.py` is F121's router, which 5b extends.
- **F210: confirmed.** `select_proofs.py` has no `--refusals`;
  `refusal_coverage.py` exists.
- **F236: confirmed, one correction.** No gate-based library is
  installed; F106's NumPy statevector (`f106_dequant.py`) is the
  reference. The GPU builds of PennyLane and Aer are Linux-only, so the
  card runs on the CPU (corrected on the card).
- **F178: confirmed.** `SPRINT_CHECKLIST.md` Phase 5 already has the
  update step.

### Show each rule can fire (Sprint 25 IMP-2, Sprint 28 IMP-5)

- **F222's `budget_met` (flagged at most 1.1 times the budget)**: on
  disk it fires on 47 of F25's 72 blocks (ties at the score floor) and
  on few elsewhere: 1 of 56 in `f157_qnn_ieee.json`, 3 of 280 in
  `f157_spectra_algorithms.json`. So it separates the tie case from
  ordinary results. Each term gets its own test, proven red.
- **F223's warning (correlation with the unrounded data under 0.99)**:
  fires on every row of `f25_rounding.json` (0.0 on `free`, 0.54-0.84
  on `mid`); does not fire on an unrounded problem (1.0). It warns, it
  does not refuse (D5 option 4).
- **F229's 23 dB comparison**: no range is on disk yet; Task B's first
  rebuilt problem is the first reading. It is a measurement, not a
  gate.
- **F236's fidelity check (at least 1 - 1e-10)**: a 0.01 change in one
  rotation angle moves fidelity by about 2.5e-5, far past 1e-10, so
  the check separates a wrong circuit from rounding error. The first
  run confirms it on the real circuit.
- **F227's working-tree check**: today's `injection` writes the file,
  so the check (bytes unchanged during a proof run) fails on the
  current code, as it must.
- **F210's refusal check**: Sprint 35's untested refusal (fixed in
  a9df221) is the reference it must catch; replayed on that diff.
- **Each new refusal** is in a named `require_*` or `check_*` function
  with its own test, proven red (Sprint 34 i1).

## Tasks

| Task | Card | What | Est | Runtime | Depends on |
|---|---|---|---|---|---|
| K | i1 | OUT (i1 b; F237, Sprint 37). Was: `.claude/hooks/block_recursive_grep.py`: refuses each recursive-grep form, passes each look-alike; one test per form, each proven red; the settings entry | 40 | - | - |
| A | F222 | `budget_met` and precision in every new budget entry; the guard requires both; no result rewritten | 40 | - | - |
| B | F229 | Rebuild each stored device problem, match its hash, record its dynamic range (dB) in one result with provenance; F223's candidates too | 60 | one rebuild timed first; 5-minute cap per problem | - |
| C | F233 | `run()` wiring with stubbed loaders, `emulator_arm`, `instance_row`; the decisions guard by (file, id) and bold labels | 60 | - | - |
| D | F223 | P2-A13 first; the form Dirac-3S accepts that keeps the most data; the emulator on exactly that form; `rounding_kept` and the range recorded and warned on; greedy on the same grid | 135 | about 10 minutes (Sprint 35's arm); cap 15 | A, B, C |
| E | F218 | The integer runner on `run_dirac3s_units`' send path; F104's gate; the balance re-read; **the block shown for approval**; the two probes; the first run; the result beside the emulator per instance | 150 | 2 + 6 calls, up to about 795 metered s; queue time unknown | D |
| F | F227 | The in-memory mutation for both proof forms; the working tree byte-identical during a proof run; file-writing mutations listed | 120 | - | - |
| G | F197 | Experiment 5b's router run with the P2-A3 measure; outcome blocks with `budget_met` | 75 | first segment timed; cap 30 | A |
| H | F210 | `select_proofs.py --refusals` | 60 | - | - |
| I | F236 | Part 1: the libraries added; F106's circuit in both, fidelity against the NumPy reference; times per fit. Part 2: an amendment entry, then F187's circuit (8-20 qubits) exact and with 1,024 and 8,192 shots on all three | 240 | one 20-qubit fit timed before part 2 is sized; cap 60 for part 2's runs | - |
| J | F178 | Q1 as answered: the standing step written in; the documents' next versions; the F178 card closed | 30 | - | D, E, G, I |

**Derived total: 970 minutes of work** (40 + 60 + 60 + 135 + 150
+ 120 + 75 + 60 + 240 + 30); K is out (i1 b). B and F were
re-estimated after verification (30 to 60, 90 to 120); J is 30, from
Sprint 35's measured 9 against 45. `[no-history]`: all but A (basis
F217, 45 planned, 52 measured) and J. The velocity log's last three
sprints run tooling near 1.0 of estimate and analysis near 1.9, so D,
E, G and I may run long. Phase 3, the reviews and the retrospective are
not in these figures.

**About 16.2 hours against the 1-2 hour target.** F, H and I do not
depend on the device chain and fill the wait for the block's approval.

### Task order

1. **K**: out (i1 b).
2. **A**, **B**, **C**: F223's inputs.
3. **D** (F223): P2-A13, then the emulator run.
4. **E** (F218): the runner and gate, then **stop for the block's
   approval** (Criterion H). While waiting: **F**, **H**, **G**, **I**.
5. **E**'s probes and run once approved; its result beside D's.
6. Phase 5: the suite through `select_proofs.py`, the inventory, the
   plan's criteria walked, fresh-eyes review of D's and E's results
   before their write-ups.
7. **J** (F178), in parallel with the reviews.

## Acceptance criteria

- `budget_met` and precision are in every new budget entry; a new block
  without either fails the guard, each proven red; a tied block records
  `budget_met` false.
- Every stored device problem has its dynamic range recorded, or a
  stated reason it was not rebuilt; the result has provenance.
- F233's tests: each refusal `run()` calls, in order, and the gap signs
  and the U de-duplication, each proven red; the decisions guard
  exempts (file, id) pairs.
- P2-A13 is committed before D's run. D's result gives, per instance,
  exact, greedy (on the same integer grid) and the emulator, with
  `rounding_kept`, the dynamic range and the outcome blocks.
- E: every response stored (`device_store`); the block shown and
  approved before the first call; calls and seconds within the
  approved block; the result beside D's per instance, with provenance;
  the verdict as a dated amendment entry.
- F227: the existing proofs pass unchanged; the working tree is
  byte-identical during an in-memory proof run, proven red.
- F197: one result with provenance and outcome blocks; labeled
  exploratory if P2-A3's rule is not met.
- F210: a diff with an untested refusal is refused, one with a tested
  refusal passes, each proven red.
- F236: the three simulators agree to fidelity at least 1 - 1e-10 on
  F106's circuit (a test, proven red); F106's recorded scores
  reproduced; part 2's results with provenance, labeled simulated, not
  device evidence.
- J: the learning documents at their next versions,
  `test_learning_docs.py` green; the F178 card closed as Q1 says.
- K: out (i1 b). Was: each listed form refused and each look-alike passed, each
  proven red.

## Risks

- **Device time (Criterion H).** Up to about 795 s, approved in advance
  and shown again before the first call. Paid calls are never repeated
  (`run_dirac3s_units`' one-attempt rule). The balance (8,363 s) covers
  it.
- **The best form may still lose the data.** If no form Dirac-3S
  accepts keeps the data, D records how much each keeps and E still
  runs the best of them (D5 option 4); the result says so.
- **Rebuilding device problems (B).** Some generators were slow (B4's
  pool build was minutes per cell). The 5-minute cap per problem keeps
  B bounded; skipped problems are listed.
- **Dependency bump (I).** Three new libraries on Python 3.12 and
  Windows. CPU wheels exist; if one does not install, I reports it and
  continues with the other two.
- **Exploratory results read as claims.** P2-A10's label goes wherever
  each is cited; simulated results are never called device evidence.
- **Sprint length.** About 16.8 hours, several sessions. If time runs
  short, the team lead decides what moves (Class 3).
