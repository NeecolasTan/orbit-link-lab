# Design and engineering notes

## Project comparison

The following review covers the capabilities advertised by each project's README. It is not a performance benchmark.

| Personal GitHub project | Strength | Gap for this experiment |
| --- | --- | --- |
| [Satellite.js](https://github.com/shashwatak/satellite-js) | SGP4/SDP4 from TLE or OMM, coordinate transforms, Doppler and eclipse utilities | Its documented library API leaves the configurable RF budget, experiment UI and native Rust execution to the integrator. |
| [Orb.js](https://github.com/lizard-isana/orb.js) | Dependency-free JavaScript astronomy with Keplerian motion, SGP4, observer coordinates and event searches | Its broad astronomy interfaces leave the received spectrum, pass playback and cross-target CSV validation to the application. |

Both are better candidates for tracking catalog objects. OrbitLab starts from synthetic circular orbits so learners can vary one parameter and compare deterministic results. Its distinguishing experiment connects motion to a complete receive budget, signal density and a native reference run.

## Boundaries

Rust provides explicit units and one compiled numerical implementation. Its costs are a second build toolchain, a Wasm asset and a memory boundary. The small scalar API avoids a binding generator. The single worker copies each 15-double return buffer immediately, before the next call overwrites it. Do not call this scratch-buffer interface concurrently in shared memory. Native callers use the safe array-returning sample function.

- src/lib.rs owns dynamics, geometry, RF and spectrum. src/main.rs streams CSV.
- src/worker.ts loads the Wasm file relative to the application URL supplied as the worker name. It computes up to 48 current states and 401 density samples, caching the two-hour pass on the UI side until parameters change.
- src/main.ts allows one request in flight and drops obsolete configuration versions. Playback requests are limited to 20 Hz. Long stalls cap elapsed wall time per update at 250 ms.
- src/globe.ts uses Three.js, an orthographic camera and locally rasterized land polygons. Instantaneous rings use position and inertial velocity in rotating axes. They are orbital planes, not future Earth-fixed tracks. src/plot.ts renders numerical series. Neither component propagates satellites.

## Model and units

Use a spherical Earth of radius 6371 km, gravitational parameter 398600.4418 km³/s² and sidereal period 86164.09 s. Elapsed time starts at a synthetic epoch. Up to three equally spaced ascending nodes start at −2.79 radians. Spacecraft are distributed evenly within each plane with an interplane phase offset. Argument of latitude starts at 0.78 radians for the first satellite and advances at √(μ/a³).

Rotate by inclination and node longitude, subtracting Earth rotation from the node. Subtract the rotating-frame station vector to obtain line of sight. Elevation is the arcsine of the unit line of sight dotted with station zenith. Project rotating-frame velocity on the line of sight for range rate. First-order Doppler is −f times range rate divided by light speed. CSV positions are Earth-fixed. The final velocity columns are inertial velocities expressed in those same axes.

For range d and wavelength λ in matching units, free-space loss is 20 log₁₀(4πd/λ) dB. Received dBm equals EIRP in dBW plus 30 plus receive gain minus path and atmospheric losses. Thermal noise is kTB at 290 K with a 3 dB receiver noise figure. Margin is SNR minus 10 dB. The visible flag tests only the elevation mask. Below it, CSV budget columns and the margin plot are hypothetical unobstructed values. The spectrum suppresses the carrier there.

The illustrative spectrum adds white noise density to a Gaussian with area equal to total signal power, standard deviation one fifth of bandwidth and center at Doppler offset. The display samples this continuous curve. Narrow peaks can be undersampled at high carriers. There is no waveform FFT, interference, actual weather, antenna pointing, refraction, terrain, drag, oblateness, eccentricity or orbit determination. Use for teaching only.

## Checks

| Check | Acceptance |
| --- | --- |
| 550 km orbit | Period within 2 s of 5730 s and radius within 10⁻⁸ km of 6921 km at 100 epochs |
| Equatorial overhead fixture | Elevation within 10⁻⁵ degrees of 90°, negligible Doppler, 2200 MHz loss within 0.1 dB of 154.1 dB |
| Antipodal station | Visibility flag cleared |
| Analytical Doppler | Within 0.001 Hz of centered range difference with ±0.01 s step |
| Default versus fade | Displayed starting margins +10.30 and −5.70 dB |
| Native/Wasm parity | All 721 SAT-01 CSV records agree within 10⁻⁶ absolute per field at default sampling |

Parity tests detect binding, unit and export regressions. They cannot detect an equation error shared by both builds. The geometric fixtures and finite-difference check exercise separate invariants.
