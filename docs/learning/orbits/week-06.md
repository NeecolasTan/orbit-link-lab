# Week 6 · J2 and atmospheric drag

Separate a rotating orbit plane from a decaying orbit.

**Read** — [O7 roadmap](https://github.com/NeecolasTan/spacecraft_sim/blob/master/ROADMAP.md#o7--add-environmental-perturbations) and [translation.rs](https://github.com/NeecolasTan/spacecraft_sim/blob/master/src/physics/translation.rs).

## Model and worked example

Earth’s equatorial bulge changes the direction of orbital angular momentum. The first-order secular formula in [Theory](THEORY.md) predicts about −4.86°/day for the 53° circular example. Drag removes energy. At density 10⁻¹² kg/m³, speed 7500 m/s, Cd = 2.2 and A/m = 0.01 m²/kg, drag magnitude is 6.19 × 10⁻⁷ m/s².

## Predict

At 90° inclination what happens to the secular node rate? Which force should steadily reduce semimajor axis?

## Experiment

**[Worked Python solution](../../../orbit_lab/perturbations.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python perturbations.py`.

### Walk through the code

1. Use a scratch Python RK4 implementation based on the Rust stages. Propagate the inclined circular case for 86400 s at 10 s steps with central gravity alone.
2. Repeat adding only J2, then only drag using the fixed density above. Evaluate force at each RK4 stage. Unwrap the node angle and compare slopes fitted over the day.
3. Repeat at 5 s. Compare the numerical drift in the control run to the physical changes.

**Debug** — Inspect z/r and distance units in J2. The drag dot product with atmosphere-relative velocity must be negative.

**Pass when** the prograde node regresses within 0.2°/day of the estimate and drag reduces mean semimajor axis relative to the control.

[Check your reasoning](answers.md#week-6) · [Track index](README.md) · [Next week](week-07.md)
