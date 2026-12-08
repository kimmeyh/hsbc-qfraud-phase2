# Sprint 36 Retrospective

**Sprint**: 36, Experiment 3's device arm and the tooling before it
**Date**: 2026-12-05
**Scope**: F222 (A), F229 (B), F233 (C), F223 (D), F218 (E), F227 (F),
F197 (G), F210 (H), F236 (I), F178 (J). K out (Sprint 35 i1 b, F237).
Issues #160-#169, all closed. Draft PR #170.
**Effort**: `.claude/sprint_status.json` `task_actuals`, against the
plan's estimates. See category 3.
**Metered seconds**: 43.0 (F218, approved as D3; 6 calls).

## Scoring, both roles

The team lead scored every category **Very Good**. Claude scored four
lower. The improvements come from the lower scores, the PR 170 review
findings, and the team lead's request of 2026-12-05 to investigate the
security plugin's prompt-hook timeout (i5).

| Category | Team lead | Claude |
|---|---|---|
| Effective while as efficient as reasonably possible | Very Good | **Good** |
| Testing approach | Very Good | **Good** |
| Effort accuracy | Very Good | Very Good |
| Planning quality | Very Good | **Good** |
| Model assignments | Very Good | Very Good |
| Communication | Very Good | Very Good |
| Requirements clarity | Very Good | Very Good |
| Documentation | Very Good | Very Good |
| Process issues | Very Good | **Good** |
| Risk management | Very Good | Very Good |
| Next sprint readiness | Very Good | Very Good |
| Architecture maintenance | Very Good | Very Good |
| Assigned coding agents quality | Very Good | Very Good |

Team lead: minor function updates "none"; backlog additions "none";
questions before ending the sprint "none".

## Sprint 36 Retrospective Feedback

The team lead gave combined Product Owner, Scrum Master and Lead
Developer feedback on 2026-12-05, with "Manual Validation complete",
recorded verbatim under each of the three roles.

### 1. Effective while as Efficient as Reasonably Possible
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. All ten tasks shipped. The
  one metered block (F218, 43.0 s of a 120 s cap) ran first time with
  all six responses stored. Rework: the F218 runner's absolute paths
  cost a 13-commit history rebuild (D6 option 2); the Phase 5 suite
  found F229 stale and 38 unregistered figures, about 60 minutes that a
  per-task run of the figure guard would have avoided. The largest
  loss was F218 itself: the convexity that decided its outcome was
  checkable with zero metered seconds before the block was asked (i1).

### 2. Testing Approach
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Every new refusal and guard
  got a red proof. Gaps: CI's diff-coverage step found 10 untested
  refusals the local gate missed (two pushes, before F210's
  `--refusals` existed); `test_phase2_figures_resolve.py` is not run in
  tasks that write documents, so 38 figures reached Phase 5 unresolved
  (i2); F229's coverage test went red only after another task (F218)
  added stored responses. The PR 170 review found two resume defects
  in F218's runner that no test covered (fixed, ab063cf).

### 3. Effort Accuracy
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. Estimate against actual,
  minutes: A 40/31, B 60/57, C 60/12, D 135/52, E 150/247, F 120/30,
  G 75/86, H 60/12, I 240/159, J 30/39. B, E and G include one
  45-minute review-fix session, reopened on all three in parallel, so
  it is counted three times (i4); without that, the total is 590 of
  970 (0.61). Tooling tasks ran at 0.2-0.25 of estimate; the device
  task ran 1.35 over, from the fresh-eyes review and write-up.
  (Corrected 2026-12-08: 590 removes the shared session entirely. With
  it counted once, split 15 minutes to each of B, E and G as i4 c
  records in `VELOCITY_LOG.md`, the total is 635 of 970 (0.65). The
  device task ran at 1.45 of its estimate with the split (1.65
  without it), not "1.35 over". The tooling tasks ran at 0.2-0.25,
  except Task A at 0.78.)

### 4. Planning Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. Dependencies (A, B, C before
  D; D before E) held, and the acceptance criteria were specific enough
  to walk with commit hashes. Two misses: part 2 of F236 was sized at
  150 minutes before the 20-qubit timing existed (D4 replan), and
  F218's design was not checked for convexity before its block was
  asked (i1).

