# Week 1 · Gravity and circular motion

Predict an orbit before running Rust.

**Read** — [translation.rs](https://github.com/NeecolasTan/spacecraft_sim/blob/master/src/physics/translation.rs) — inspect `derivative()` and `advance_rk4()`.

## Model and worked example

Gravity bends the velocity vector. Equating v²/r to μ/r² gives circular speed √(μ/r). The starting radius is 6371 + 400 = 6771 km. Dividing the circumference by 7.6726 km/s gives a period of 5544.855 s.

## Predict

At 5550 s, should the final Y coordinate be positive or negative? Is the distance from launch an integration error?

## Experiment

**[Worked Python solution](../../../orbit_lab/gravity.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python gravity.py`.

### Walk through the code

1. Run the [baseline](README.md). Sketch the position and velocity at launch and a quarter orbit later.
2. In Python compute the circular reference at every recorded time using [Theory](THEORY.md). Plot the distance to the initial point and to the reference separately.
3. Increase only the Y velocity to 7800 m/s. Repeat and inspect altitude and energy.

**Debug** — Break at `gravity_factor`. The first acceleration should point toward −X, with magnitude about 8.69 m/s².

**Pass when** you recover the speed and period within 0.01 of the quoted units and identify the correct comparison for error.

[Check your reasoning](answers.md#week-1) · [Track index](README.md) · [Next week](week-02.md)
