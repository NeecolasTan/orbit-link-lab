# Week 8 · Ship a telemetry viewer

Integrate CSV import, navigation, rendering and plots into a standalone browser project.

**Read** — [plot.ts](../../../src/plot.ts), [main.ts](../../../src/main.ts) and the [acceptance checklist](VERIFICATION.md).

## Model and worked example

Use one source of truth for selected ID and elapsed time. At t = 30 s the fixture puts A at (0,6771,0) km, which appears at (0,0,−1.06278). The chart, readout and marker should use that same sample.

## Predict

What should happen to the current view if the last row of an imported file is malformed?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/main.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 8 or append `?week=8` to its URL.

### Walk through the code

1. Add a file input. Read with File.text(), parse the entire candidate and validate before replacing the active dataset. Keep the synthetic demo available.
2. Connect station markers, selected path, camera reset, play, pause, speed, seek and altitude chart. Display units and row-specific import errors. Reuse geometries during playback.
3. Complete [Verification](VERIFICATION.md). Build and preview the production bundle. Capture one screenshot and trace one row from file to marker in your own words.

**Debug** — Use the browser performance and memory tools during repeated imports. Inspect renderer.info.memory.geometries after each replacement.

**Pass when** a fresh production preview passes each fixture, interaction and recovery test.

[Check your reasoning](answers.md#week-8) · [Track index](README.md) · [Final checks](VERIFICATION.md)
