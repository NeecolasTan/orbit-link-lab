# Week 1 · Typed telemetry

Represent a satellite observation and catch bad inputs before rendering.

**Read** — [main.ts](../../../src/main.ts) — inspect `worker.onmessage` and the values in `s[3]` and `s[5]`.

## Model and worked example

TypeScript checks the shape of values while you develop. The browser executes the resulting JavaScript. A tuple such as `type XYZ = [number, number, number]` fixes the number of coordinates. A named object makes units visible. For [6771,0,0] km, Math.hypot(...position) − 6371 gives 400 km altitude.

## Predict

Will a TypeScript annotation reject a CSV field containing the text “unknown” at runtime?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/telemetry.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 1 or append `?week=1` to its URL.

### Walk through the code

1. Define `type Sample = { timeS: number; id: string; positionKm: XYZ }`. Create two entries from the [fixture](ARCHITECTURE.md). Use map to compute altitude and filter by satellite ID.
2. Remove a coordinate and run `npx tsc --noEmit`. Restore it. Write a parser that checks for missing fields, blanks and nonfinite numbers.
3. Print valid samples with `console.table` and report the row number for malformed input.

**Debug** — Break immediately after splitting the CSV row. Inspect the type before and after conversion. Number("") evaluates to zero.

**Pass when** the compiler catches a short tuple and the parser rejects blank and nonnumeric coordinates.

[Check your reasoning](answers.md#week-1) · [Track index](README.md) · [Next week](week-02.md)
