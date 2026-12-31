# Week 7 · Impulsive maneuvers

Plan and verify a two-burn transfer between circular orbits.

**Read** — [O5 roadmap](https://github.com/NeecolasTan/spacecraft_sim/blob/master/ROADMAP.md#o5--command-impulsive-maneuvers) and [analyze_orbit.py](https://github.com/NeecolasTan/spacecraft_sim/blob/master/scripts/analyze_orbit.py).

## Model and worked example

The transfer ellipse touches 6771 and 7171 km radii. Its semimajor axis is 6971 km. Vis-viva gives a first burn of 109.29 m/s prograde. Half a transfer period takes 2896.17 s.

## Predict

At arrival will the spacecraft be faster or slower than local circular speed?

## Experiment

**[Worked Python solution](../../../orbit_lab/maneuvers.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python maneuvers.py`.

### Walk through the code

1. Restore two-body gravity. Calculate both burns using [Theory](THEORY.md).
2. Add the first impulse along velocity. Split the final integration step to stop exactly at the transfer half-period. Apply the second impulse along the new velocity.
3. Coast one target period. Plot altitude and energy, marking both burns. Compare the total with a 10° plane change at the original circular speed.

**Debug** — Check for a negative Y direction at apoapsis. Prograde follows the instantaneous velocity. Keep position continuous during a burn.

**Pass when** the orbit settles near 800 km with eccentricity below 0.0001 and total impulse within 0.1 m/s of 217.02 m/s.

[Check your reasoning](answers.md#week-7) · [Track index](README.md) · [Next week](week-08.md)
