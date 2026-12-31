# Week 4 · Map coordinates into 3D

Explain every axis conversion between physical coordinates and screen space.

**Read** — [globe.ts](../../../src/globe.ts) — compare `point()`, `pos()` and `marker()`.

## Model and worked example

Map Earth-fixed (x,y,z) km to scene (x,z,−y)/6371. North becomes scene +Y. A station at 0° latitude, 90° east has physical unit vector (0,1,0) and scene coordinates (0,0,−1). A unit quaternion representing a quarter-turn about +Y maps +X to −Z.

## Predict

With the camera at positive Z, which equatorial longitude is closest?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/globe.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 4 or append `?week=4` to its URL.

### Walk through the code

1. Implement the two coordinate conversions in [Architecture](ARCHITECTURE.md). Add station markers at the equator every 90° and at the poles.
2. Rotate a copy of +X using a Three.js Quaternion and compare with a Matrix4 rotation by the same angle.
3. Project a marker through the camera. Convert normalized device coordinates into CSS pixels. Hide a surface label on the far hemisphere using the sign of its normal dotted with the orthographic direction toward the camera.

**Debug** — Check degrees versus radians and verify the station vector has unit length. Clone vectors before mutating them.

**Pass when** the six cardinal markers match the grid after camera rotation and a 400 km satellite has radius approximately 1.06278.

[Check your reasoning](answers.md#week-4) · [Track index](README.md) · [Next week](week-05.md)
