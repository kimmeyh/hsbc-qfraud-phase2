# F231: learner selection over overlapping time windows

Sprint 37 Task I (#182), under amendment P2-A21. Module
`experiments/phase2/src/f231_windows.py`; result
`experiments/phase2/results/f231_windows.json`. **Simulated** (the
emulator arm runs the Dirac-3 emulator, current defaults). Zero metered
seconds. Labeled exploratory. Run time 597 s.

## BLUF

- **No evidence either way.** Averaging J and C over three overlapping
  windows (days 90-149) instead of the latest window alone (days
  120-149) changes month-5 AUPRC by less than 0.001 on average for every
  method, and is higher on 3 or 4 of 6 instances. The entry read 5 or 6
  of 6 as a lead; no method reaches it.
- **The selections do change.** Every averaged support differs from its
  single-window support on all six instances, for all three methods. The
  learners chosen move; what they score on the next month does not.
- **Decision this informs.** Single-window selection stays. Averaging
  windows is not a reason to change the device formulation's instance
  build, and it is not a reason against it either.

## Results

Mean over six instances (seeds 42-44, sizes `free` and `mid`), averaged
minus single, scored on month 5:

| Method | AUPRC difference | 0.5% recall difference | Averaged higher |
|---|---|---|---|
| Greedy | 0.0009 | 0.0007 | 3 of 6 |
| Swap search from greedy | 0.0008 | 0.0007 | 3 of 6 |
| Emulator, best of 8 | 0.0007 | -0.016 | 4 of 6 |

## Departures from the entry

- The entry named swap descent from `exp3_controls`, which has none; the
  module uses `f176_below_greedy.swap_search` (best-improvement 1-swap
  from greedy), stated in its header before the run.
- The emulator arm used the emulator's current defaults (coefficients
  rounded to 1/200 of the largest, 200 steps). F221 (same sprint) found
  that setting about 0.0024 per weight from Dirac-3S's answers
  (`experiments/phase2/results/f221_emulator_fit.json`), and an
  unrounded, 2,000-step setting much closer. The emulator arm scores
  below greedy and swap search in both arms on five of six instances
  (the exception is 44 `mid`, averaged). **Inferred**: part of that gap
  is the rounding, so this arm does not stand for the device here.

## Limits

- Six instances from three seeds; one scored month. The differences are
  smaller than the spread between seeds.
