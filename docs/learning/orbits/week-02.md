# Week 2 · Numerical integration

Measure how timestep changes the accuracy of a propagator.

**Read** — [translation.rs](https://github.com/NeecolasTan/spacecraft_sim/blob/master/src/physics/translation.rs) — follow `k1` through `k4` and the refinement test.

## Model and worked example

For y′ = f(y), forward Euler uses y₁ = y₀ + Δt f(y₀). Semi-implicit Euler updates velocity before position. Velocity Verlet averages acceleration across the step. RK4 samples four slopes. For error proportional to Δt⁴, halving Δt should reduce error by about 16.

## Predict

Which integrator would you trust after inspecting only a smooth-looking orbit plot?

## Experiment

**[Worked Python solution](../../../orbit_lab/integrators.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python integrators.py`.

### Walk through the code

1. Use 30, 15 and 7.5 s steps for 5550 s. Save each Rust result separately.
2. Implement the three simpler updates in a scratch Python script using [Theory](THEORY.md). Start each with the same six numbers. Compare with Rust RK4.
3. Plot endpoint error and maximum absolute relative energy drift against timestep. Divide each coarse error by its refined value.

**Debug** — Inspect a single update. Evaluate Verlet’s second acceleration at the new position. Keep the final physical time identical.

**Pass when** you can identify first-, second- and fourth-order convergence and explain why the endpoint and maximum errors give different estimates for semi-implicit Euler.

[Check your reasoning](answers.md#week-2) · [Track index](README.md) · [Next week](week-03.md)
