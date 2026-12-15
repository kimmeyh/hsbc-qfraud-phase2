# Sprint 37 Retrospective, Claude Code Development Team draft

Written 2026-12-15, in parallel with the team lead's feedback
(retrospective step 2). Copied into `docs/sprints/SPRINT_37_RETROSPECTIVE.md`
at step 3.

1. Effective while as Efficient as Reasonably Possible: **Good.** 17 of 18
   tasks done; B (F205) not run by D9 option 2. Six device blocks used 1,958
   metered seconds, each inside its approved cap. Rework: CI's diff
   coverage found 33 refusal lines no test ran (dbcefec), and CI failed two
   tests on d2bb99c (P2-A29's Kind line, F229's unranged responses;
   7d09f7a). Each cost a push and a CI round that a local check could
   have saved (i2).
2. Testing Approach: **Good.** Refusals and resume paths had tests with red
   proofs, and the F204 cap check refused a call rather than overspend.
   But the local gate does not run diff coverage, so the 33 lines were
   found only in CI (i2).
3. Effort Accuracy: **Good.** Actual 842 task minutes against 1,845
   planned (46%). Three non-device tasks (J, Q, I) took under a fifth of
   their estimates. The device tasks K, N and O ran over (84, 100 and 100
   against 60), because their timers counted the queue wait; B counted 90
   minutes of idle time with no run. The ratios are in
   `docs/VELOCITY_LOG.md`.
4. Planning Quality: **Good.** Task R (the learning documents) depended on
   A, B, C and P, but not on the device tasks K to O. So the documents'
   Sprint 37 entries were written on 2026-12-11, before any device result,
   and the team lead saw no device results in them (A6; i3). F204's cap
   (340 s) was set before the quote model learned from the new calls, and
   it refused seed 51 (D15).
5. Model Assignments: **Very Good.** The advisor caught an unverified cause
   claim in the validation file and a framing error in D16 before either
   was relied on.
6. Communication: **Good.** D16's first answer ("a simulator cannot beat the
   best classical method") answered a narrower question than the team
   lead's goal, better predictions than the published best by any method.
   Corrected on 2026-12-15 with a dated note and D18.
7. Requirements Clarity: **Very Good.** The goal above surfaced at Manual
   Validation and is now recorded (D16's note, memory).
8. Documentation: **Good.** Every result page names its result file and
   passes the figure guard. The learning documents lagged the device
   results until A6 (i3).
9. Process Issues: **Good.** A run log written into the results folder left
   an untracked file, so the gate exited 2 and the push was blocked; moved
   to the scratchpad. The heredoc hook blocked a Python edit; the Edit tool
   was used.
10. Risk Management: **Very Good.** All metered work stopped for per-block
    approval (D10 to D15); every block stayed inside its cap; the balance
    was read before and after (6,362 s left).
11. Next Sprint Readiness: **Very Good.** F246, F249, F232, F250 and F252
    are carded for Sprint 38. D18 is open.
12. Architecture Maintenance: **Very Good.** Amendments P2-A17 to P2-A30
    were committed before their runs; every new result carries provenance
    and, where scored, the outcome block.
13. Minor Function Updates for the Next Sprint Plan: none beyond the
    improvements below.
14. Function Updates for the Future Backlog: F250 and F252 (from D16 and
    D17); F253 if D18 is answered 1 or 2.
15. Assigned Coding Agents Quality: see the review findings section.
16. Questions to be discussed before ending the sprint: D18.