### 5. Model Assignments
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The fresh-eyes reviews
  of Experiment 5b and F218 found the decisive F218 facts (no 200:1
  rounding; strict convexity). Their scripts were not kept, so the PR
  170 review relabeled those figures Unverified until F240 (i3).

### 6. Communication
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. D1-D7 were stored in
  full before they were shown. Two misses, each corrected in the same
  turn: one footer typed instead of generated (the Stop hook caught
  it), and one reply that stated the Dirac-3 balance from the wrong
  call.

### 7. Requirements Clarity
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The TFM backlog request
  named no paper at first; F239 was written with the gap stated and the
  link added when given. The A1 question surfaced a real requirement
  (a non-convex device test), now F240.

### 8. Documentation
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. Write-ups for F218, F236
  and Experiment 5b; amendments P2-A13 to P2-A17; learning documents at
  their next versions. Gaps: three inventory rows with blank time
  cells; F223 records no problem hash, so F218's identity check against
  it is weaker.

### 9. Process Issues
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Good. The security plugin's prompt
  hook timed out at 30 s on the retrospective prompt; it has timed out
  191 times in five projects since 2026-11-02, 34 in this repository
  (investigation below, i5). Also: a `--parallel` reopen counts the
  same minutes on each task (i4); `ClassifierBase.__init__` in
  eqc-models raises (`super(self)`), so the runner sets attributes
  directly; the pre-push gate took up to 45 minutes for small doc
  commits; the shell hooks blocked several Python one-liners (worked
  around with script files, as they direct).

### 10. Risk Management
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. Metered risk held: 43.0 s
  against a 120 s cap and 40.8 s expected. Absolute local paths in a
  public result were caught before the push by the fresh-eyes review;
  the guard now exists (D6). Unmitigated risk found: device blocks
  designed without a convexity check (i1).

### 11. Next Sprint Readiness
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. Sprint 37 candidates are
  carded: F237, F238, F205 (if F238), F239 (if EvidenceBasedDB has read
  the article), F240, F221, F187 (re-estimated). F238 needs a later
  labeled IEEE-CIS month, checked at refinement.

### 12. Architecture Maintenance
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. No drift from the frozen
  preregistration; every departure is a dated amendment. New results
  carry provenance and outcome blocks. F229 gained a fallback to stored
  arrays, not a second record path. The `--replace` reason now comes
  from the command line, not a module constant (PR 170 review).

### 13. Minor Function Updates for the Next Sprint Plan
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [DEV] i2 and i3 below, each with
  its timing in option a.

### 14. Function Updates for the Future Backlog
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: [DEV] Items i1, i4 and i6 below,
  each with its card number in its options. F239 and F240 were carded
  at the team lead's request during the sprint.

### 15. Assigned Coding Agents Quality
- **Product Owner**: Very Good
- **Scrum Master**: Very Good
- **Lead Developer**: Very Good
- **Claude Code Development Team**: Very Good. The two fresh-eyes agents
  were correct on first pass and found what the main loop missed. The
  PR 170 review agent's four findings were each confirmed against the
  code and fixed.

### 16. Questions to be discussed before ending the sprint
- **Product Owner**: none
- **Scrum Master**: none
- **Lead Developer**: none
- **Claude Code Development Team**: Whether to delete the local branch
  `backup/sprint36-pre-d6` (never pushed). Asked as i7.

## Review findings and their classes (input to the improvements)

PR 170 reviews of 2026-12-05: pr-review-toolkit (four findings, each
confirmed and fixed in ab063cf) and Copilot ("no open issues").

- **F218's resume**: a resume over a failed row could mark the result
  complete; a paid call never read could be skipped on resume. Both now
  refuse, with tests and red proofs.
- **Absolute paths**: the guard missed a quoted exception with doubled
  backslashes, `/mnt/c/...` and `/tmp/pytest-of-...`. Widened, with red
  proofs; UNC paths are deliberately not matched.
- **Replace reasons**: Experiment 5b and F229 carried a fixed `REPLACE`
  string, so every rerun replaced the result with the same reason. The
  reason now comes from `--replace "<reason>"`.
- **F218's review figures** were labeled Measured with no result file
  behind them. Relabeled Unverified; F240 recomputes them (i3).
- **Not fixed, lower confidence** (root causes recorded, i6): a
  ValueError on an all-zero problem in `rounding_kept` and
  `dynamic_range_db` (callers never send one); `stored_path` raising
  after a paid call in f218 (the response is already stored);
  `test_f236_shots.py` skips the whole module at import if the
  simulator is missing.
