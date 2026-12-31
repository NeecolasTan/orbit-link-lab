# TypeScript globe · 2–3 hours per week

Build a standalone viewer in a fresh directory with Node 22.12+, npm and a WebGL 2 browser. Use the synthetic [telemetry fixture](ARCHITECTURE.md). No Rust build or orbit calculations are required.

```sh
npm create vite@7 globe-lab -- --template vanilla-ts
cd globe-lab
npm install
npm install three@0.188.0
npm install -D @types/three@0.188.0
npm run dev
```

Open the URL Vite prints. Replace the template demo in your own project as you work. Spend the first 30 minutes tracing the linked OrbitLab functions and the rest building one feature at a time.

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
