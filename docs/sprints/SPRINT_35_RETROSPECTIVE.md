# Sprint 35 Retrospective

**Sprint**: 35, the 5% alert budget and Experiment 3's amendment
**Date**: 2026-11-30
**Scope**: F217 (A, A2), F220 (H), F25 part 1 (B, C, C2, C3), F203 (D),
minor items (F), F178 (E), F219 (G). Issues #146-#156, all closed.
Draft PR #145.
**Effort**: `.claude/sprint_status.json` `task_actuals`, against the
plan's estimates. See category 3.
**Metered seconds**: 0.

## Scoring, both roles

The team lead scored every category **Very Good**. Claude scored six
lower. The improvements come from the lower scores, the review
findings and, as the team lead asked on 2026-11-30, two EvidenceBasedDB
sources read for experiments (i7 to i10).

| Category | Team lead | Claude |
|---|---|---|
| Effective while as efficient as reasonably possible | Very Good | **Good** |
| Testing approach | Very Good | **Good** |
| Effort accuracy | Very Good | **Good** |
| Planning quality | Very Good | **Good** |
| Model assignments | Very Good | Very Good |
| Communication | Very Good | **Good** |
| Requirements clarity | Very Good | Very Good |
| Documentation | Very Good | Very Good |
| Process issues | Very Good | **Good** |
| Risk management | Very Good | Very Good |
| Next sprint readiness | Very Good | Very Good |
| Architecture maintenance | Very Good | Very Good |
| Assigned coding agents quality | Very Good | Very Good |

Team lead: minor function updates "none"; backlog additions "none";
questions before ending the sprint "none".

## Sprint 35 Retrospective Feedback

The team lead gave combined Product Owner, Scrum Master and Lead
Developer feedback on 2026-11-30, with "Manual Validation complete",
recorded verbatim under each of the three roles.

### 1. Effective while as Efficient as Reasonably Possible
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Every task shipped with zero
  metered seconds, and F25's emulator arm answered its learning
  questions. Rework: two red CI rounds (an untested refusal, then a
  red proof whose target line Task A had moved), one red gate run, and
  two Phase 5 fixes to Task C's module (C2, C3).

### 2. Testing Approach
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. The guards found real defects
  before handover: `test_complete_checked.py` (a result marked complete
  without a check), CI's refusal coverage, and CI's full job (a proof
  target gone). But each was found one stage late. Two tests failed
  only under parallel load and passed alone; their cause is not known.
  Two proof runs overlapped and one left a mutated line in the working
  copy.

### 3. Effort Accuracy
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Plan 350 minutes, actual
  about 260 (A and A2 45/53, H 45/16, B 30/6, C, C2 and C3 110/114,
  D 45/17, F 15/30, E 45/9, G 15/15). C, the largest task, was close.
  B was mostly written during planning (the D2 and Q1 answers), so its
  estimate counted that work twice. F doubled: the inventory needed the
  Phase 5 run first. C's run took 645 s, inside its 15-minute cap.

### 4. Planning Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. The tasks were clear and
  their criteria could be checked. One miss: P2-A11 named the level
  counts but did not check that 25 learners can reach the sum target
  at 6 levels. The run found it, and it became D4. A reachability
  check at planning would have found it before the run (i6).

### 5. Model Assignments
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The fresh-eyes review of
  the F25 result made 21 observations; each went into P2-A12 or the
  write-up. Its observation 21 came from my overlapping proof runs, not
  from the code.

### 6. Communication
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. A status reply named D3 and
  D4 by one-line labels while both were open. The team lead asked how
  that fits "always re-ask the full questions/decisions/improvements".
  It does not; the rule covers every reply that names an open item
  (i5).

### 7. Requirements Clarity
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. D2's answer (run for
  learning, measure the emulator against Dirac-3S and the exact tool,
  "update all the rules") was turned into P2-A10 and the rule
  documents, and the Phase 2 note into the chosen-defaults rule.

### 8. Documentation
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. P2-A12 corrected P2-A9's
  "far below 5%" with the measured rate. Version numbers written as
  decimals in the validation file failed the figure guard once and
  were reworded.

### 9. Process Issues
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. A finished task cannot be
  reopened. This forced three new tasks and issues (A2, C2, C3) only to
  get a running timer for a commit (i1).