- **Classes**: a resume path not tested (single; root cause: the runner
  was tested on fresh runs only); a guard pattern narrower than the
  forms it guards (single; root cause: written against the one form
  seen); a module constant where a run argument belongs (two modules,
  same commit pattern; fixed in both); a figure without its script
  (recurring with Sprint 35's registered "not recomputed" figures; i3).

## Investigation: the security plugin's prompt-hook timeout

Asked by the team lead on 2026-12-05, verbatim: "add an investiation
[sic] and resolution to this to the retrospective and improvemnets
[sic]", quoting:
"UserPromptSubmit hook [bash "${CLAUDE_PLUGIN_ROOT}/hooks/sg-python.sh"
"${CLAUDE_PLUGIN_ROOT}/hooks/security_reminder_hook.py"] timed out after
30s. Its output was discarded."

**What the hook is.** It belongs to the `security-guidance` plugin
(claude-plugins-official), not to this repository. This session loaded
version 2.0.21; 2.0.23 is installed. On each prompt it starts Python
through the `sg-python.sh` launcher and records a git baseline of the
working tree, so its Stop review covers only that turn's changes. Its
`hooks.json` gives SessionStart a 180 s timeout and PostToolUse 60 s,
but gives UserPromptSubmit **no timeout**, so Claude Code's default
applies (30 s, from the message). It is marked `holdsTools`, so the turn
waits for it.

**This instance (Measured).** From the session transcript and the
plugin's log (`~/.claude/security/log.txt`):

- Prompt submitted 20:23:52; hook canceled 20:24:22 (30.3 s).
- The hook's Python wrote its first line at 20:24:16, 23.7 s after the
  prompt. It logged its work done at 20:24:22.67 (5.8 s: baseline
  3.9 s, untracked list 1.7 s), 84 ms before the cancel.
- So about 24 s went to the launcher and Python's start, before the
  hook's own code ran. Why that stage took 24 s is **Unverified**: the
  session had been idle 7 hours, and other Claude sessions were active
  on the machine at the time. Timed now, the launcher alone takes 1.4
  to 6.7 s per start (6 runs, both versions).

**How often (Measured, from the session transcripts).** Every canceled
run of this hook is a timeout (`timedOut: true`):

- This repository: 34 (30.2 to 35.1 s), from 2026-11-02 to 2026-12-06.
- 157 more in other projects on this machine (up to 80.9 s): 191 in
  all, at least 95 minutes of held turns (191 times the 30 s floor).
- The days with most (2026-11-02, 2026-12-01, 2026-12-04) were days of
  heavy parallel test runs; that link is **Inferred**, not measured.
- In the hook's own log, 225 prompt-hook starts over two log files:
  about 215 logged their finish, at most 14.4 s after Python started;
  about 10 never did, which is how a run stopped at the timeout looks.
  So the hook's code is usually not the slow part, but on those runs
  the log cannot say which part was.

**Effect.** No repository file is touched. The turn waits up to 30 s;
the baseline for that turn is not taken, so the plugin keeps the
previous one ("preserving prior baseline" in its log) and its next Stop
review covers a wider diff. No security check is skipped.

**What this repository cannot do.** The plugin's files are in
`~/.claude/plugins/cache/` and are replaced on each update, so an edit
there is lost. Its switches (`ENABLE_STOP_REVIEW=0`,
`ENABLE_CODE_SECURITY_REVIEW=0`) skip only the untracked list (1-3 s),
not the launcher. Claude Code's hooks page documents the 30 s default
for UserPromptSubmit and that settings hooks are added beside a
plugin's, not merged into them; no page describes a setting that changes
a plugin hook's timeout (https://code.claude.com/docs/en/hooks.md,
read by a docs agent 2026-12-05). What a project can do is turn the
plugin off for itself: `enabledPlugins` with the plugin set to false in
`.claude/settings.local.json` (personal, not committed) overrides the
user-level true (https://code.claude.com/docs/en/plugins/loading.md).

**Upstream.** The newest published copy of the plugin (2.0.23, in the
local marketplace clone) still sets no timeout on the prompt hook, so
an update does not fix it. Open issues #6315 (launcher probes have no
timeout) and #3870 (the Store stub hangs) are related; neither applies
here, where `python3` resolves to a regular install first. No open
issue asks for a timeout on the prompt hook (searched 2026-12-05).
(Added 2026-12-08: both issues are in anthropics/claude-plugins-official,
not this repository. In i3 below, "line 95" means the fresh-eyes bullet,
line 94 at 4bb5d95. In i5, option c costs 20 minutes, not 15, because
it is option a plus one line; the decision table records 20.)

