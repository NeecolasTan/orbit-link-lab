# Week 8 · Validate a propagator

Build a reproducible report covering circular, elliptical and maneuvering trajectories.

**Read** — [Verification plan](https://github.com/NeecolasTan/spacecraft_sim/blob/master/VERIFICATION.md) and [local checks](VERIFICATION.md).

## Model and worked example

To compare at an arbitrary time, solve E − e sin E = M for eccentric anomaly E. For M = π, E = π is exact. This gives a clean apoapsis test before testing intermediate times.

## Predict

Which test would catch an orbit with correct energy but an incorrect initial phase?

## Experiment

**[Worked Python solution](../../../orbit_lab/propagator.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python propagator.py`.

### Walk through the code

1. Implement the [analytic ellipse](THEORY.md) independently of the force integrator. Compare equal-time positions for the equatorial 7800 m/s case.
2. Collect baseline, inclined, perturbed and transfer results. Save configuration, CSV, error table and plots per run.
3. Generate one report with residuals versus time, ground track and station intervals. Inject a one-sample time shift into a copy and identify which tests catch it.

**Debug** — Inspect epoch, units and frame before adjusting integration step. Check that the solver residual is below 10⁻¹² radians.

**Pass when** each [verification case](VERIFICATION.md) has a measured result and the phase-shifted copy fails the position check.

[Check your reasoning](answers.md#week-8) · [Track index](README.md) · [Final checks](VERIFICATION.md)
