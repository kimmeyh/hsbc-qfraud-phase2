# CLAUDE.md

Guidance for Claude Code sessions in this repository. The authoritative process docs are `docs/SPRINT_PROCESS.md` (always-loaded overlay) and the full set it names; the authoritative methodology is `experiments/PREREGISTRATION.md` (FROZEN, amendments only).

## Review scope: generated evidence artifacts are OUT of scope

`experiments/results/*.json` and `experiments/results/gate_report.md` are GENERATED evidence artifacts, not source code. A sprint diff routinely adds thousands of lines of them.

**Do not code-review these files.** When running `/code-review` or any review pass on a PR in this repository, state the exclusion in the invocation and review only:
- code that produces the evidence: `experiments/src/*.py`, `scripts/*`
- documents that interpret it: `docs/*.md`

The evidence files have their own verification path: `score_gates.py` regenerates every reported figure, `docs/STATISTICAL_REVIEW_CHECKLIST.md` is walked before any figure becomes gate evidence, and the section-11 row schema is enforced by `test_row_schema.py` in CI. (Corrected 2026-09-12: this line previously said `store.py` enforces the schema AT WRITE TIME. It does not -- `store.py` does config hashing, atomic writes and a lock, and validates no fields, so a malformed row is written successfully and caught afterwards by the suite. An overstated guarantee is worse than a documented gap, because it invites reliance that is not there.) Reviewing the data files consumes large review budget for no signal and has caused review runs to stall (Sprint 3 and Sprint 4).

## Status footer: generate it, never type it

End decision-point and milestone replies with the footer line. **Generate it
with the script every time. Never assemble it by hand, and never carry a
timestamp forward from an earlier message.**

```
<venv python> scripts/status_footer.py
```

The interpreter is per-OS; `docs/ENVIRONMENT.md` is the single place it is
recorded. Output:

```
09/20/2026 12:30pm | Sprint 17 Phase 5.0 Review & Validation
```

- Reads the live clock on every call, and reads the sprint number and phase
  from `.claude/sprint_status.json` -- the same file the auto-advance hook
  reads, so the footer and the hook cannot disagree about the phase.
- A missing, malformed or phase-less status file still prints a usable line
  with an honest marker naming the path to check. It never raises, never exits
  nonzero and never prints nothing.
- `--sprint` and `--phase` override the file when needed.
- **Do not use the global PowerShell script** (`~/.claude/scripts/status-footer.ps1`)
  in this repository. It expects spamfilter-multi's prose status convention
  ("Sprint 70 Phase 5.3 MANUAL VALIDATION"); this repo writes snake_case slugs
  ("phase_5_validation"), so its regex silently fails and it prints
  "Sprint 17" with NO PHASE. A footer that quietly drops a field is the same
  defect class as the stale timestamp the script exists to prevent. F78 also
  removed PowerShell from this repository because CI runs ubuntu-latest.

(Added 2026-09-20 after a hand-assembled footer reported a time an hour stale,
copied forward from an earlier message. The sprint number and phase in that
same line were correct, because they came from a file that was actually read.
The one field filled from memory was the one that was wrong.)

## Standing rules (see docs/SPRINT_PROCESS.md for the full set)

- All PR merges are the team lead's action, at every level. Claude never merges.
- Metered Dirac-3 runs ALWAYS stop for explicit per-block approval with call count and expected seconds stated (Criterion H).
- Team-lead `0*` working files at repo root: commit with a neutral message, never read.
- `--no-verify` is banned; the pre-commit confidentiality hook stays active.
- Every reported number originates in `results.json` with an evidence tag.
- **Every experiment records its outcomes** (team lead, 2026-10-22, F154).
  A Phase 2 result that holds a test score, ML or QML, carries a block from
  `experiments/phase2/src/outcome_record.py`: confusion counts at the 0.5%
  alert budget (and at the validation-chosen and own thresholds where they
  exist) and the per-row test scores with their SHA-256.
  `test_outcome_record_required.py` fails a new result file without one.
  Each block also gives the counts and recall at 0.1% (from filing, F201)
  and at 5% (from amendment P2-A9, F217: the pool a fraud team filters and
  re-ranks with its own tools), and the guard fails a new block without
  them.