**Side finding, not causal.** A machine-level process leak, outside
this repository, was found and reported to the team lead in chat; it
uses no CPU and does not explain the timeouts.

## Improvements proposed

Format: `docs/SPRINT_RETROSPECTIVE.md` step 5. Test impacts are best
guesses unless marked measured.

### i1. A device block shows its problem is not convex before it is asked
- **What it is:** the Criterion H block request in
  `docs/SPRINT_PLANNING.md` (its device-block section, beside Sprint 35
  i6's reachability check) gains one line: the smallest eigenvalue of
  each problem's J and the number of distinct optima from a classical
  multi-start, computed with zero metered seconds and stated in the
  request. A convex problem needs a stated reason to run.
- **Source:** category 1, 4 and 10 (Claude); F218_DEVICE.md "What this
  teaches"; the team lead's A1 question (F240).
- **What it prevents:** a metered block whose outcome is fixed in
  advance, at the sprint card stage.
- **Prevention or control:** prevention.
- **Extends:** Sprint 35 i6 (constraints shown reachable) and the
  Criterion H request; no new document.
- **Long-term value:** every future device block (F240, F221, F187)
  passes through it.
- **Evidence:** once (F218, 43.0 s metered and about 200 minutes of
  task time on a result a classical solver predicts).
- **Pros and cons:** pro: a one-line check before every block. Con: a
  problem too large for exact eigenvalues needs an estimate.
- **Effort:** a: 15 minutes, 1 file, no test impact. b: 60 minutes, a
  check in a pre-block script with a test and a red proof, +5 s per
  suite run (best guess, one small eigenvalue test). e: 0.
  - a. Now: add the line to `docs/SPRINT_PLANNING.md`. Pro: applies to
    F240's first block. Con: a rule, not a guard. **(Recommendation)**
  - b. Backlog F241, priority 15, Sprint 37 with F240: a script that
    refuses a convex problem unless the plan states why. Pro: enforced.
    Con: one more script before F240 shows the form it needs.
  - e. Skip, track. Pro: no time. Con: F240 may repeat F218.

### i2. A task that writes a document runs the figure guard before it closes
- **What it is:** `docs/SPRINT_CHECKLIST.md`'s task-end item (line 32,
  where F210 runs `--refusals`) adds: if the task changed a document
  under `docs/phase2/` or a result, run
  `experiments/src/test_phase2_figures_resolve.py` and
  `test_f229_dynamic_range.py::test_the_result_ranges_every_stored_problem`.
- **Source:** category 1 and 2 (Claude); Phase 5 found 38 unresolved
  figures and a stale F229 result (a9276bb, e7afccb).
- **What it prevents:** figures and results that fail only at Phase 5,
  at the development stage.
- **Prevention or control:** control at the development stage; the
  guard exists, it is run earlier.
- **Extends:** the F210 task-end step; no new test.
- **Long-term value:** every write-up task (most device and experiment
  tasks) writes figures.
- **Evidence:** once this sprint, about 60 minutes of Phase 5 rework.
- **Pros and cons:** pro: the error is found in the task that made it.
  Con: about 2 minutes per document task.
- **Effort:** a: 10 minutes, 1 file; test impact about +116 s per
  document task (measured 2026-12-05, the guard without its proofs).
  e: 0.
  - a. Now: add the step to the checklist. Pro: applies from Sprint 37.
    Con: 2 minutes per document task. **(Recommendation)**
  - e. Skip, track. Pro: no time. Con: Phase 5 keeps finding them.

### i3. A review's figures are kept with the script that made them
- **What it is:** a fresh-eyes or PR review that computes a figure
  saves its script under `experiments/phase2/reviews/` and its output
  with provenance; a write-up cites a review figure only from that
  output. The rule goes in `docs/SPRINT_EXECUTION_WORKFLOW.md` under
  the fresh-eyes evidence review (line 95), and in the kept fresh-eyes
  prompt in `docs/agent_prompts/`.
