# F246: local tabular foundation models on IEEE-CIS month 4

Sprint 38 Task C (#197). Entry P2-A35 and its supplements. Module
`experiments/phase2/src/f246_tfm.py`; results
`experiments/phase2/results/f246_timing.json` (seed 42, timed) and
`experiments/phase2/results/f246_tfm.json`. Labeled exploratory. Zero
metered seconds; CPU only, no API client. Built with PriorLabs-TabPFN.

## BLUF

- **Measured [SIM]. Neither model reaches LightGBM.** Mean month-4
  AUPRC over seeds 42-44: TabICLv2 0.491 and TabPFN v2 0.332, against
  LightGBM's 0.5785 (F174).
- **TabICLv2 reaches the CVQBoost proxy by the entry's rule** (0.491
  against 0.4862, above the reference minus 0.005). **But the
  reference fired**: TabICL's seeds 42 and 43 differ by 0.011, more than
  the 0.005 margin, so the margin cannot separate TabICL from the proxy.
  The result is "level with the proxy within seed noise", not "above
  it".
- **Recall at the 0.5% alert budget**: TabICL 0.132 (all month-4 rows),
  TabPFN v2 0.111 (a weighted 10,000-row sample), against LightGBM's
  0.1389 and the proxy's 0.1377.
- **What it changes**: P2-A35 adds a TFM to the default baseline set
  when it is above the proxy. The reference fired, so that is not
  shown. We add TabICLv2 anyway, a cautious choice made after the
  result was seen: later quantum claims on IEEE-CIS are compared with
  it too. The bar to beat stays LightGBM.
  TabPFN v2 at its defaults on a 2,000-row context is weak here.
- **Cost**: TabICL's month-4 score alone took 65 to 87 minutes per
  seed, and its four month-3 choices came on top; TabPFN v2 took 13 to
  17 minutes on its sample. The timed seed took about 2.1 hours, plus 11
  minutes to build features, on a machine shared with other runs.

## Per seed

| Seed | TabICL chosen (context, k) | TabICL month-4 AUPRC | TabPFN v2 month-4 AUPRC (weighted sample) |
|---|---|---|---|
| 42 | 5,000, 100 | 0.4808 | 0.3458 |
| 43 | 5,000, 100 | 0.4916 | 0.3297 |
| 44 | 5,000, 100 | 0.5012 | 0.3194 |
| Mean | | 0.4912 | 0.3317 |

TabICL chose the largest context and the largest k on every seed, and
its month-3 AUPRC rose with both (seed 44: 0.377 at 2,000 and 50, 0.513
at 5,000 and 100). The grid's edge is the best point, so a larger
context or more features may score higher; on CPU, a
50,000-row context would not fit inside the cap (P2-A35 pre-flight),
and 10,000 rows was not tried.

## Outcome block (recall at the alert budget)

| Seed | Model | 0.1% | 0.5% | 5% |
|---|---|---|---|---|
| 42 | TabICL | 0.026 | 0.133 | 0.528 |
| 43 | TabICL | 0.028 | 0.130 | 0.538 |
| 44 | TabICL | 0.029 | 0.134 | 0.546 |
| 42 | TabPFN v2 | 0.026 | 0.107 | 0.444 |
| 43 | TabPFN v2 | 0.026 | 0.107 | 0.432 |
| 44 | TabPFN v2 | 0.026 | 0.121 | 0.412 |

TabPFN v2's blocks are on its 10,000-row stratified sample of month 4,
as the supplement to P2-A35 fixes.

## Recorded per result (F249)

- TabICL: `TabICLClassifier`, weights
  `tabicl-classifier-v2-20260212.ckpt`, SHA-256
  bdc7dbd5e4ff21f8f0456fcf90c6b7cdf72dbea960f2d05b19bec19f9b3d4ed0.
- TabPFN v2: `TabPFNClassifier`, weights
  `tabpfn-v2-classifier-finetuned-zk73skhh.ckpt`, SHA-256
  cf8c519c01eaf1613ee91239006d57b1c806ff5f23ac1aeb1315ba1015210e49.

## Limits

- Three seeds, the minimum the entry allows: the seed count was set
  from 1.9 hours per seed (TabICL's time plus 0.3 of TabPFN's).
- The month-4 features are ranked on their own fold's months 0-3 (the
  supplement to P2-A35); the month-3 choice is unchanged.
- TabPFN v2 runs one fixed setting on a sample, not on every month-4
  row, and is not tuned.
- CPU only. A GPU would allow larger contexts, which this grid's edge
  suggests could help TabICL.
- The commit named in the result file is that of the last re-analysis,
  which changed only the analysis section. The run that made the rows was
  earlier, and the file does not name its commit (PR 194 review).
