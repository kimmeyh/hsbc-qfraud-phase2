# Sprint 37 Manual Validation

**Sprint**: 37
**Branch**: `feature/20261209_Sprint_37` | **PR**: #173, draft
**Scope**: F238 (A), F205 (B), F240 (C), F239 (D), F237 (E), F242 (F),
F221 (G), F224 (H), F231 (I), F207 (J), F208 (K), F204 (L), F206 (M),
F161 (N), F143 (O), F244 (P), F245 (Q), F178 (R).
**Metered seconds**: 1,958 (2026-12-12 to 14; see "Actions added"). Before the answers, every device block (B, K, L, M, N, O) had
its dry run only, each waiting on its own Criterion H decision (D9 to
D14).

This file is the durable copy. The same items are listed to the screen at
handover: a pointer to a file is not a handover.

## Actions for the team lead

- **A1. Review F238's result and its reading.** Read P2-A18 in
  `D:\Data\Harold\github\hsbc-qfraud-phase2\experiments\phase2\PREREGISTRATION_AMENDMENTS.md`
  and
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F238_S_HELDOUT.md`.
  Is the reading fair: segment S's month-4 lead is not shown to hold on
  months 5 and 6, and routing S to the proxy is closed?
- **A2. Review F240's result.** Read P2-A19 (same amendments file) and
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F240_NONCONVEX.md`.
  Is it fair to say the rule is met on 3 of 6, but the gap is tiny and
  classical search closes it?
- **A3. Review the simulator and package pages.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F244_SUITE.md`,
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F245_OPTIMIZER.md`
  and
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F245_QML_PACKAGES.md`.
  Are the readings fair, including the IonQ point marked as our
  inference?
- **A4. Review the four smaller experiment pages.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F221_EMULATOR_FIT.md`,
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F224_RIEMANNIAN.md`,
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F231_WINDOWS.md`
  and
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\algorithms\ULB_QSVM_EMULATED.md`
  (F207). Is each reading fair?
- **A5. Review F239's intake.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F239_TFM_INTAKE.md`.
  Is the article represented fairly, and its limits stated?
- **A6. Judge the learning-document entries.** The newest change-list
  entries in the three files under
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\learning\` (each at its newest
  version, dated 2026-12-11). Is each one detailed enough for
  its reader?
- **A7. Answer D7 and D8** (the follow-up cards for F239 and F240).
- **A8. Answer the six device blocks, D9 to D14.** Each one is approved
  or declined separately. The approved blocks run after this
  validation, smallest first, with the balance read before each one.

## Answers (team lead, 2026-12-12)

- **A7, A8**: D7 option 1, D8 option 3, D9 option 2 (F205 not run), D10
  to D14 option 1. Recorded under each entry in
  `docs/sprints/SPRINT_37_DECISIONS.md`.

## Actions added 2026-12-13, after the device blocks

- **A9. Review the four device pages.** Is each reading fair?
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F208_QSVM_DEVICE.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F204_DEVICE.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F206_DEVICE.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F161_B4_DEVICE.md`
    (F161 and F143)
- **A10. Answer D15** (F204's tenth seed).

Device blocks run (Dirac-3S, 1,926 metered seconds in all; balance
8,320 s before, 6,394 s after, the difference equal to the recorded
total):
- F208: 10 calls, 12 s. The device equals the exact solve on 10 of 10
  seeds.
- F143: 5 calls, 210 s. Restoring `age` leaves the telecom edges
  negative.
- F161: 10 calls, 296 s. The in-segment edge is negative on all 8
  scoreable units.
- F204: 9 of 10 calls, 296 s. Every unit failed the screen, and the
  device still matched the exact optimum. The cap stopped seed 51
  (D15).
- F206: 40 calls, 1,112 s. The device reproduces the exact solve on
  all four datasets.

## Answers (team lead, 2026-12-14)

- **A10**: D15 option 1. Amendment P2-A30 raised F204's cap to 390 s
  before the call. Seed 51 cost 32 metered seconds (balance 6,394 s
  before, 6,362 s after, the difference equal to the recorded figure).
  F204 is complete at 10 of 10 seeds, 328 s in all, and its reading is
  unchanged (`docs/phase2/F204_DEVICE.md`).
- **A6, the learning documents.** The team lead reported seeing no
  Sprint 37 changes. Verified: each document did hold a Sprint 37
  change-list entry dated 2026-12-11 (commit 4efe94f), but none of the
  device results, which came after it. Not known: why those entries
  were not seen. In the plain-terms document the change list is near
  the end of the file; in the other two it is at the top. Each
  document now has a new version dated 2026-12-14, with the device
  results added.

## Actions added 2026-12-14

- **A6 (again). Judge the learning-document entries** on the branch
  `feature/20261209_Sprint_37`, in the three files under
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\learning\`: the newest
  two change-list entries in each (dated 2026-12-14 and 2026-12-11),
  and the new [HW] bullets. Is each one
  detailed enough for its reader?
- **A11. Answer D16** (an exact solve of F240's selection form, with a
  larger arm that tests whether a device could have room to win).
- **A12. Answer D17** (a longer run of F224's shape-free model).
- **A13. Note retrospective item i1** (the cap rule for zero-metered
  runs). It is answered at the retrospective, with the others.

## Answers (team lead, 2026-12-15)

- **A11**: D16 option 1, with a note that a better prediction by any
  method counts, not only by a device. F250 carded at priority 27,
  Sprint 38, with every solver's selection scored on held-out rows. The
  note's question is D18.
- **A12**: D17 option 1. F252 carded at priority 36, Sprint 38.
- **A13**: i1 option a. Done at Phase 6.

## Actions added 2026-12-15

- **A14. Answer D18** (a comparison against the best published results,
  under their own protocols).

## Information (no action)

- **Suites, 2026-12-11.** The full parallel run found 2 failures
  (`test_outcome_record_required`, `test_long_run_resume`), and the
  serial run passed. Both failures were fixed in 07b933b. After the
  fix, the pre-push gate and the guards it does not select were run,
  and both passed. CI runs on the pushed head.
- **Fresh-eyes review (A and C).** It found three things:
  - a code defect: F238's completeness check would have refused every
    rerun (it is fixed and now has a red proof);
  - two wrong figures in F240's page (the gap range, and which method
    reaches the best);
  - four overclaims in F238's and F240's pages.
  All are corrected and dated in the pages. D8 has a dated "Changed
  since asked" note.
- **Dry runs (zero metered).**
  - F205: seeds 42 and 43 reproduce F174 exactly and pass the screen.
  - F204: seeds 42 and 43 reproduce exactly, but they FAIL the screen.
    This is why D11 has its own option.
  - F206: 8 of 8 reproduce and pass.
  - F208: 10 problems at 27 variables.
  - F161: 10 units pass.
  - F143: 5 units pass, at 969 variables, not 987.
- **Balance** 8,320 s (read 2026-12-11). The six blocks together cap at
  3,040 s.
- **Retrospective notes.**
  - The gate selector misses `test_complete_checked`,
    `test_phase2_scripts_tested`, `test_qci_env_single_loader`,
    `test_outcome_record_required` and `test_long_run_resume`.
  - A swap-and-restore can leave stale bytecode.
  - Commit 3398c3b went in while a guard was red.
  - Each IEEE-CIS pool takes about 8 to 14 minutes to rebuild.
  - Proof tests error at setup under xdist; run them serially.