- **Source:** category 5 (Claude); PR 170 review finding (F218's
  figures relabeled Unverified).
- **What it prevents:** a figure in a write-up with no recomputable
  source, at the development stage.
- **Prevention or control:** prevention.
- **Extends:** the fresh-eyes review step and the provenance rule.
- **Long-term value:** reviews are where the decisive facts came from
  in two sprints.
- **Evidence:** twice (Sprint 35's figures registered "not
  recomputed"; Sprint 36's F218 figures).
- **Pros and cons:** pro: every figure traceable. Con: review agents
  must write files.
- **Effort:** a: 15 minutes, 2 files, no test impact (best guess:
  `test_agent_prompts.py` reads the prompt, under 1 s). e: 0.
  - a. Now: the rule in the workflow and the prompt; F240 already recomputes F218's
    figures. Pro: costs one prompt line per review. Con: not enforced
    by a test. **(Recommendation)**
  - e. Skip, track. Pro: no time. Con: Unverified figures recur.

### i4. A parallel reopen counts shared minutes once
- **What it is:** `scripts/update_sprint_status.py` splits the minutes
  of a session reopened on several tasks with `--parallel` evenly
  among them, so the velocity log adds up to wall time.
- **Source:** category 3 and 9 (Claude).
- **What it prevents:** inflated actuals in `docs/VELOCITY_LOG.md`, at
  the sprint process stage.
- **Prevention or control:** prevention.
- **Extends:** `--reopen-task --parallel` (Sprint 35 i1).
- **Long-term value:** every review-fix session that spans tasks.
- **Evidence:** once (45 minutes counted three times, B, E and G).
- **Pros and cons:** pro: actuals match the clock. Con: an even split
  is an approximation.
- **Effort:** a: 40 minutes, 2 files with a test and a red proof, +1 s
  per suite run (best guess). c: 5 minutes, 1 file (the velocity log),
  no test impact (no test reads the split). e: 0, no test impact.
  - a. Backlog F242, priority 24, Sprint 37. Pro: fixed at the source.
    Con: 40 minutes for a bookkeeping error.
  - c. Now: record this sprint's rows with the 45 minutes split (15
    each) and a note. Pro: correct numbers today. Con: recurs.
    **(Recommendation)**
  - e. Skip, track. Pro: no time. Con: inflated rows.

