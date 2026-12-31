# Week 6 · Playback and interpolation

Synchronize a moving marker, slider and chart across different frame rates.

**Read** — [main.ts](../../../src/main.ts) — inspect `frame()` and `seek()`. Compare `draw()` in [globe.ts](../../../src/globe.ts).

## Model and worked example

Animation time is measured in milliseconds. Multiply elapsed seconds by playback speed. At 10× a 50 ms interval advances the simulation 0.5 s. Between samples t₀ and t₁ use weight u = (t−t₀)/(t₁−t₀) and interpolate position as (1−u)p₀ + up₁.

## Predict

If each frame adds the same distance, what happens on a 120 Hz display versus a 60 Hz display?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/main.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 6 or append `?week=6` to its URL.

### Walk through the code

1. Add play, pause, 1× and 10× controls using requestAnimationFrame timestamps. Use one simulation clock. Reset the wall-clock reference on resume.
2. Find bounding samples for each ID. Interpolate each component. Stop at the last sample. Seeking while paused must redraw immediately.
3. Plot altitude against time on a second canvas. Compare a 1 s path with the sparse fixture. Clamp long frame gaps to 250 ms as OrbitLab does.

**Debug** — Log wall time, elapsed seconds, simulation time and interpolation weight. At an exact endpoint return the stored position directly.

**Pass when** two seconds of uninterrupted 10× playback advance about 20 simulated seconds at either refresh rate.

[Check your reasoning](answers.md#week-6) · [Track index](README.md) · [Next week](week-07.md)
