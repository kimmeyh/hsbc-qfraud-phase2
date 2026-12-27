# ULB QSVM on the Dirac-3 emulator (F207)

Sprint 37 Task J (#183). **Emulated, not device evidence.** Labeled
exploratory (P2-A10). Entry: P2-A20 and its supplement in
`experiments/phase2/PREREGISTRATION_AMENDMENTS.md`, both committed before
the runs they cover. Results:
`experiments/phase2/results/f207_qsvm_emulated.json` (primary) and
`experiments/phase2/results/f207_qsvm_b5_features.json` (supplement).
Zero metered seconds. A 5-minute spike timed one fit at 0.3 s before the
run was sized; the full run took 237 s.

## BLUF

- **Measured [SIM].** Phase 1's B5 QSVM (sign-augmented primal, 13
  features, 27 variables) scores a mean test AUPRC of **0.300** (t95%
  0.203 to 0.397) over seeds 42-51 with the device replaced by the
  emulator. B5 on the device scored **0.2213** on the same ten
  stratified seeds (`experiments/results/b5_hardware.json`), and 0.212
  over all 12 fits.
- **Measured [SIM].** The emulator's answer equals the exact optimum on
  **10 of 10 seeds**, to 1e-6 per weight. So the 0.300 is the problem's
  own value, not an emulator effect.
- **Measured [SIM].** At every seed the optimum is a **vertex**: all
  weight on one negated feature, -V3 on 8 seeds and -V12 on 2. The
  model is a one-feature ranking. Recall, mean over seeds: 0.267 at the
  0.1% budget, 0.532 at 0.5%, 0.752 at 5%.
- **Inferred.** The device's lower mean is not explained by the problem;
  its optimum scores higher. Two readings fit: the device did not reach
  the vertex (11 of B5's 12 Hamiltonians exceed the about 23 dB
  resolution limit, `docs/B4_B5_HARDWARE_RESULT.md`), or it reached a
  different point. F208 (Dirac-3S) and B5's stored responses can tell
  them apart; this card did not read them.

## Learning question and answer

P2-A20 asked: can B5's QSVM score above B5's device mean (0.212) with
the device replaced by the emulator, and does the emulator differ from
the exact optimum?

- **Yes, above**: 0.300 against 0.212 (and 0.2213 like for like). The
  t95% interval's lower end, 0.203, is below both, so this is not a
  claim of a reliable gap; 6 of 10 seeds score above the device's
  same-seed row.
- **No difference** from exact on any seed.
- **What it changes**: F208 runs under its own approval. Its result can
  now be read against two known levels, the exact optimum (0.300) and
  B5's device rows (0.2213), and its weight vectors against the vertex.

## Per seed (emulator, equal to exact)

| Seed | Weight on | Test AUPRC | B5 device AUPRC |
|---|---|---|---|
| 42 | -V3 | 0.1748 | 0.2576 |
| 43 | -V12 | 0.5595 | 0.2328 |
| 44 | -V3 | 0.1962 | 0.2079 |
| 45 | -V3 | 0.2875 | 0.1956 |
| 46 | -V12 | 0.5347 | 0.2454 |
| 47 | -V3 | 0.2024 | 0.2379 |
| 48 | -V3 | 0.2725 | 0.1900 |
| 49 | -V3 | 0.2515 | 0.2602 |
| 50 | -V3 | 0.2729 | 0.2167 |
| 51 | -V3 | 0.2471 | 0.1689 |

## The feature drift, and the supplement

The primary run recomputed `data.top_k_features` and got a different
13-feature list from B5's on 7 of the 10 seeds: the mutual-information
ranking has drifted since Phase 1's environment. The supplement reran
both arms on B5's recorded lists. Every seed's score is identical,
because the chosen feature (V3 or V12) is in both lists. The drift
changed nothing here. It would matter to any model that uses more than
one feature, so a Phase 1 comparison that recomputes features should
read B5's recorded list (`b5_recorded_features`).

## Limits

- Emulated, not device evidence. The emulator is a fitted model of the
  device; here it reaches the exact optimum, so it adds no device
  behavior to the comparison.
- One dataset, a stratified split, ten seeds. No temporal fit.
- B5's own device weight vectors were not read in this card.
