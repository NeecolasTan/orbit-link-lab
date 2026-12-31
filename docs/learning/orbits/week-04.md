# Week 4 · Rotating coordinates

Convert inertial telemetry to a frame fixed to Earth.

**Read** — [Orbit CSV writer](https://github.com/NeecolasTan/spacecraft_sim/blob/master/src/telemetry.rs) and [OrbitLab sample()](../../../src/lib.rs) — compare velocity conventions.

## Model and worked example

Earth turns through 360° in 86164.09 s in this model. After one 5544.855 s orbit, the original inertial direction lies about 23.17° west in Earth-fixed longitude. Use a negative Z rotation to express the vector on rotating axes.

## Predict

What velocity should an Earth-fixed station have in each frame?

## Experiment

**[Worked Python solution](../../../orbit_lab/coordinates.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python coordinates.py`.

### Walk through the code

1. Reset the baseline. In Python rotate each position by −ωt with aligned axes at t = 0. Apply the velocity correction in [Theory](THEORY.md).
2. Rotate a point on the equator with Earth in the inertial frame. Transform it back and inspect its velocity.
3. Compare Earth-fixed velocity with centered position differences. Halve the step and record the residual.

**Debug** — Inspect Y velocity at launch. Earth rotation reduces it by about 494 m/s. Verify rotation preserves radius.

**Pass when** the station is stationary on Earth, the radius changes by less than 1 mm during the transform and the orbit shifts west.

[Check your reasoning](answers.md#week-4) · [Track index](README.md) · [Next week](week-05.md)
