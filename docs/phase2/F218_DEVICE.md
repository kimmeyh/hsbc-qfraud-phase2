# F218: Experiment 3's device arm on Dirac-3S

Sprint 36 Task E (#164). Entries P2-A11 (the device arm and its
confirmatory test) and P2-A13 (the continuous form F223 chose), both
committed before the run. Block approved by the team lead on 2026-12-01
(Sprint 36 D3 option 1, Criterion H). Every figure here is in
`experiments/phase2/results/f218_device.json`, its six raw responses
under `experiments/phase2/results/device_samples/f218_*`, or
`experiments/phase2/results/f223_forms.json`, unless a line says
otherwise. Result entry: P2-A17.

**Label.** 42/mid is P2-A11's confirmatory instance; the other five are
exploratory, as P2-A11 states. Hardware evidence (HW), 43.0 metered
seconds.

## BLUF

- **Measured.** P2-A11's confirmatory test is **not met**. On 42/mid the
  device's selection scores -0.8211330, and greedy's scores -0.8215172:
  the device is 3.84e-4 worse, where the test needs it better by more
  than 1e-6.
- **Measured.** The device is worse than greedy and worse than the best
  classical answer (F176) on all six instances, by 7.8e-5 to 1.0e-3.
- **Unverified** (an independent review, 2026-12-01; its scripts are not
  in the repository, so no result file holds these figures; F240
  recomputes them with provenance). **Dirac-3S solved the problem as sent, not the
  200:1-rounded problem that F223 built as its reference.** Every device
  sample lies within 3.8e-4 per weight of the unrounded problem's
  optimum; the best sample is within 6.3e-6. The rounded problem's
  exact optimum is at least 2.3e-3 from every sample.
- **Unverified** (the same review). The unrounded problem is strictly
  convex: the smallest eigenvalue of J is about 2.0 on all six
  instances, so it has one optimum, and a classical convex solver finds
  it. Read as the top m learners, that classical optimum reproduces the
  device's reading on 5 of 6 instances, including the confirmatory
  42/mid value exactly.
- **Inferred** (from the two Unverified bullets above). On this form the
  device acted as a convex solver. The
  confirmatory outcome could have been computed in advance with zero
  metered seconds. The run measures how faithfully the device solves a
  convex problem; it cannot show the device finding a selection a
  classical method misses.

## What ran

- **Form**: the continuous form with the native sum constraint
  (`sum_constraint` 1), `relaxation_schedule` 2, 8 samples, chosen by
  F223 because it keeps the most data after the assumed 200:1 rounding
  (worst instance 0.880 correlation).
- **Calls**: 6, one attempt each, in P2-A13's order: 42/mid, 42/free,
  43/free, 43/mid, 44/free, 44/mid. `free` has 60 variables, `mid` 136.
  Every call returned status ok.
- **Seconds**: 9, 6, 6, 8, 5 and 9 per call, 43.0 in all, against 40.8
  expected, 60.9 high and the 120 s block cap. Queue time was under
  1.2 s per call.
- **Identity**: each row's problem hash equals the hash of its stored
  arrays and of its raw response. F223 records no problem hash; its
  `rounding_kept` record matches the arrays' exactly on all six, which is
  a weaker fingerprint.
- **Corrected 2026-12-02 (Sprint 36 D6 option 2)**: the runner wrote each
  row's `stored` field as an absolute local path. Before the first push
  the recording commit was rebuilt with the six fields relative to
  `experiments/phase2/results/`, and the result carries a dated
  `corrected` note. No measured value changed.
  `test_no_absolute_paths_in_results.py` now fails any tracked Phase 2
  result that holds an absolute local path, with no allowance.
- **Relabeled 2026-12-05 (PR 170 review)**: the review's figures (the
  distances to the two optima, the smallest eigenvalue, the 5-of-6
  reproduction) were labeled Measured. No result file holds them, so they
  are now Unverified until F240 recomputes them with provenance.

## Beside F223, per instance

Gap = device objective minus the method's objective on the real
problem; positive means the device is worse.

- 42/mid: greedy +3.84e-4; best classical +3.87e-4; emulator -2.15e-3
- 42/free: greedy +7.81e-5; best classical +9.62e-5; emulator 0
- 43/free: greedy +9.90e-4; best classical +1.01e-3; emulator +7.72e-4
- 43/mid: greedy +6.53e-4; best classical +6.53e-4; emulator -1.85e-3
- 44/free: greedy +1.69e-4; best classical +1.69e-4; emulator -1.06e-3
- 44/mid: greedy +9.77e-4; best classical +9.77e-4; emulator -1.71e-3

**Inferred.** The device beats the emulator on four instances because
the emulator solved the rounded problem and the device did not. Those
gaps measure the cost of F223's rounding model, not a device advantage.

## Other observations

- **The 8 samples do not vary.** Every call returned one distinct
  selection, all 8 samples reaching it; the energy spread within a call
  is 1e-7 to 7e-7. Best of 8 carries no information about search
  variability at this setting. (Measured)
- **The top-m cut decides on small differences.** Every sample has
  every weight nonzero, and the top m hold 20-29% of the weight. On
  43/mid the m-th and (m+1)-th weights differ by 2e-7, the response's
  7-decimal resolution; it is the one instance where the device's
  selection differs from the classical optimum's. The continuous form
  does not target the m-sparse problem the reading scores. (Measured;
  the last sentence Inferred)
- **Objective order and fraud caught do not line up** (P2-A11 learning
  question 4). Recall at 0.5% is 0.128 to 0.138 across the six. On
  43/free the device catches 0.128 against greedy's 0.172 with an
  objective gap of only 9.9e-4; on 42/mid the device is worse on the
  objective but catches 0.133 against greedy's 0.132. One test month,
  no interval: exploratory. (Measured; interpretation Inferred)

## P2-A11's learning questions

1. **The emulator as a stand-in**: answered by F223 on the rounded
   problem (it reaches the exact rounded optimum on all six).
2. **What the formulation finds**: on this form, the convex optimum,
   which is below greedy's selection on all six instances once cut to m.
3. **How close the emulator is to Dirac-3S**: not comparable as built.
   The emulator rounds to 200:1 before it solves; the device's output
   shows no sign of that rounding. Why (a finer real resolution, or
   classical refinement before return) is **Unverified**; QCi's
   documentation or a probe designed for it would settle it.
4. **Whether a better objective flags more fraud**: not on this
   evidence (above).

## What this teaches

- A problem whose answer is fixed by convexity cannot show a device
  advantage. Before a metered run, a zero-metered check that the
  problem is not convex (or has more than one good solution) would have
  shown this in advance. It is raised as a retrospective item.
- F221 (the emulator improved on held-out instances) should model the
  device as solving the problem as sent, unless the resolution question
  is settled otherwise.
- A form that targets the m-sparse problem directly is needed for a
  device run to test what P2-A11 asks.