### 10. Risk Management
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. No locked file changed;
  no result was rewritten; the mutated working-copy line was found and
  restored before any commit carried it (i3 prevents a repeat).

### 11. Next Sprint Readiness
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. F222 and F223 are carded
  before F218, so the device block runs on a fixed formulation with
  budget reporting that can show a missed budget.

### 12. Architecture Maintenance
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The emulator's integer
  mode is a new function beside the existing solver; every refusal is a
  named function a test calls.

### 13. Minor Function Updates for the Next Sprint Plan
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [DEV] Fill the test inventory's CI
  columns from CI's `ci-full-junit` artifact -- target: Sprint 36 plan,
  est: 10m.

### 14. Function Updates for the Future Backlog
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [DEV] Items i1 to i4 and i7 to i10
  below, each with its card number in option a. F224 (the Riemannian
  QML experiment) was carded at the team lead's request on 2026-11-30.

### 15. Assigned Coding Agents Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The fresh-eyes reviewer
  worked from the code and the result, not from my reading, and its
  observations needed no rework.

### 16. Questions to be discussed before ending the sprint
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: None.

## Review findings and their classes (input to the improvements)

PR reviews of 2026-11-30: Copilot (1 comment) and pr-review-toolkit
(code, tests, silent failures, comments). Fixed in task R (#157)
unless marked.

- **The 200:1 rounding erased F25's data (silent-failure review,
  confirmed on the six instances).** The penalty's linear term sets the
  rounding step, and the data part of each coefficient spans less than
  one step, so the emulator searched an almost data-free problem.
  Recorded in `experiments/phase2/results/f25_rounding.json`; a dated
  correction under P2-A12; D5 decides what F223 and F218 do. Root
  cause: P2-A11 checked the search against enumeration on problems
  without the penalty, and nothing measured what rounding kept (i11).
- **The decisions guard**: Prevention or control and Extends added to
  the improvement fields; a Sprint 35-on decisions file with no entry
  read now fails; the exempt list's count asserted; "[sic]" on the
  quoted misspelling (Copilot). Carded, not fixed: an exempt file is
  skipped whole, improvements outside a retrospective are not read,
  and fields match as text (stated in the docstring; i12).
- **F25's module**: an emulator arm with no scored selection now makes
  the result incomplete; a next fold whose columns differ is refused;
  the summary, the tie-by-index rule and the level-fit boundary (474
  fits, 475 refused) have tests and proofs; the greedy-match test is at
  its real tolerance. Carded, not fixed: `run()` wiring, `emulator_arm`
  and `instance_row` have no direct tests (i12). Not changed:
  `LONG_RUN = False` is read by `test_long_run_resume.py`, so it is
  not unused.
- **The integer emulator**: a NaN in J is now refused as non-finite,
  not as asymmetric, with its test case.
- **Documents**: the 5% tie share corrected (about 96-99% of rows at
  the floor, two selections just above 0) in `F25_EMULATOR.md`, P2-A12's
  correction and the ML expert entry; "never a 25-learner point" marked
  inferred; the search described as one move of one level on one
  variable.
- **Fixed in Phase 5**: the complete-check (e7108e2), the untested
  refusal (a9df221), the moved proof target (d5de888), the inventory
  (98ce16b), the decimal version numbers (8fa4283).
