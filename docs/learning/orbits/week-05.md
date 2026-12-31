# Week 5 · Ground tracks and station access

Turn position vectors into a ground track and a contact schedule.

**Read** — [O4 roadmap](https://github.com/NeecolasTan/spacecraft_sim/blob/master/ROADMAP.md#o4--trace-the-ground-track) and [OrbitLab geometry](../../../src/lib.rs).

## Model and worked example

On a sphere the subsatellite latitude is asin(z/r). Longitude is atan2(y,x). A station at 0° latitude, 20° east lies directly under the baseline orbit when (n−ω)t = 20° expressed in radians. This gives 329.23 s.

## Predict

What happens to contact duration when the mask increases from 5° to 15°?

## Experiment

**[Worked Python solution](../../../orbit_lab/ground_tracks.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python ground_tracks.py`.

### Walk through the code

1. Compute ground coordinates and elevation with [Theory](THEORY.md). Plot longitude against latitude, breaking lines at jumps greater than 180°.
2. Find transitions through both masks. Interpolate between adjacent elevation samples to estimate acquisition and loss times. Handle passes already open at the first or last row.
3. Repeat with the circular velocity [0, 4617.485133, 6127.609735] m/s. Compare maximum latitude and station access.

**Debug** — Inspect the station zenith vector. Elevation is measured from the local horizon. A directly overhead satellite gives a normalized dot product of one.

**Pass when** the 10 s baseline samples place peak elevation at 330 s, and the inclined track reaches about ±53°.

[Check your reasoning](answers.md#week-5) · [Track index](README.md) · [Next week](week-06.md)
