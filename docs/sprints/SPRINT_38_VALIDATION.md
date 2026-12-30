# Sprint 38 Manual Validation

**Sprint**: 38
**Branch**: `feature/20261226_Sprint_38` | **PR**: #194, draft
**Scope**: F255 (A), F253 (B), F246 (C), F249 (D), F250 (E), F252 (F),
F193 (G), F116 (H), F256 (I), the learning documents (J).
**Metered seconds**: 264 on Dirac-3S (F256, D4), the balance read before
and after.
**Status**: final, handed over 2026-12-30.

This file is the durable copy. The same items are listed to the screen at
handover.

## Actions for the team lead

- **A1. Judge F253's comparison with published results.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\EXTERNAL_BEST.md`,
  "Our lanes". Is "beats Han and Wu's figures" fair beside its caveat,
  that our card-history features may recognize a card across a random
  split? Is "below Uddin's best figure on IEEE-CIS" stated plainly enough?
- **A2. Judge the F256 page and its device block.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F256_QCI_NOTE.md`.
  Is it fair to QCi's note?
- **A3. Judge the F250 page.**
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F250_EXACT.md`. Is
  it fair to say the device lane on selection stays closed, and that the
  flat objective is the limit?
- **A4. Judge the other four result pages.**
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F246_TFM.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F193_POCKET_REPEAT.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F116_ENTANGLE.md`
  - `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F252_TRAINED.md`
- **A5. Judge the learning documents' newest entries**, dated
  2026-12-30, in the three files under
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\learning\`. In the
  plain-terms file the change list is near the end; in the other two it
  is at the top.
- **A6. Paste the F193 text into an EvidenceBasedDB session**, if you
  want it recorded there. It is in
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\phase2\F193_POCKET_REPEAT.md`,
  "For EvidenceBasedDB".
- **A7. Answer the open decisions** in
  `D:\Data\Harold\github\hsbc-qfraud-phase2\docs\sprints\SPRINT_38_DECISIONS.md`:
  D5, D6 and D7.

## For information: the plan's acceptance criteria, walked 2026-12-30

Read from the recorded files, not from memory. Nothing here needs an
action.

- **Every experiment: met.** Each entry (P2-A33 to P2-A39) was committed
  before its first result file. Every new result file carries provenance
  with a clean tree. The scored ones carry outcome blocks at the three
  alert budgets.
- **A (F255): met.** `injection.py` refuses to write in a tree with no
  `.proof_copy` marker, proven red. Three setups of the copy took about 3,
  8 and 20 seconds; the second and third also removed the earlier copy.
- **B (F253): met.** Three published protocols, each with source and gaps
  named, in `docs/phase2/EXTERNAL_BEST.md`.
- **C (F246): met.** The weights and their license are in P2-A35; the
  optional packages are in `experiments/requirements-tfm.txt`.
- **D (F249): met.** One test per missing field and per import form.
- **E (F250): met.** Certified gap per problem; the lane stays closed.
- **F (F252): met.** Theorem 7's bound dropped three of the four grid
  steps, recorded in the result. How to read the outcome is D7.
- **G (F193): met.** No device step was proposed.
- **H (F116): met, with one lane not run.** Exact fidelity clears the
  limit on both simulators. No qBraid job was sent, so no credits were
  spent and there is no before-and-after balance to show. This is D5.
- **I (F256): met.** The device block ran under D4 and stopped at its
  cap. The four unsent seeds are D6.
- **J: met.** The three documents are at their next versions.

## For information: reviews of PR #194

- Two independent reviews (silent failures; test quality) found nothing
  critical and no error in a recorded result. Their findings are fixed
  in Task K (#205), except minor ones with no effect on recorded data.
- The device block now shows, for approval, the cap its spending check
  enforces. Before, F256's dry run named a cap that the check would have
  refused to finish within.
- **Copilot's review did not attach.** Both request routes were accepted
  and neither appears on the pull request. The cause is not known.