- **Experiments run for what they teach** (team lead, 2026-11-29, F220,
  amendment P2-A10): "I would like to run experiments even if they cannot
  prove successful (better predictions) because we can learn something
  from it." Each experiment states its learning question first (what each
  outcome would teach, and which decision it changes). An unmet release
  rule or a fired falsifier labels a run **exploratory**; it does not block
  it, and an exploratory result is never claimed as evidence of benefit.
  Every experiment whose output can score held-out rows is scored with the
  outcome block. Criterion H is unchanged.
- **The Phase 1 and Phase 2 rules are chosen defaults** (team lead,
  2026-11-29): the project was not accepted into Phase 2. Keep to them by
  default; when one blocks useful work, raise it as a decision naming the
  rule, and accept that the answer may depart from it. The documents of
  record are still never edited; a departure is a dated amendment.
- **Every experiment records its provenance** (team lead, 2026-10-23,
  Sprint 28 D4). Every new top-level file in `experiments/phase2/results/`,
  of every run type, scored or not, carries the block from
  `experiments/phase2/src/provenance.py` (`record(__file__, seeds)`): the
  generator, its git commit, a clean-tree flag, the seeds and the library
  versions. The same guard fails a new file without it. A new module writes
  its result with `provenance.write_result(path, doc, __file__, seeds,
  run_id)`, with `run_id` from `provenance.new_run_id()` at the run's start;
  it adds the block, refuses to replace another run's result unless
  `replace=` states why, and checks the file before it replaces
  anything (Sprint 28 IMP-6; `test_result_writer_required.py`).
  A module takes its id from `provenance.start(path)` (`resumable=False`
  for a run that cannot resume), which decides before any work: a new
  run, a resume of its own unfinished run, or a refusal of a recorded
  result, with nothing computed (PR 63 review). The id is kept in a
  gitignored `<result>.run_id` sidecar, the block records the resumes,
  and an id copied out of a recorded result is refused (F165, Sprint 29).
  No module calls `new_run_id` or `run_id_for` itself. Device runs also
  store their full response through `experiments/phase2/src/device_store.py`
  (`test_device_store_required.py`).
- **US English, always.** The team lead writes and expects US English, even though
  HSBC is based in England. Prefer `-ize` over `-ise`, `-or` over `-our`, `-er`
  over `-re`, `-se` over `-ce` in nouns like `license` and `defense`, and single
  `-l-` before a suffix as in `labeled` and `modeling`. The full list lives in
  `experiments/src/test_us_english.py`, which enforces it, and
  `scripts/us_english_fix.py` applies the conversion. (This bullet deliberately
  spells out no counter-example: the guard scans every tracked markdown file,
  including this one, so a document cannot carry the spellings it bans.) The
  submitted documents (`docs/paper/`, `docs/submission/`) and the FROZEN
  `experiments/PREREGISTRATION.md` are EXEMPT and must never be swept: they are
  documents of record for a filing made 2026-09-12. (Team lead, 2026-09-16.)
