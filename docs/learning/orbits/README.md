# Orbital mechanics · 2–3 hours per week

The [orbit lab](../../../orbit_lab/) has a complete Python solution for every week. Each experiment starts with the same SI units as spacecraft_sim. The supplied [baseline](../../../orbit_lab/baseline.toml) starts at 400 km altitude and advances 5550 seconds in 10-second steps.

## Run the solutions

From the repository root with Python 3.11 or newer, run

```sh
cd orbit_lab
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python gravity.py
python -m unittest
```

On later visits run just `cd orbit_lab` and `source .venv/bin/activate`. Each lesson gives the command for its completed experiment. Weeks 3 and 4 print results in the terminal. The plotting exercises save figures to `orbit_lab/output/`. Run `python propagator.py` to generate `output/report.md` and the six cases with their inputs, state histories, plots and errors.

### Rust cross-check

Week 2 automatically runs the Rust CLI when Cargo and a sibling [spacecraft_sim checkout](https://github.com/NeecolasTan/spacecraft_sim) are available. It writes temporary scenario files, puts Cargo artifacts in the lab output folder and compares all three time grids against Python. The analytical and Python exercises also run independently.

For manual Rust experiments use the [original workbook](https://github.com/NeecolasTan/spacecraft_sim/blob/master/LEARNING.md#orbit). Follow the Python steps below as a walkthrough of the finished code, or repeat them in a scratch script.

## Sessions

1. [Gravity and circular motion](week-01.md)
2. [Numerical integration](week-02.md)
3. [Orbital elements](week-03.md)
4. [Rotating coordinates](week-04.md)
5. [Ground tracks and station access](week-05.md)
6. [J2 and atmospheric drag](week-06.md)
7. [Impulsive maneuvers](week-07.md)
8. [Validate a propagator](week-08.md)

[Theory](THEORY.md) · [Verification](VERIFICATION.md) · [Answers](answers.md)
