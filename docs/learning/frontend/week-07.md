# Week 7 · Workers and WebAssembly

Move computation off the UI thread and understand OrbitLab’s Rust boundary.

**Read** — [worker.ts](../../../src/worker.ts) and [main.ts](../../../src/main.ts) — trace `version`, `busy` and `refresh`.

## Model and worked example

A worker has its own execution context and receives messages. If a user selects B while a result for A is being calculated, the old reply must be discarded. Tag requests and replies with a generation number. WebAssembly exports can expose both functions and linear memory.

## Predict

What happens if a second Rust call overwrites a buffer before the first result has been copied?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/worker.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 7 or append `?week=7` to its URL.

### Walk through the code

1. Move synthetic path generation into a module worker created with `new Worker(new URL("./worker.ts", import.meta.url), { type: "module" })`. Send a version, ID and spacing. Return typed samples.
2. Delay one reply by 300 ms with setTimeout to force stale data. Ignore earlier versions and display worker errors.
3. Run this standalone browser console example to model Rust’s reused memory. Predict both outputs first.

```js
const memory = new WebAssembly.Memory({ initial: 1 });
const view = new Float64Array(memory.buffer, 0, 15);
view[0] = 6771;
const snapshot = Array.from(view);
view[0] = 6921;
console.log(view[0], snapshot[0]);
```

Find the corresponding copy around `w.run()` in OrbitLab.

**Debug** — Use the worker context in developer tools. Trace the version at send and receive. Check that errors and discarded replies release any busy flag.

**Pass when** rapid selections leave the latest result on screen and you can explain why OrbitLab copies 15 values immediately.

[Check your reasoning](answers.md#week-7) · [Track index](README.md) · [Next week](week-08.md)
