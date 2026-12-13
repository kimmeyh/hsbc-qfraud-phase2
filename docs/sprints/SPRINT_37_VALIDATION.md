# Sprint 37 Manual Validation

**Sprint**: 37
**Branch**: `feature/20261209_Sprint_37` | **PR**: #173, draft
**Scope**: F238 (A), F205 (B), F240 (C), F239 (D), F237 (E), F242 (F),
F221 (G), F224 (H), F231 (I), F207 (J), F208 (K), F204 (L), F206 (M),
F161 (N), F143 (O), F244 (P), F245 (Q), F178 (R).
**Metered seconds so far**: 0. Every device block (B, K, L, M, N, O) has
had its dry run only; each waits on its own Criterion H decision (D9 to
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
