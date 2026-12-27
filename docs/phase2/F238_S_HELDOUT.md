# F238: Experiment 5b's segment S on later months

Sprint 37 Task A (#174). Entry P2-A18 in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, committed before the
run. Result: `experiments/phase2/results/f238_s_heldout.json`. Labeled
**exploratory** (P2-A16: Experiment 5b's falsifier fired). Zero metered
seconds; run time 24.9 minutes, under the 30-minute cap.

## BLUF

- **Measured [SIM]. S's edge does not hold** on the primary month
  (month 5), on month 6 or on both pooled, by P2-A18's fixed rule (mean
  edge at least 0.01 and the 99% cluster interval's lower end above 0).
- Month 5: the proxy's AUPRC on S is above the champion's on **10 of 10
  seeds**, mean edge **+0.083** (seed 99% interval 0.059 to 0.108).
  The 99% interval over S's 579 (card1, addr1) clusters is **-0.039 to
  0.226**: the edge is not stable across the fraud clusters.
- Month 6 (185 S rows, 29 frauds): mean edge **-0.165**, negative on
  every seed.
- **At the operating budget the proxy catches fewer of S's frauds**:
  inside the global 0.5% budget on month 5, a mean of 20.2 S frauds
  for the proxy against 29.1 for the champion.
- **Reading (P2-A18)**: month 4's S acceptance is not shown to hold on
  a later month (month 5's cluster interval crosses 0; month 6's
  interval, -0.408 to 0.042, includes 0 too); routing S to the proxy is
  closed. F205 runs either way (team
  lead, 2026-12-09).

## Reproduction check

Each refit scored month 4 first. All 20 refits (10 seeds, 2 lanes)
matched F174's stored month-4 scores exactly (largest absolute
difference 0.0, tolerance 1e-6), so the later months are scored by
F174's own models.

## Held-out months

| Month | S rows | S frauds | Clusters | Mean edge | Seeds positive | Seed 99% | Cluster 99% | Holds |
|---|---|---|---|---|---|---|---|---|
| 5 (primary) | 2,925 | 138 | 579 | +0.0831 | 10 | 0.0586 to 0.1076 | -0.0394 to 0.2265 | No |
| 6 | 185 | 29 | 129 | -0.1650 | 0 | -0.2064 to -0.1236 | -0.4083 to 0.0421 | No |
| 5 and 6 | 3,110 | 167 | 626 | +0.0401 | 10 | 0.0167 to 0.0635 | -0.0815 to 0.1842 | No |

Mean S AUPRC, month 5: proxy 0.4894, champion 0.4063. Month 6: proxy
0.629, champion 0.794.

**Matched control** (segments C, R and H, 20 draws per seed): on month
5 the edge minus the control's edge is +0.291 (99% t interval 0.254 to
0.328). The control's own edge is negative (the proxy trails the
champion on matched non-S rows), so S differs from the matched rows on
month 5. On month 6 the difference is -0.031 (-0.077 to 0.015).

## At the alert budgets (all rows, mean over seeds)

| Month | Lane | Recall 0.1% | Recall 0.5% | Recall 5% |
|---|---|---|---|---|
| 5 | Proxy | 0.035 | 0.131 | 0.479 |
| 5 | Champion | 0.029 | 0.138 | 0.540 |
| 6 | Proxy | 0.023 | 0.106 | 0.466 |
| 6 | Champion | 0.023 | 0.111 | 0.558 |

The champion leads at 0.5% and 5% on both months. At 0.1% on month 5
the proxy's recall is higher, but its tied scores make it flag 91 to
169 rows against the budget's 87, so that figure is inflated by ties
(Corrected 2026-12-11, Sprint 37 review).

## Drivers and entities (seed 42, month 5)

- **Proxy**: setting `uid_TransactionAmt_std` to its training median
  drops the proxy's S AUPRC by 0.056 (the champion's by 0.036). The
  next largest drop is 0.010 (V201).
- **Champion**: its largest mean contributions on S's frauds are V156,
  V257, V139 (negative), V201 and V70.
- **Entities**: the proxy ranks 45 S frauds above every S negative,
  the champion 24. Of the proxy's 45, 67% have a `uid` never seen in
  months 0-3; of the champion's 24, 100%; of all S frauds, 70%.

## What this teaches

- The month-4 acceptance rested on a ranking edge that a fresh month
  does not keep once the fraud clusters are resampled; month 6's mean
  edge is negative, but its interval includes 0, so it is not shown to
  reverse either.
- Within S the proxy ranks more frauds above every S negative (45
  against 24), yet inside the global 0.5% budget the champion catches
  more S frauds: the proxy's S scores sit lower against the other
  segments' scores, so fewer S rows reach the global budget. The
  deficit is where S lands across segments, not weak ranking within S. That was the third caveat of Experiment 5b's review, and it
  holds on a new month.
- Routing S to the proxy is closed. The learning documents record it
  as a lead that did not survive held-out months.

## Limits

- Months 5 and 6 come from IEEE-CIS's last 60 days; month 6 is about 2
  days of data.
- The drivers and entity check use one seed and one month.
- Exploratory: no confirmatory claim either way.
