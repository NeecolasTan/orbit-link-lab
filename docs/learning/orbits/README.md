# Orbital mechanics · 2–3 hours per week

Use the [spacecraft_sim setup](https://github.com/NeecolasTan/spacecraft_sim/blob/master/README.md) with Rust and Python. Run the following in that repository after activating its Python environment. Use a scratch directory for your experiments.

```bash
lab=$(mktemp -d)
cp configs/orbit.toml "$lab/run.toml"
cargo run --quiet --locked -- --config "$lab/run.toml" > "$lab/run.csv"
python3 scripts/analyze_orbit.py "$lab/run.csv"
```

Edit the copy, rerun the last two commands and keep named copies of results before the next case. The baseline uses 5550 s, 10 s steps, position [6771000, 0, 0] m and velocity [0, 7672.598648385013, 0] m/s in inertial axes. The analyzer’s circular reference assumes a +X start toward +Y. Use your own comparison for other geometries. Extend the analysis in scratch Python scripts, keeping Rust as the two-body reference.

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
