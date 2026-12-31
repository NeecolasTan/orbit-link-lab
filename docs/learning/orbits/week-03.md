# Week 3 · Orbital elements

Recover orbital shape and orientation from Cartesian telemetry.

**Read** — [analyze_orbit.py](https://github.com/NeecolasTan/spacecraft_sim/blob/master/scripts/analyze_orbit.py) — start with `specific_energy()`.

## Model and worked example

At r = 6771 km and tangential speed 7.8 km/s, the energy gives a ≈ 7005.58 km and e ≈ 0.03349. An ellipse reaches r = a(1+e) at apoapsis. Subtract Earth radius for altitude.

## Predict

How can you change inclination without changing energy?

## Experiment

**[Worked Python solution](../../../orbit_lab/orbital_elements.py)** · From the [orbit lab environment](README.md#run-the-solutions), run `python orbital_elements.py`.

### Walk through the code

1. Use the 7800 m/s case. Recover semimajor axis, eccentricity, inclination, ascending node, argument of periapsis and true anomaly using [Theory](THEORY.md).
2. Rotate the velocity to [0, 7800 cos(53°), 7800 sin(53°)] m/s. Enter evaluated numbers in TOML. Compare the elements.
3. Repeat with circular speed. Label undefined angles and report argument of latitude or true longitude where appropriate.

**Debug** — Inspect the norms of the node and eccentricity vectors before normalizing. Use radians internally and clamp inverse cosine inputs.

**Pass when** the eccentric case reaches about 869.17 km apoapsis altitude and rotating its initial velocity preserves a and e.

[Check your reasoning](answers.md#week-3) · [Track index](README.md) · [Next week](week-04.md)