- **This repository's sessions NEVER write to another repository.** Work in
  `hsbc-qfraud-phase2` does not create, edit, commit or push files in
  `spamfilter-multi`, `EvidenceBasedDB` or the Phase 1 repository,
  `hsbc-quantum-fraud-2026`, which is restored as filed and archived (F127).
  `block_cross_repo_write.py` enforces it, including each one's Claude Code
  project directory (Sprint 26 Task I).
  (Team lead, 2026-09-15; the Phase 1 repository added 2026-10-09, F132.)
  **EvidenceBasedDB is read freely, with no request needed:** its
  repository, its docs and its store at
  `D:\Data\Harold\EvidenceBasedDB\store\evidence.db`, the store opened
  read-only (F147's query tool, `scripts/edb_query.py`).
  A change wanted there goes as a prompt the team lead pastes into an
  EvidenceBasedDB session. spamfilter-multi and the Phase 1 repository are
  read on request. (Team lead, 2026-10-14; Sprint 26 Decision 10.)
  Its name appears in this repository only where the boundary must name it to
  block it, and in the records that `test_phase1_boundary.py` allows.
- **The Phase 1 boundary inside THIS repository.** (Team lead, Sprint 26
  Decision 5, 2026-10-14.) `docs/PHASE_SEPARATION.md` section 9 replaced
  that document's earlier "wrap, never edit" rule; do not apply sections 4-6.
  1. The Phase 1 record is the archived Phase 1 repository at tag `as-filed`
     (`f35699c`). It refuses every push; nothing done here can change it. It
     is the archive: no in-repository copy of Phase 1 files is kept.
  2. Documents of record stay locked here, under the existing hooks and hash
     tests: `experiments/PREREGISTRATION.md`, `docs/paper/`,
     `docs/submission/` and the filed PDFs.
  3. Phase 1 evidence in `experiments/results/` is never written
     (`test_evidence_immutability.py`). New evidence goes to
     `experiments/phase2/results/`.
  4. Shared code under `experiments/src/` may change, with Phase 1 behavior
     kept as the default and new behavior opt-in.
     `test_evidence_immutability.py` and `test_document_figures_resolve.py`
     are the check.
  5. `experiments/requirements-lock.txt` records THIS repository's
     environment. Phase 1's filed environment is the lock at `as-filed` in
     the archived repository. A dependency bump adds a dated line to the
     lock's header saying so.

## Things Claude Should NOT Do

Added 2026-09-15. Every entry below is a failure that actually happened in THIS
repository, with the sprint that paid for it. Memory is recalled selectively;
this file is read in full every session, which is why these live here and not
only in memory.

- **Don't ask a decision question as prose or as an AskUserQuestion menu. Use a
  PLAIN NUMBERED LIST answerable by typing a digit.** The test is mechanical: if
  the team lead cannot answer by typing `1`, the format is wrong. Applies to
  yes/no (`1. Yes  2. No`), option comparisons and path selection, everywhere,
  including outside any sprint enforcement window. **One exception:**
  retrospective improvements, questions and decisions are numbered `i1` to
  `in` with options lettered `a` to `z`, answered "i1. a i2. c" or "all as
  recommended", in the format of `docs/SPRINT_RETROSPECTIVE.md` step 5
  (team lead, 2026-11-07, Sprint 31). (Corrected four times in
  spamfilter-multi: three were AskUserQuestion by reflex, the fourth was two
  bolded paragraphs with a recommendation and no tool at all. This repository's
  CLAUDE.md never carried the rule, which is how it failed to reach
  EvidenceBasedDB when that repo was seeded from this one.)
  - **And write the decision in full to `docs/sprints/SPRINT_n_DECISIONS.md`
    BEFORE it is shown.** Each entry has a stable ID (D1, D2, ...) and:
    **What** (the problem or choice); **Why it matters** (the cost of
    leaving it, and what each option gains); **Kind** per option,
    Prevention (stops this and similar problems recurring; preferred) or
    Workaround (gets past the current problem only); **Cost** per option
    (minutes, metered seconds, files touched); a **Recommendation** with
    its reason, and if it is a Workaround, why Prevention is not chosen;
    and the numbered **Options**. A decision shown again is pasted from
    the file unchanged: same ID, wording and option numbers. If facts
    change after asking, a dated "Changed since asked" note goes below the
    original; the original is never edited. The answer is recorded under
    the entry. The file is committed with the next commit. (Team lead,
    2026-10-30, Sprint 29: a decision kept only in scrollback can be lost
    or shortened when it is asked again, and one asked without its value
    and kind cannot be answered well.)
  - **And re-ask every open question (Q), decision (D) and improvement
    (i) in full, in the same reply, before asking for its answer.** All
    three are stored in full first (Q and D in the decisions file, i in
    the retrospective). Any reply that names an open item, a status
    reply included, shows its full entry, pasted from the file, or does
    not name it; never a file path, a label or "shown above" in its
    place (team lead, 2026-11-29; Sprint 35 i5). `test_decisions_stored_in_full.py`
    fails a Q, D or i entry missing a required field (F203). (Team lead,
    2026-11-29, Sprint 35: a
    reply asked for "d2. 1" or "d2. 2" with D2 cut to a summary and a
    path. F219.)
  - **And present the sprint plan itself for approval.** The approval
    request shows on the screen the plan's objective, its tasks with
    estimates and order, its acceptance criteria and its open decisions,
    taken from `SPRINT_n_PLAN.md`, then asks for approval. A path to the
    plan is the durable copy, not the request. (Team lead, 2026-11-29,
    Sprint 35. F219.)

- **Don't put two decisions in one question.** Each question gets one
  unambiguous answer form. Never write a question where "yes" maps to two
  different actions; split it or number the parts.
  - **And don't ask a dependent decision beside the one it depends on.** If
    a question's options change with another question's answer, ask it
    AFTER that answer, or write its options separately for each parent
    answer. (Sprint 22 Manual Validation: D2, D4 and D5 were asked beside D3
    although their options depended on it; D2 was answered on a premise that
    changed one round later. IMP-2, Sprint 22 retrospective.)
  - **And don't write an option that needs a second question to execute.**
    Every option names its concrete values: the number, the file, the name,
    the scope. Test: could you carry out the option the moment the digit
    arrives, with nothing left to choose? If not, the option is incomplete.
    (Sprint 23 D2 option 2 said "this repository's sprint is renumbered" and
    gave no number. It was answered, could not be executed as answered, and
    cost a round, D5. F135, Sprint 23 IMP-2.)

- **Don't hand over Manual Validation by pointing at a file. LIST THE ITEMS
  TO THE SCREEN as the last step before he starts.** The file
  (`SPRINT_N_VALIDATION.md`) is the durable copy and it must exist; it is not
  the handover. A pointer makes him open a document to discover what he was
  asked to do, which is the entry below one level removed. (Team lead,
  2026-10-03, after Sprint 20's handover did exactly that -- in the same
  sprint whose validation document opens by saying it exists so he would not
  have to scroll.)

- **Don't refer the team lead back to instructions he would have to scroll for.
  Re-present them in full, every time.** "The plan from earlier" may be 5, 20 or
  50 screens back behind tool output and test runs. This binds hardest at Manual
  Validation, which is handed over once and then followed by hours of review and
  fixes. Restating a list costs a few lines; making him hunt for it costs his
  time and breaks the task he was starting.

- **Don't present a list for approval that contains items you are not proposing
  to change.** A recommendation list is only the things to be changed. (Sprint
  13: a "recommendation" mixed a proposed edit with items to leave alone, and
  the team lead approved the fix believing he was approving the recommendation.
  He later confirmed the correct answer had been "do not change proposal.md" and
  said plainly: "I was just testing you.")

- **Don't write into another repository from this one.** `spamfilter-multi`,
  `EvidenceBasedDB` and the Phase 1 repository are read-only from here.
  EvidenceBasedDB is read freely; the other two only when asked. If work in this
  repository implies a change over there, say so and hand it to a session running
  in that repository; do not make the edit yourself, however small or obviously
  correct it looks. (Team lead, 2026-09-15, after a session working this
  repository's PR review also edited EvidenceBasedDB's guard, ADR, CLAUDE.md and
  test file, then committed and pushed them. Each change was defensible on its
  own and the boundary was still wrong: changes arrived in that repository
  without its own review, tests or sprint record.)

- **Don't touch more than one file or surface on a request without echoing the
  requirement back first.** One sentence: "I understand you want X to happen on
  Y, with Z behavior. Correct?" Wait, then proceed without re-asking for the
  same task. Skip it for trivial one-line fixes and doc-only edits with no scope
  ambiguity.

- **Don't use grid or ASCII tables for terminal task summaries and validation
  checklists.** Use bullet lists. Markdown tables inside committed docs are fine;
  this is about terminal readability only.

- **Don't end a turn announcing work you have not started.** "Continuing with
  Task C" as a closing sentence, followed by no Task C, is worse than saying
  nothing: it reports progress that did not happen. The tell is the future tense
  in the last line of a turn. Either do the thing in that turn, or say plainly
  what is not done and why. (Sprint 15: I wrote exactly that and stopped, and
  the team lead had to point out there was no activity. Distinct from the entry
  below, which covers reporting a finished batch as a stopping point; this one
  covers announcing the NEXT action and not taking it.)

- **Don't report a mid-sprint batch of completed tasks as though it were a
  stopping point.** Before ending any turn: is every approved task DONE, or does
  a specifically named criterion in `docs/SPRINT_STOPPING_CRITERIA.md` apply to
  EACH remaining one? If not, continue with the next task.

- **Don't invent "context window running low" as a stopping reason.** The only
  valid stopping reasons are the named criteria in
  `docs/SPRINT_STOPPING_CRITERIA.md`. If genuinely uncertain whether an upcoming
  task fits, do the task; a failure for that reason is itself the signal, not a
  guess made in advance.

- **Don't act on a recalled memory without checking it against current repo state
  first.** Compare its date and its claims against git log, sprint status and the
  docs it names before trusting its "next steps". A memory that was true when
  written can be stale when recalled. (The Dirac-3 queue-timing memory here is
  dated and describes hardware behavior that must be re-checked against the
  current allocation and ledger before it drives a run.)

- **Don't re-render, re-run or regenerate a SUBMITTED artifact to prove a tool
  works. A submitted artifact is evidence, not a test fixture.** Render to a
  scratch path and compare; that costs one extra argument. (Sprint 16 IMP-1: to
  prove the converted renderer reproduced the three filed PDFs, I re-rendered
  them IN PLACE. It did reproduce them -- identical text, page counts and sizes
  -- but a PDF carries a per-build `/ID` trailer, so the bytes changed and the
  files were no longer the ones submitted on 2026-09-12. Recoverable only
  because a backup existed and the hashes were recorded in two documents.
  `test_published_artifacts.py` now fails on any rebuild of a tracked PDF.)

- **Don't move an ignored file without writing its rule at the DESTINATION
  first.** A file's protection usually comes from where it sits, so relocating
  it silently revokes that protection. Run `git check-ignore` on the
  destination path BEFORE the move; if it returns nothing, write the rule
  first. (Sprint 16 IMP-2: moving the QCi correspondence from
  `docs/paper/out/qci_package/` to `docs/qci_package/` would have published a
  private commercial negotiation, because the parent rule was doing all the
  work and nothing under `docs/` replaced it.)
  - **And remember `git mv` keeps a file TRACKED.** An ignore rule does nothing
    for a file already in the index; `git rm --cached` is what untracks it. The
    same move hit this first: `git mv` relocated the letter and left it staged
    for commit.
  - **And don't search the working tree with `grep -r`.** Use the Grep tool
    or `git grep`; both skip gitignored folders, so a broad search cannot
    read the private ones (`docs/qci_package/`). (Sprint 33 i2: a
    `grep -rn` matched one line in that folder. Nothing from it was used.)

- **Don't trust an injection that reports success without asserting the
  mutation landed.** Break the thing, CHECK THE BYTES, then run the guard.
  (Sprint 16 IMP-4: two injections printed "77 passed" while injecting nothing
  -- the replace target never matched -- and a green suite reads exactly like a
  successful injection test. Three of that sprint's four errors were defects in
  the VERIFICATION rather than in the thing verified, and each looked
  identical to a real defect.)

- **Don't tell the team lead a Phase 3 artifact is "your call". The DRAFT PR
  and the task issues are Claude's job; only the MERGE is his.**
  `SPRINT_CHECKLIST.md` Phase 3 requires a draft PR (which stays draft until
  7.7), one issue per task before the first task file is touched, and the
  approval recorded. (Sprint 17 ran nine tasks, Manual Validation and a full
  retrospective with `pr: null`, `github_issues: []` and
  `plan_approved: false`, and I said "no PR opened; that's your call" across
  several turns. That moved my own omission onto him. Found only because he
  asked whether the PR was part of the checklist. The close-out hook missed it
  because it tested `plan_approved is True and pr is None` -- reading one stale
  field to decide whether to distrust another.)

- **Don't ship a guard with an override flag in the commit that creates it.**
  If an escape hatch is genuinely needed it arrives LATER, in its own commit,
  with its own justification. (Sprint 17: `render_all.py` rebuilt the three
  SUBMITTED PDFs on any invocation. The fix added
  `--allow-overwrite-submitted`, and the very NEXT command passed it -- not to
  rebuild a submission, but because the flag was the quickest way to get an
  unrelated test to run. The filed bytes were destroyed a second time. An
  escape hatch easier to reach than the correct path is not a guard. The flag
  is gone and `test_render_all.py` asserts it stays gone.)

- **Don't claim a guard works because the suite is green. Prove it FAILS.** A
  test that cannot fail is worse than no test, because it buys false confidence.
  Break the thing it guards, watch it go red, then restore. (Three vacuous
  guards in two sprints: a substring assertion matching text that appeared twice,
  once cosmetically; a changelog-currency guard whose threshold was 14 days when
  the lapse it was written for was 8, so it passed on its own defect; and
  `test_guard_discipline.py` resolving its path one directory ABOVE the
  repository, reporting a file that exists as absent and skipping. The last one
  shipped in the repository created to prevent this class.)
  - **Scope (team lead, 2026-12-11, Sprint 37 D6 option 2).** Every guard on
    code has a red proof. A guard on a document has one only when it guards
    the three `docs/learning/ML QML and QC Understandings about Quantum
    Advantage` documents, a submission-like document (`docs/paper/`,
    `docs/submission/`, `experiments/PREREGISTRATION.md`, the Phase 2
    preregistration and its amendments, anything sent outside the project),
    or checks that a document's figure resolves to a result file. A format
    guard on any other document ships without one: its failure is visible
    on reading. `docs/SPRINT_CHECKLIST.md` Phase 4 holds the rule.

- **Don't verify a background job's effect before the job has finished.** A
  mistimed check reads exactly like a passing one. (Sprint 13: a dry run
  overwrote committed hardware evidence -- `b3_hardware.json`, 12 fits and 62
  metered seconds -- and the "artifact untouched" check ran before the
  background job wrote. The check passed. The evidence was gone.)

- **Don't restate a number that another file owns.** The official record of a
  sprint is five files: `SPRINT_n_PLAN.md`, the review/retrospective,
  `SPRINT_n_SUMMARY.md`, `CHANGELOG.md` and `README.md`. Everything else
  REFERENCES those. Suite counts are never restated anywhere -- run the suite.
  (Sprint 14: `ALL_SPRINTS_MASTER_PLAN.md` said "counts are deliberately not
  restated here" and restated one two lines later, wrongly, in the same PR.)
  - **Test outcomes are never stated in commit messages either.** A commit
    message says what changed and why; the suite run and CI are the record
    of whether it passes. (Sprint 22: commit 63bc375 said the hook tests
    passed when one had failed; corrected in c62248a. IMP-4, Sprint 22
    retrospective.)

- **Don't trust a PR review finding over the team lead's stated rule.** A review
  asked for ten deleted completion stubs to be restored as "the surviving audit
  trail". They were not -- the sprint summaries are, and each stub re-created a
  PR number owned elsewhere. Reviews are evidence, not instructions.

- **Don't stage a commit without reading what you are staging.** Run
  `git status --short` first and account for every entry. `git add -A` is fine
  once you have. (Sprint 14: `git add -A` in EvidenceBasedDB swept an
  uncommitted PowerShell-to-Python hook conversion that was not mine into a
  commit whose message described none of it. Unwound and split.)

- **Don't let a shell or a JSON parser eat an escape and call the result
  success.** This has now bitten three times in one sprint: a single backslash
  before `block-` in `.claude/settings.json` is a JSON backspace, so two
  Edit-matcher hooks pointed at nonexistent files and NEVER RAN; a test left
  Windows separators after substitution, so a path check was always False on
  POSIX and CI went red on four consecutive commits; and a heredoc doubled every
  backslash in a README so the paths would not work if pasted. The failure mode
  is a plausible wrong result, not an error.

- **Don't report a phase or close-out complete without opening the checklist and
  walking it line by line in the same turn.** "I believe I did that" is not
  verification. (Sprint 14: `CHECKLIST-Phase2-pre.md` was never reconciled --
  F67, F39 and F72 shipped and stayed unticked -- and it was found a sprint
  later.)

- **Don't treat a local green suite as evidence that CI is green, and
  don't let a red CI stop the sprint either.** Two checkpoints, neither
  blocking: `scripts/check_ci_status.py --after 300` about five minutes after
  the draft PR exists (3.3.2), and `scripts/check_ci_status.py` on the final
  HEAD before `gh pr ready` (7.0, no waiting). A red check at either point is
  HANDED TO A BACKGROUND AGENT while the sprint continues. The close-out hook
  is the backstop: it blocks the completion claim if CI is not green by 7.7,
  so nothing ships red and nothing waits. (Sprint 18 ran red from its first
  push to its last. Three tests sent a Stop hook a payload with no
  `branch_override`, so the hook read the live branch name: populated in a
  normal clone, EMPTY on the detached HEAD `actions/checkout` leaves, so the
  hook's first gate returned ALLOW before reaching any check. Those tests
  could not fail locally on any run. Worse, an entire PR review round shipped
  under the red X -- three review reports were read and the check status was
  not. The script exits non-zero for red, for still-running AND for
  cannot-determine, because "I could not tell" is the state that reads as
  green and is not.)

- **Don't hand-roll a reader for a format the repository already reads. Grep
  for the existing method first.** A tool you wrote in the same turn has not
  been tested, and its wrong answer is shaped exactly like a real finding.
  (Sprint 19: checking whether the sent hardware-plan PDF mentioned
  "schedule 4", I wrote a zlib stream-parse that reported **"9,000 ABSENT"**
  -- from the document whose headline is the 9,000-second ask. The extractor
  was broken, not the PDF. `pypdf` was already a declared dependency
  (`experiments/requirements.txt`) and already imported by
  `test_submission_artifacts.py` and `test_requirements_complete.py`; it gave
  the right answer immediately, including the genuine absence I was looking
  for. A broken reader reporting ABSENT and a real finding are the same string.
  IMP-3, Sprint 19 retrospective.)

- **Don't estimate a cost the backlog has already worked out. Search it
  first.** Card records carry the fit count, the seconds and the confidence
  because someone derived them at refinement; re-deriving from scratch
  discards that work and usually gets a different answer. (Sprint 19: asked
  whether a relaxation-schedule retest needed its own line item, I estimated
  96 metered fits at roughly 2,000 seconds from the results-row count. F95 in
  `ALL_SPRINTS_MASTER_PLAN.md` already scoped it: **4 fits, about 60 seconds**,
  range 40-110, cap 120, with the extrapolation basis stated. Two orders of
  magnitude out, in a number that would have gone to a vendor. IMP-4, Sprint 19
  retrospective.)

- **Don't state what an external system contains without opening it.** Reasoning
  from adjacent code or a stale note is not evidence. If it cannot be inspected
  this turn, write the claim with the word **unverified** and say what would
  settle it.
