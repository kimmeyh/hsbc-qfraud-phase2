# F221: the Dirac-3S emulator fitted to F218's device samples

Sprint 37 Task G (#180). Module `experiments/phase2/src/f221_emulator_fit.py`;
result `experiments/phase2/results/f221_emulator_fit.json`. **Simulated,
compared against stored device samples** (F218, Dirac-3S, six instances).
Zero metered seconds. Labeled exploratory. Run time 656 s.

## BLUF

- **The change is kept.** The setting with no coefficient rounding and
  2,000 FISTA steps lands on the device's best sample on all six
  instances. Held-out mean distance (seed 44, 2 instances): 1.2e-07 per
  weight, against 0.0024 for the current setting (rounding to 1/200 of
  the largest coefficient, 200 steps).
- **The fit is monotone in the rounding**: 1/200 gives about 0.0024,
  1/1000 about 0.0004, 1/5000 about 0.0001, none about 0. More steps
  help only once the rounding is removed.
- **What this teaches, and its limit.** On these instances Dirac-3S's
  continuous mode returned the exact optimum of the unrounded problem,
  with all 8 samples at one point (device spread 0 on every instance).
  The A31 model of a 200:1 resolution limit is **not supported** for the
  continuous mode here. **Inferred**: the instances are convex (F240:
  the smallest eigenvalue of J is 2.0), so any converged solver reaches
  the same unique point. A match on convex instances says the device
  solves convex problems exactly; it does not show that the emulator
  predicts the device on non-convex ones (D8 asks that question).

## Results

Mean over 8 emulator samples of the largest per-weight distance to the
device's best sample, fitted on seeds 42 and 43 (4 instances):

| Rounding | 200 steps | 2,000 steps |
|---|---|---|
| 1/200 (current) | 0.0024 | 0.0024 |
| 1/1000 | 0.00041 | 0.00039 |
| 1/5000 | 0.00011 | 0.000085 |
| none | 0.000053 | 1.4e-07 |

Held out (seed 44): chosen 1.2e-07, current 0.0024.

## What changes

- Later continuous-mode emulated runs pass the unrounded problem and
  2,000 steps. The emulator already takes both as arguments
  (`Dirac3Emulator(iters=..., levels=...)`, `round_shared`); the class
  defaults stay as they are, so every stored emulated result still
  reproduces.
- The integer mode's rounding (P2-A11, R = 200) is a different path and
  is not changed by this result.