### i5. The security plugin's prompt-hook timeout is recorded and reported upstream
- **What it is:** (1) a `docs/TROUBLESHOOTING.md` entry under Hooks:
  symptom (the 30 s timeout message), cause (the plugin's prompt hook
  has no timeout and a slow interpreter start), pointer (this
  retrospective's investigation); no action needed in this repository.
  (2) An issue text in `wip/` for the team lead to file on
  anthropics/claude-plugins-official asking for an explicit timeout on
  the UserPromptSubmit hook, with the counts above. Filing it is
  public, so it is the team lead's action.
- **Source:** the team lead's request, 2026-12-05; category 9.
- **What it prevents:** a future session re-investigating the same
  message (troubleshooting entry, development stage); the timeout
  itself only if upstream acts. Prevention at the source is not in
  this repository's reach, because the plugin's files are replaced on
  update.
- **Prevention or control:** control (a lookup) here; prevention
  upstream.
- **Extends:** `docs/TROUBLESHOOTING.md`'s Hooks section.
- **Long-term value:** the message recurs in every project on this
  machine that uses the plugin.
- **Evidence:** 191 timeouts since 2026-11-02 (34 here), at least 95
  minutes of held turns; this investigation took about 40 minutes.
- **Pros and cons:** pro: the investigation is found by search next
  time. Con: the 30 s waits continue until upstream changes.
- **Effort:** a: 20 minutes, 2 files (one in `wip/`, not committed; the
  issue text names no person, path or other project), test impact
  about +1 s per suite run (`test_us_english.py` reads one more
  paragraph; best guess). c: 15 minutes, a's work plus one line in
  `.claude/settings.local.json` (ignored by the user-level git ignore,
  not by this repository's), test impact: none, and
  about 30 s saved on each prompt that would have timed out (measured
  floor). e: 10 minutes, 1 file, about +1 s per suite run (best guess).
  f: 0, no test impact.
  - a. Now: the troubleshooting entry, and the issue text for the team
    lead to file. Pro: covers this repository and the source. Con:
    the 30 s waits continue until upstream changes.
    **(Recommendation)**
  - c. a, and also turn the plugin off for this repository only in
    `.claude/settings.local.json` (`enabledPlugins`, the plugin set to
    false; takes effect at the next session start). Pro: no more waits
    here. Con: loses the plugin's edit warnings and commit reviews in
    this repository.
  - e. Troubleshooting entry only. Pro: 10 minutes. Con: upstream never
    hears of it.
  - f. Skip. Pro: no time. Con: the next session investigates again.

### i6. The review's lower-confidence items are carded
- **What it is:** one card for the three unfixed review items: a clear
  refusal for an all-zero problem in `rounding_kept`, a non-raising
  `stored_path` after a paid call in f218, and a per-test skip in
  `test_f236_shots.py`.
- **Source:** PR 170 review findings not fixed.
- **What it prevents:** a confusing error after a paid call, at the
  development stage.
- **Prevention or control:** prevention.
- **Extends:** the existing modules and their tests.
- **Long-term value:** small; the paid-call item matters for F240's
  device runs.
- **Evidence:** found once, by the review; none has occurred.
- **Pros and cons:** pro: closes the review. Con: time on paths not
  yet hit.
- **Effort:** a: 45 minutes, 3 modules and their tests with red
  proofs, +3 s per suite run (best guess). e: 0.
  - a. Backlog F243, priority 22, Sprint 37 before F240's device block.
    Pro: fixed before the next paid call. Con: 45 minutes.
    **(Recommendation)**
  - e. Skip, track. Pro: no time. Con: the paid-call path stays rough.

### i7. The local backup branch is deleted
- **What it is:** `backup/sprint36-pre-d6` keeps the pre-D6 history
  locally and is never pushed. Delete it with `git branch -D`.
- **Source:** category 16 (Claude).
- **What it prevents:** a stale branch holding absolute local paths
  being pushed by mistake, at the sprint process stage.
- **Prevention or control:** prevention.
- **Extends:** D6 option 2.
- **Long-term value:** one fewer branch to explain.
- **Evidence:** the rebuilt line is on the remote and CI is green on
  4bb5d95.
- **Pros and cons:** pro: no stale history. Con: the old line is gone
  (it differs only in `f218_device.json`).
- **Effort:** a and b: 1 minute, no files, no test impact. e: 0.
  - a. Delete now. Pro: done. Con: no fallback before the merge.
  - b. Delete at Sprint 37 Phase 1, once `gh pr view 170` shows it
    merged. Pro: a fallback until the merge. Con: one more step later.
    **(Recommendation)**
  - e. Keep it. Pro: none. Con: it stays.

## Improvement Decisions

Answered 2026-12-08, verbatim: "i1. e i2. a - only runs when a document
changes and never in full-suite i3. a i4. c i5. c but I disabled the
security plugin already  i6. e i7. a". All items are answered.

| # (i1-in) | Title | Alternative taken (a-z) | Effort | Decision (now/backlog/skip) |
|---|---|---|---|---|
| i1 | Convexity shown before a device block | e | 0 | skip, tracked |
| i2 | Figure guard at a document task's end | a | 10 min | now (`SPRINT_CHECKLIST.md` Phase 4): only when the task changed a document, the two figure tests only, never the full suite. A task that changes only a result no longer triggers it |
| i3 | Review figures kept with their scripts | a | 15 min | now (`SPRINT_EXECUTION_WORKFLOW.md` Phase 5, `docs/agent_prompts/fresh_eyes.md`) |
| i4 | Parallel reopen counted once | c | 5 min | now (`VELOCITY_LOG.md` Sprint 36 rows, 15 minutes each to B, E and G; `task_actuals` unchanged); the tool is not changed, so it recurs |
| i5 | Plugin prompt-hook timeout | c | 20 min | now (`TROUBLESHOOTING.md` Hooks entry; issue text in `wip/` for the team lead to file). The plugin was already turned off by the team lead in the user settings, which covers every project, so no `.claude/settings.local.json` line was added |
| i6 | Review's lower-confidence items | e | 0 | skip, tracked |
| i7 | Local backup branch deleted | a | 1 min | now (deleted 2026-12-08 at 10046ae; no remote branch held it) |
