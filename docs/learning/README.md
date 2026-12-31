# Eight weeks of satellite engineering

Pick any column. Each track starts with its own inputs and ends in a working project you build. If you have five hours a week, start with RF alone. All three take about 8–11 hours a week.

| Week | [RF · 4–5 h](rf/README.md) | [Orbits · 2–3 h](orbits/README.md) | [Frontend · 2–3 h](frontend/README.md) |
|---|---|---|---|
| 1 | [Power and decibels](rf/week-01.md) | [Gravity and circular motion](orbits/week-01.md) | [Typed telemetry](frontend/week-01.md) |
| 2 | [Antennas and pointing](rf/week-02.md) | [Numerical integration](orbits/week-02.md) | [From localhost to the DOM](frontend/week-02.md) |
| 3 | [Free-space link budget](rf/week-03.md) | [Orbital elements](orbits/week-03.md) | [A globe in Three.js](frontend/week-03.md) |
| 4 | [Noise and receiver sensitivity](rf/week-04.md) | [Rotating coordinates](orbits/week-04.md) | [Map coordinates into 3D](frontend/week-04.md) |
| 5 | [Weather and availability](rf/week-05.md) | [Ground tracks and station access](orbits/week-05.md) | [Paths and markers](frontend/week-05.md) |
| 6 | [Doppler and sampled signals](rf/week-06.md) | [J2 and atmospheric drag](orbits/week-06.md) | [Playback and interpolation](frontend/week-06.md) |
| 7 | [Modulation and bit errors](rf/week-07.md) | [Impulsive maneuvers](orbits/week-07.md) | [Workers and WebAssembly](frontend/week-07.md) |
| 8 | [Build a link simulator](rf/week-08.md) | [Validate a propagator](orbits/week-08.md) | [Ship a telemetry viewer](frontend/week-08.md) |

## How to study

Open the column heading for setup. Each week, write a prediction before running the experiment. Keep a lab log with inputs, units, predicted result, observed result and an explanation of the difference. Use the debugger before opening the worked answer. Finish by changing one input and explaining the result without looking at the code.

Every lesson includes a runnable solution. Start with the [RF scripts](rf/README.md#run-the-solutions), [orbit experiments](orbits/README.md#run-the-solutions) or [interactive globe](frontend/README.md#run-the-solutions). Use [OrbitLab's code guide](../code-guide.md) to navigate the original app and [engineering notes](../engineering.md) to check its assumptions.

## Finish line

- **RF** — Explain a failed link from the loss and noise terms, then demonstrate the smallest change that restores your chosen margin.
- **Orbits** — Separate numerical error from physical changes in a trajectory.
- **Frontend** — Trace one telemetry sample from a CSV row to its pixel on a moving globe.
