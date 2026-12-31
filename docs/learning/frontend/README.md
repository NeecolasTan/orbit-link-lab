# TypeScript globe · 2–3 hours per week

One [standalone Vite project](../../../frontend_lab/) contains all eight worked examples. It includes a [sample CSV](../../../frontend_lab/public/demo.csv), synthetic paths and a locally rendered world atlas.

## Run the solutions

Use Node 22.12+, npm and a WebGL 2 browser. From the repository root run

```sh
cd frontend_lab
npm ci
npm run dev
```

Open the URL Vite prints. The default is the finished viewer. Use the lesson selector to move between examples or add `?week=1` for the parser. Each lesson links to its main implementation. The [entry point](../../../frontend_lab/src/main.ts) connects the controls to the [data model](../../../frontend_lab/src/telemetry.ts) and [renderer](../../../frontend_lab/src/globe.ts).

Use the synthetic demo for smooth motion. The sample CSV deliberately spans 90° per interval, so linear interpolation can put the marker inside Earth between observations. Seek to 0, 30, 60, 90 or 120 seconds to inspect exact samples. Week 7 uses browser WebAssembly memory to demonstrate overwriting a shared buffer with synthetic values. OrbitLab's Rust worker is the comparison implementation.

Run `npm test` from this folder to build and check all eight lessons in a temporary local preview. The [browser checks](../../../frontend_lab/verify.mjs) find common Linux Chrome and Chromium paths. Set `CHROME_PATH` to your browser executable for other locations.

## Sessions

1. [Typed telemetry](week-01.md)
2. [From localhost to the DOM](week-02.md)
3. [A globe in Three.js](week-03.md)
4. [Map coordinates into 3D](week-04.md)
5. [Paths and markers](week-05.md)
6. [Playback and interpolation](week-06.md)
7. [Workers and WebAssembly](week-07.md)
8. [Ship a telemetry viewer](week-08.md)

[Architecture and fixture](ARCHITECTURE.md) · [Verification](VERIFICATION.md) · [Answers](answers.md)
