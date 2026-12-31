# Week 2 · From localhost to the DOM

Trace a browser request and connect a control to application state.

**Read** — [package.json](../../../package.json), [index.html](../../../index.html) and [main.ts](../../../src/main.ts) — find `seek()` and `play()`.

## Model and worked example

Vite listens on a local HTTP port. The HTML module script requests the entry point, whose imports request more modules. A slider emits an input event with a string value. For example, converting "30" to 30 before adding 5 yields 35 seconds.

## Predict

Which work happens once on page load and which work repeats when the slider moves?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/main.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 2 or append `?week=2` to its URL.

### Walk through the code

1. Open Network in browser developer tools and reload. Find the HTML and main module responses. Compare the returned JavaScript with your TypeScript source.
2. Add a labeled range input (0–120 s), a time readout and a satellite selector. Keep time and ID in one state object. Update the DOM from a single render function.
3. Add a breakpoint in the input handler. Move the slider with arrow keys. Run `npm run build` and inspect the generated entry script in dist.

**Debug** — Watch the state before and after an event. Use valueAsNumber on the range element. Verify one change fires one handler.

**Pass when** the readout and selection agree after repeated edits and the production build succeeds.

[Check your reasoning](answers.md#week-2) · [Track index](README.md) · [Next week](week-03.md)
