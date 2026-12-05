# Experiment 5b: the router criterion with average precision in each segment

Sprint 36 Task G (#166), F197. Entry P2-A3 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed (4ed0dfb)
before the module and before any score below; its saturation check is
P2-A5. Run 2026-12-01 on F174's stored month-4 scores of IEEE-CIS: zero
metered seconds, no model fitted. Every figure here is in
`experiments/phase2/results/exp5b_router.json` unless a line says
otherwise.

**Label: exploratory** (Sprint 36 D5 option 1; result entry P2-A16). P2-A3 predicted that no
segment would be accepted. Segment S was accepted, so P2-A3's falsifier
fired, and a fired falsifier labels the run exploratory. This result is
not evidence that routing S to the proxy helps until a held-out check
(card F238) confirms it.

## BLUF

- **Measured.** The CVQBoost proxy is accepted on segment S, and on no
  other segment. On S its mean average-precision edge over the champion
  (LightGBM) is +0.183, positive on all 10 seeds; its edge minus the
  matched control is +0.295, 99% interval [0.248, 0.341].
- **Measured.** The proxy is below the champion on C, R and H (mean edges
  -0.196, -0.244, -0.224). HGB, the classical reference, is accepted on
  no segment. W is not scored: it has no feasible matched control.
- **Inferred.** The acceptance on S is real in the stored scores, but it
  rests on the mean-edge half of the rule alone, on 86 frauds that all
  10 seeds share, and on ranks below the operating budget's top ranks.
  The three caveats below explain each point. Read the result as a lead
  to test on later data, not as a finding.

## What ran

- **Measure**: average precision (sklearn `average_precision_score`)
  within each ProductCD segment, lane minus champion. It replaces
  Experiment 5's recall at the 0.5% budget, which saturated on C, R, H
  and S (`docs/phase2/EXP5_ROUTER.md`).
- **Room**: the champion's AUPRC is at most 0.755 (C) on any segment and
  seed, so every segment has room for an edge of 0.01 (P2-A5).
- **Alignment**: passed; every lane's stored labels match the rebuilt
  month 4 row for row.
- **Segments** (test rows): W 69,566; C 8,874; R 3,245; H 2,270;
  S 1,347. **Seeds** 42 to 51, 20 control draws per seed.
- **Rule** (P2-A3): a segment is accepted for a lane when its mean edge
  is at least 0.01 AND the 99% interval of edge minus the matched control
  lies wholly above 0.

## Results by lane

**HGB (the reference; run first, and the proxy is scored only if HGB is
accepted nowhere):**
- C: mean edge -0.015; edge minus control 0.049, interval [0.036, 0.061]
- R: mean edge -0.006; edge minus control 0.050, interval [0.022, 0.079]
- H: mean edge -0.011; edge minus control 0.046, interval [0.016, 0.076]
- S: mean edge -0.081; edge minus control -0.031, interval [-0.102, 0.041]
- W: not scored

**The proxy:**
- C: mean edge -0.196; edge minus control -0.042, interval [-0.071, -0.013]
- R: mean edge -0.244; edge minus control -0.146, interval [-0.176, -0.117]
- H: mean edge -0.224; edge minus control -0.125, interval [-0.159, -0.091]
- **S: mean edge +0.183; edge minus control +0.295, interval [0.248, 0.341]: accepted**
- W: not scored

## Three caveats

An independent fresh-eyes review on 2026-12-01 recomputed every lane
AUPRC, edge and control edge from the stored scores and found zero
difference. It found no defect that changes a verdict. It found three
facts that make "S accepted" misleading if it is reported alone. Its
scratch scripts are not in the repository, so the figures in caveats 2
and 3 are **Unverified** here.

1. **The control half of the rule does not discriminate.** (Measured,
   from the HGB rows above.) HGB's interval of edge minus control lies
   wholly above 0 on C, R and H, and HGB fails there only because its
   mean edge is below 0.01. The matched control is drawn mostly from W,
   where every lane is weak, so a lane passes this half almost by
   default. On S the acceptance therefore rests on the mean-edge half.
2. **The 10 seeds score the same test rows.** The t interval covers model
   variance only, not variance from the sample of frauds. S has 86
   frauds in 26 card and address clusters. The review's cluster
   bootstrap, which is outside P2-A3, gives a 99% interval for the edge
   of [-0.0013, 0.39]. Dropping the top 1 to 3 clusters leaves the edge
   between 0.16 and 0.24.
3. **The gain is below the budget's top ranks.** In S's top 10 both
   lanes alert only on frauds. The difference is at ranks 20 to 86: at
   the top 43 the proxy's precision is 0.96 against the champion's
   0.65. ROC AUC is about equal (0.862 against 0.866). The review also
   found that the same 40 S frauds score above every S negative on all
   seeds, and that they cluster on card1 values that had frauds in the
   training months. That reads as the model remembering known fraud
   cards, not as a leak. Whether the 40 sit at an unseen-entity value of
   a `uid_*` column is unverified.

## What this teaches

- Average precision gives the router criterion room where recall at the
  budget did not, so the design flaw Experiment 5 found is fixed.
- The control half of P2-A3's rule needs a control drawn from comparable
  segments, not mostly from W, before a future run relies on it.
- Whether the proxy's ranking on S holds on a later month, with an
  interval that covers the fraud sample, is the open question. Card F238
  holds it; it is ranked at the Sprint 37 refinement.