- **Classes**: an untested refusal (recurring: Sprint 34 i1; F210 in
  Sprint 36 confirms refusals at each task's end, so no new item); a
  proof target moved by another change (single; root cause: proofs are
  run only for files a task names, and Task A changed a line another
  file's proof targets; i2); overlapping proof runs (single; root
  cause: Git Bash's `ps` does not list Windows processes, so a running
  job looked finished; i3); load-only failures (single, cause not
  known; i4); a formulation not checked reachable (single; i6).

## Improvements proposed

Format: `docs/SPRINT_RETROSPECTIVE.md` step 5. Test impacts are best
guesses unless marked measured.

### i1. A finished task can be reopened
- **What it is:** `scripts/update_sprint_status.py --reopen-task X`
  restarts a finished task's timer and adds to its actual, so a fix to
  a finished task's code is timed under that task and its issue.
- **Source:** category 9 (Claude).
- **What it prevents:** new tasks and issues opened only to get a
  timer, at the development stage.
- **Prevention or control:** prevention.
- **Extends:** `update_sprint_status.py` (`--resume-task`),
  `.githooks/commit-msg` (the timer check).
- **Long-term value:** every Phase 5 fix to a finished task's code
  needs it; the task's actual stays in one place.
- **Evidence:** three times this sprint (A2 #154, C2 #155, C3 #156).
- **Pros and cons:** pro: the record stays one task per card. Con: a
  reopened issue must be reopened on GitHub too.
- **Effort:** a: about 30 minutes, 2 files and tests; test impact
  about +1 s per suite (best guess). b: the same, now. e: 0.
  - a. Backlog F225, priority 20, Sprint 36. **(Recommendation)**
  - b. Now, before the sprint closes.
  - e. Skip, track.

### i2. Every proof's target is checked to exist, without running the proof
- **What it is:** a fast non-proof test reads each `Mutation(path, old,
  new, expect_occurrences=n)` in the proof files and checks that `old`
  occurs `n` times in `path` today. It runs in the gate and the suite.
- **Source:** category 2 (Claude); CI's full job on 8fa4283.
- **What it prevents:** a proof whose target another change moved,
  found at commit time instead of in CI's full job.
- **Prevention or control:** control at the development stage, before
  the push.
- **Extends:** `experiments/src/injection.py`, `select_proofs.py`.
- **Long-term value:** proofs run only on CI's full job and in a
  sample; a moved target otherwise waits for that run.
- **Evidence:** d5de888 (one red CI round, about 30 minutes).
- **Pros and cons:** pro: seconds instead of a CI round. Con: a
  `Mutation` built from computed strings cannot be read statically and
  is listed as skipped.
- **Effort:** a: about 60 minutes, 2 files; test impact about +3 s
  per suite and gate (best guess: a parse of the proof files). e: 0.
  - a. Backlog F226, priority 18, Sprint 36. **(Recommendation)**
  - e. Skip, track.

### i3. Proof runs cannot overlap
- **What it is:** `injection.Mutation` takes a gitignored lock file
  for the run and refuses to start while another run holds it.
- **Source:** category 2 and 10 (Claude).
- **What it prevents:** one proof run saving another's mutated file as
  the original, which leaves a mutation in the working copy.
- **Prevention or control:** prevention.
- **Extends:** `experiments/src/injection.py`.
- **Long-term value:** a mutated line that reaches a commit would
  disable the code it changed.
- **Evidence:** this sprint, `if False:` left in `f25_emulator.py`'s
  working copy; found and restored before any commit.
- **Pros and cons:** pro: the failure cannot recur. Con: a stale lock
  after a crash needs a clear message and a manual delete.
- **Effort:** a: about 40 minutes, 2 files and a test with its proof;
  test impact about 0 s. e: 0.
  - a. Backlog F227, priority 18, Sprint 36. **(Recommendation)**
  - e. Skip, track.
- **Revised 2026-11-30** at the team lead's request: "this does not seem
  like preventing the issue from happening while allowing them to run
  simultaneously. Can you determine other options." Option a stops a
  second run instead of letting it run. Options b to d let proof runs
  overlap because no run writes to the working tree; the recommendation
  moves to b. Effort and test impact: b about 2 hours, 2 files and tests,
  about +3-10 s setup per proof run (best guess: copying a few thousand
  small source files), and it allows CI's full job to run proofs in
  parallel; c about 90 minutes, about +1 s per proof run (best guess);
  d about 2 hours, about +10-30 s per proof run (best guess: a git
  checkout).
  - b. Each proof run writes its mutation into a private copy of the
    source tree, never the working tree: a temporary folder with a copy
    of the tracked source files (`experiments/`, `scripts/`,
    `.claude/hooks/`, the root `conftest.py`), the gitignored data
    folders linked, not copied; `run_pytest` runs inside that copy and
    the copy is deleted after. Backlog F227, priority 18, Sprint 36.
    Pro: runs overlap freely and the working tree is never changed. Con:
    a test that reads an absolute path outside the copy still sees the
    real file; those are found and listed. **(Recommendation, revised)**
  - c. In-memory mutation: the proof's pytest process starts with a
    small import hook that patches the target module's source as it is
    imported; no file is written. Backlog F227, priority 18, Sprint 36.
    Pro: no copy, almost no setup time. Con: it covers only Python
    modules imported by name; a proof that mutates a hook script, a
    document or its own test file still writes the file.
  - d. A git worktree per proof run, made from a temporary commit of
    the current tree (`git stash create`), with the data linked.
    Backlog F227, priority 18, Sprint 36. Pro: the exact tree,
    uncommitted changes included. Con: the slowest setup, and a
    worktree left behind after a crash.

### i4. The tests that fail only under parallel load are diagnosed
- **What it is:** reproduce the two load-only failures
  (`test_evidence_immutability.py`, a pygments regular-expression
  error; `test_closeout_plan_gate.py`, a module that would not import
  in a hook subprocess), find the cause, and fix it or mark the file
  serial.
- **Source:** category 2 (Claude).
- **What it catches:** a real defect hidden behind "passes alone".
- **Prevention or control:** control.
- **Extends:** `SERIAL_FILES` in the root `conftest.py`.
- **Long-term value:** a suite that fails at random teaches people to
  rerun instead of read.
- **Evidence:** this sprint's Phase 5 run, one case each.
- **Pros and cons:** pro: the Phase 5 run reads clean. Con: the cause
  may not reproduce on demand.
- **Effort:** a: about 45 minutes; test impact: 0 s, or a few seconds
  if a file moves to the serial run (best guess). e: 0.
  - a. Backlog F228, priority 22, Sprint 37. **(Recommendation)**
  - e. Skip, track.

### i5. Any reply that names an open item shows its full entry
- **What it is:** CLAUDE.md's re-ask rule changes from "a reply that
  asks for an answer" to "a reply that names an open Q, D or i",
  status replies included: show the full entry or do not name it.
- **Source:** the team lead, 2026-11-29 (category 6).
- **What it prevents:** an open decision reduced to a label.
- **Prevention or control:** prevention (sprint process stage).
- **Extends:** CLAUDE.md's first "Things Claude Should NOT Do" entry;
  the memory is already updated.
- **Long-term value:** the rule is read in full every session.
- **Evidence:** the status reply that named D3 and D4 as labels.
- **Pros and cons:** pro: one sentence. Con: status replies get
  longer while items are open.
- **Effort:** a: about 5 minutes, 1 file; test impact 0 s. e: 0.
  - a. Now. **(Recommendation)**
  - e. Skip, track.

### i6. A formulation's constraints are checked reachable before its run
- **What it is:** a `SPRINT_PLANNING.md` line: an amendment that names
  a formulation's levels or limits shows, for every setting it names,
  that the constraints can be met (for F25, `m U >= T`), and the module
  refuses a setting that cannot.
- **Source:** category 4 (Claude); D4.
- **What it prevents:** a run whose answer is set by an unreachable
  constraint, at the planning stage.
- **Prevention or control:** prevention.
- **Extends:** `SPRINT_PLANNING.md`; F223 adds the refusal for F25.
- **Long-term value:** every device formulation has levels and
  limits; F218 and its successors spend metered seconds on them.
- **Evidence:** P2-A12, the 6-level `mid` instances.
- **Pros and cons:** pro: a few lines. Con: a rule only; F223's
  refusal is the enforcement for this case.
- **Effort:** a: about 10 minutes, 1 file; test impact 0 s. e: 0.
  - a. Now. **(Recommendation)**
  - e. Skip, track.

### i7. The dynamic range of every Hamiltonian sent to Dirac-3 or Dirac-3S
- **What it is:** a zero-metered audit. For each problem we sent (B2,
  B4, F142) and the ones F223 will send, compute the dynamic range as
  QCi defines it (largest to smallest coefficient, in decibels) and
  compare with QCi's stated design range of under 23 dB.
  Learning question: were any of our device problems outside the range
  the device is designed for? If yes, F218 rescales or rounds first and
  the past device results carry that note; if no, range is ruled out as
  a cause.
- **Source:** EvidenceBasedDB `qci-applications-portfolio-optimization-on-dirac-3`
  (QCi, "Portfolio Optimization on Dirac-3"): `dirac3-portfolio-optimal-dynamic-range-23db`
  (low) and `dirac3-portfolio-dynamic-range-definition` (high).
- **What it catches:** a device result read without knowing whether
  the problem was inside the vendor's stated range, before F218.
- **Prevention or control:** control.
- **Extends:** `experiments/phase2/src/device_store.py` (the stored
  problems), F188's rounding.
- **Long-term value:** one number per problem, added to every later
  device result.
- **Evidence:** the 23 dB figure is a vendor statement graded low; no
  result here has recorded the range.
- **Pros and cons:** pro: cheap, before metered seconds. Con: the 23 dB
  claim is untested by anyone outside QCi.
- **Effort:** a: about 30 minutes, 2 files and a test; test impact
  about +1 s (best guess). e: 0.
  - a. Backlog F229, priority 19, Sprint 36, with F223 before F218.
    **(Recommendation)**
  - e. Skip, track.

### i8. A tuned classical continuous baseline, polish and rounding for F25
- **What it is:** three zero-metered additions to Experiment 3, from
  the Motzkin-Straus paper's method. (1) Armijo projected gradient
  descent on the sum-constrained problem with 100 Dirichlet restarts
  (the paper's setup), a third baseline beside exact and greedy.
  (2) The paper's suggested hybrid: projected gradient polish of each
  emulator sample, and later each stored Dirac-3S sample. (3) The
  paper's support extraction from continuous weights to a learner set,
  beside our current cut. Each method's sample energies are shown as a
  histogram. Learning question: is the emulator's gap to greedy local
  (polish closes it) or in the formulation, and does a tuned continuous
  optimizer beat greedy on our instances?
- **Source:** EvidenceBasedDB `dirac3s-dimacs-best-known-33-of-75`
  (low) and its paper `wang-2026-motzkin-straus-optimization-entropy-computing`:
  `wang2026-armijo-pgd-setup` (high), `wang2026-roadmap-hybrid-algorithms`
  (low), `wang2026-clique-extraction-method` (high),
  `wang2026-histogram-interpretation` (low).
- **What it catches:** a device comparison against greedy only, when
  the paper shows a restarted gradient method leads on its hardest
  instances (`wang2026-planted-clique-armijo-advantage`, low).
- **Prevention or control:** control.
- **Extends:** `experiments/phase2/src/f25_emulator.py`,
  `dirac3_emulator.py`.
- **Long-term value:** every later device comparison has a tuned
  classical continuous baseline.
- **Evidence:** P2-A12: the emulator is worse than greedy on all six
  instances, and the cause is not separated.
- **Pros and cons:** pro: separates search from formulation without a
  device call. Con: one more baseline in every report.
- **Effort:** a: about 75 minutes, 2 files and tests; test impact about
  +5 s (best guess). b: the same, before F218 in Sprint 36. e: 0.
  - a. Backlog F230, priority 21, Sprint 37, after F218 (the device
    samples are stored, so they can be polished later).
    **(Recommendation)**
  - b. Backlog F230, priority 19, Sprint 36, before F218.
  - e. Skip, track.

### i9. Learner selection built over overlapping time windows
- **What it is:** the portfolio study's guard against overfitting,
  applied to learner selection: build the selection problem's
  statistics averaged over overlapping month windows of the training
  data, instead of one window; score both selections on the next
  month. Exact, greedy and the emulator, zero metered. Learning
  question: does a window-averaged selection hold up better on the next
  month, where fraud patterns drift? If yes, the device formulation
  uses it.
- **Source:** EvidenceBasedDB `qci-applications-portfolio-optimization-on-dirac-3`:
  `dirac3-portfolio-average-over-overlapping-periods` (high),
  `dirac3-portfolio-window-parameters` (high),
  `dirac3-portfolio-model-weight-constraints` (high).
- **What it catches:** a selection fitted to one window that does not
  hold the next month.
- **Prevention or control:** control.
- **Extends:** F25's instance builder (F176) and `f25_emulator.py`.
- **Long-term value:** a selection method that is checked against
  drift.
- **Evidence:** the portfolio study's method; no result here yet.
- **Pros and cons:** pro: aims at better next-month predictions. Con:
  IEEE-CIS has few months, so only 2 or 3 windows.
- **Effort:** a: about 90 minutes, 2 files and tests; test impact about
  +3 s (best guess). e: 0.
  - a. Backlog F231, priority 26, Sprint 38. **(Recommendation)**
  - e. Skip, track.

### i10. Fraud-ring features from maximum cliques
- **What it is:** link IEEE-CIS rows that share identifiers (card
  fields, address, email domain, device) into a graph built from the
  training months only; find large cliques by the Motzkin-Straus
  program (classical projected gradient first); add clique membership
  and size as features to HGB; score on the next month. A Dirac-3S
  version follows only if the classical one helps, with its own
  Criterion H approval. Learning question: does group structure (rings
  of linked accounts) carry signal our row features miss?
- **Source:** EvidenceBasedDB `wang-2026-motzkin-straus-optimization-entropy-computing`:
  `wang2026-motzkin-straus-theorem-statement` (low),
  `dirac3s-capacity-9980-variables` (low),
  `wang2026-spurious-maximisers` (low).
- **What it catches:** a source of signal no experiment here has
  tested: links between rows.
- **Prevention or control:** control.
- **Extends:** the HGB lane's feature builder.
- **Long-term value:** the only item here that aims at better
  predictions with a problem shape Dirac-3S takes natively.
- **Evidence:** fraud rings are a known pattern; the paper solves the
  clique program on graphs up to about 4,000 vertices.
- **Pros and cons:** pro: a new kind of feature. Con: the IEEE-CIS
  identifiers are anonymized, so links may be weak; the graph must not
  use test months (leakage).
- **Effort:** a: about 150 minutes, 2 files and tests; test impact
  about +5 s (best guess). e: 0.
  - a. Backlog F232, priority 25, Sprint 38. **(Recommendation)**
  - e. Skip, track.

### i11. Every problem sent to the emulator or a device records what rounding kept
- **What it is:** `dirac3_emulator.solve_integer` and the device
  submit path record, for each problem, the data's spread in rounding
  steps and the correlation between rounded and unrounded coefficients
  (the measure `f25_emulator.rounding_kept` uses), and refuse a problem
  whose data does not survive (a floor, for example correlation 0.99,
  set in the run's amendment). The amendment rule in i6 also names this
  check.
- **Source:** the silent-failure review of PR #145; confirmed in
  `experiments/phase2/results/f25_rounding.json`.
- **What it prevents:** an emulator or device run on a problem the
  rounding has emptied of data, at the development stage (refused
  before the run) and the sprint process stage (stated in the
  amendment).
- **Prevention or control:** prevention.
- **Extends:** `dirac3_emulator.round_shared`, F188's rounding rule,
  i7's dynamic-range audit (the same family: coefficient scale against
  device resolution).
- **Long-term value:** every later formulation sent to Dirac-3 or
  Dirac-3S passes through the same rounding; F218 is the next.
- **Evidence:** F25's emulator arm: on all six instances the rounded J
  kept 1 or 2 distinct off-diagonal values; the arm's result
  (P2-A12) measured a nearly data-free problem.
- **Pros and cons:** pro: the failure becomes a refusal before any
  second is spent. Con: the floor is a judgment; too strict a floor
  refuses problems that would still teach something.
- **Effort:** a: about 45 minutes, 3 files and tests with proofs; test
  impact about +2 s per suite (best guess). b: the same in F223.
  e: 0.
  - a. Backlog F234, priority 18, Sprint 36, before F223.
    **(Recommendation)**
  - b. Folded into F223's scope (D5 option 1 covers the F25 case; this
    makes it general).
  - e. Skip, track.

### i12. The review's test-depth items for F25 and the decisions guard
- **What it is:** the PR #145 review items not fixed in task R:
  `f25_emulator.run()` wiring tested with stubbed loaders (each
  refusal it calls, in order); direct tests of `emulator_arm` and
  `instance_row` (empty samples, the gap signs, the U de-duplication);
  the decisions guard exempting (file, id) pairs instead of whole
  files, reading improvements in decisions files, and matching a field
  only as a bold label at a line start.
- **Source:** the pr-test-analyzer and silent-failure reviews of PR
  #145.
- **What it catches:** a deleted refusal call in `run()`, a reversed
  gap sign, and an entry added to an exempt file, none of which any
  test fails on today.
- **Prevention or control:** control.
- **Extends:** `test_f25_emulator.py`, `test_decisions_stored_in_full.py`.
- **Long-term value:** F223 reruns `f25_emulator`; its wiring is tested
  before the rerun.
- **Evidence:** review findings 1, 3 (tests) and 2, 3, 4 (silent
  failures), rated 6-8 of 10.
- **Pros and cons:** pro: closes the gaps the reviews rated highest.
  Con: about an hour of test code for a module that runs rarely.
- **Effort:** a: about 60 minutes, 2 files; test impact about +5 s per
  suite and about +3 minutes of proofs on CI's full job when these
  files change (best guess). e: 0.
  - a. Backlog F233, priority 19, Sprint 36, with F223.
    **(Recommendation)**
  - e. Skip, track.

### i13. Tests that stay correct under parallel load
- **What it is:** after F228 finds the two load-only causes (i4), every
  test that starts a subprocess or uses a shared cache, temporary path,
  lock or environment variable gets its own per-worker copy (a
  worker-named temporary folder and cache, the environment passed to the
  subprocess explicitly), so such files keep running in parallel
  instead of moving to the serial run. CI's full job runs those files a
  second time under `-n auto`, so a load-only failure shows on CI, not
  at Phase 5.
- **Source:** the team lead's answer to i4, 2026-11-30: "propose a
  backlog item that prevents the issue from happening while allowing
  them to run simultaneously".
- **What it prevents:** a test that passes alone and fails under
  parallel load, at the development stage (isolation by design), with
  the CI repeat as the control.
- **Prevention or control:** prevention, with a control.
- **Extends:** the root `conftest.py` (`SERIAL_FILES`), CI's full job,
  F228.
- **Long-term value:** the suite stays parallel as it grows; each file
  moved to the serial run costs its full time on every run.
- **Evidence:** two load-only failures in Sprint 35's Phase 5 run.
- **Pros and cons:** pro: parallel runs stay trustworthy and fast. Con:
  the isolation rule must be followed in every new subprocess test.
- **Effort:** a: about 90 minutes, 3 files and tests; test impact about
  +1-2 minutes on CI's full job for the repeat run, 0 s locally (best
  guess). e: 0.
  - a. Backlog F235, priority 22, Sprint 37, after F228.
    **(Recommendation)**
  - e. Skip, track.

## Improvement Decisions

Answered 2026-11-30, verbatim: "i1. b", "i2. e", "i3. this does not
seem like preventing the issue from happening while allowing them to
run simultaneously. Can you determine other options.", "i4. a and then
propose a backlog item that prevents the issue from happening while
allowing them to run simultaneously", "i5. a", "i6. a", "i7. a",
"i8. e", "i10. a", "i11. b", "i12. a". Second round, verbatim:
"i3. c i9. a i13. e". All items are answered.

| # (i1-in) | Title | Alternative taken (a-z) | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|
| i1 | A finished task can be reopened | b | 30 min | now (`--reopen-task`, task I, #158) |
| i2 | Proof targets checked without running | e | 0 | skip, tracked |
| i3 | Proof runs and the working tree | c | 90 min | backlog F227, P18, Sprint 36 (in-memory mutation) |
| i4 | Load-only failures diagnosed | a | 45 min | backlog F228, P22, Sprint 37; i13 proposed |
| i5 | Any reply naming an open item | a | 5 min | now (CLAUDE.md) |
| i6 | Constraints shown reachable | a | 10 min | now (`SPRINT_PLANNING.md`) |
| i7 | Dynamic range audit | a | 30 min | backlog F229, P19, Sprint 36, before F218 |
| i8 | Continuous baseline, polish, rounding | e | 0 | skip, tracked |
| i9 | Overlapping time windows | a | 90 min | backlog F231, P26, Sprint 38 |
| i10 | Fraud-ring clique features | a | 150 min | backlog F232, P25, Sprint 38 |
| i11 | What rounding kept, every problem | b | 45 min | folded into F223; records and warns, no refusal (D5 option 4) |
| i12 | Review test-depth items | a | 60 min | backlog F233, P19, Sprint 36, with F223 |
| i13 | Tests safe under parallel load | e | 0 | skip, tracked |
