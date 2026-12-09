# Sprint 37 Decisions

Every decision is written here in full before it is asked (CLAUDE.md,
"Things Claude Should NOT Do", first entry).

## D1. Which cards make up Sprint 37?
Asked 2026-12-09 at backlog refinement Pass 2 (Phase 8.4).
**What.** Sprint 37's scope, from the 2026-12-09 slate. Under Sprint 36
D2 option 2 every open card is ranked by what it can teach against its
cost (P2-A10). The team lead's earlier answers already target six cards
at Sprint 37: F238 ("first of the two", 2026-12-02), F205 (only if
F238's S edge holds), F237 (i1 option b), F239 (if EvidenceBasedDB has
read the article: it has, 2026-12-04), F240 (D7, "ranked at the Sprint
37 refinement") and F242 (D9). The learning-document update is a
standing timed task of every sprint (Sprint 36 Q1). Card estimates, all
`[no-history]`: F238 150, F240 120, F239 90, F237 40, F242 60, the
learning documents 30; F205 90 plus 210-310 metered s. Calibration:
Sprint 36's ten tasks ran at 635 of 970 estimated minutes (0.65);
its tooling tasks at 0.2-0.78, its analysis tasks at 0.39-1.45. The
sprint target is 1-2 hours including testing.
**Why it matters.**
- F238 checks the only positive reading Phase 2 has (Experiment 5b's
  segment S) on a month the proxy did not see. Its answer decides
  whether F205 spends device seconds.
- F240 decides whether any more Experiment 3 device time can teach
  anything: F218's problem was convex, so its answer was fixed in
  advance.
- F239 turns a read article into proposed experiments; the article
  argues the classical bar is now a tabular foundation model, not
  XGBoost, which changes what our champion comparison means.
- F237 and F242 are small tooling cards that the team lead asked for;
  F242 removes duplicate document test runs from the laptop.
**Kind per option.**
- Option 1: planned work with prevention (F240's convexity check before
  any device block; F237's hook; F242's single test run).
- Option 2: planned work, nearer the time target; F240 and F239 wait
  one sprint.
- Option 3: option 1 plus the Sprint 38 learning cards.
**Cost per option.** Zero metered seconds unless F205 runs.
- Option 1: F238, F240, F239, F237, F242 and the learning documents:
  490 card minutes, about 320 calibrated (0.65), about 5.3 hours; about
  20 files. If F238's held-out S edge holds, F205 adds 90 minutes and
  210-310 metered s, its block shown for approval first (Criterion H).
- Option 2: F238, F237, F242 and the learning documents: 280 card
  minutes, about 180 calibrated, about 3 hours; about 10 files. F205 as
  in option 1.
- Option 3: option 1 plus F221 (90), F224 (150) and F228 (45): 775 card
  minutes, about 500 calibrated, about 8.4 hours; about 30 files. F205
  as in option 1.
**Recommendation: 1.** Every card in it is one the team lead already
targeted at Sprint 37, and each answers a question that changes a
later decision: F238 decides F205, F240 decides future device blocks,
F239 decides whether a tabular foundation model joins the comparison.
It is over the 1-2 hour target; option 2 is the nearest to the target
that keeps F238 first. Option 3 is about four times the target.
**Options.**

1. F238 first, then F205 only if F238's held-out S edge holds (its
   block shown for approval first), F240, F239, F237, F242, and the
   learning-document update.
2. F238 first, then F205 only if F238's held-out S edge holds (its
   block shown for approval first), F237, F242, and the
   learning-document update. F240 and F239 move to Sprint 38.
3. Option 1, plus F221, F224 and F228.

## D2. Is a red proof rerun when a file it mutates changes?
Asked 2026-12-09 at backlog refinement Pass 2 (Phase 8.4), from the
Sprint 36 close-out.
**What.** Sprint 36 D8 option 1 set the rule: a red proof runs once,
when its test is written or changed, never in CI. On 2026-12-08 the
proof `test_the_git_refusal_can_fail` could not run: F210 (5443190) had
added a second copy of the line it mutates in `select_proofs.py`, and
the proof's own test file had not changed, so nothing reran it. It was
found by chance, when D8's change made its test file change.
**Why it matters.**
- A proof whose target moved either refuses to run (as here) or, in
  the rare case, mutates the wrong line and passes while proving
  nothing. The test it guards still runs on every push either way.
- One occurrence in Sprint 36. F180 (Sprint 31) recorded proofs that
  failed because a file they mutate changed; those, too, were proofs
  that broke, not defects they hid.
- A second trigger reruns some proofs in sprints that change shared
  code, which is the cost D8 removed.
**Kind per option.**
- Option 1: Prevention (a proof is rerun when its mutation target
  changes).
- Option 2: none; D8's rule stands, and a broken proof is fixed when its
  test next changes.
**Cost per option.**
- Option 1: card F243, about 30 minutes (`select_proofs.py --run` also
  selects a test file whose `Mutation` paths name a changed file; its
  test with a red proof); local proof time grows in sprints that change
  a mutated file (best guess: 1-5 proof files, 2-10 minutes).
- Option 2: 0 minutes.
**Recommendation: 2.** One occurrence, which broke a proof rather than
hiding a defect, does not justify reopening the rule set the day before.
If it recurs, the retrospective raises it with two cases.
**Options.**

1. Card F243, priority 48: `select_proofs.py --run` also selects the
   test files whose proofs mutate a changed file.
2. No card; Sprint 36 D8's rule stands.
