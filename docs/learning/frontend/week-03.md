# Week 3 · A globe in Three.js

Create a scene with camera controls, a texture and responsive sizing.

**Read** — [globe.ts](../../../src/globe.ts) — follow `surface()`, `globe()` and `home()`.

## Model and worked example

A mesh pairs geometry with a material. An orthographic camera makes projected size independent of distance. With visible height 3 world units, a unit sphere spans two thirds of the canvas height. At aspect ratio 2, the horizontal limits are −3 and +3.

## Predict

Why might a spherical Earth appear oval after resizing the browser?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/globe.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 3 or append `?week=3` to its URL.

### Walk through the code

1. Create a scene, WebGLRenderer and OrthographicCamera. Place the camera at (0,0,5), looking at the origin. Add a unit SphereGeometry with MeshBasicMaterial.
2. Draw a latitude-longitude grid on a 1024 × 512 canvas and use CanvasTexture as the material map. Use different colors for equator and prime meridian.
3. Add OrbitControls from `three/addons/controls/OrbitControls.js`. Implement reset and a ResizeObserver. Update camera bounds and projection as well as renderer dimensions. Fit the shorter dimension to three world units.

**Debug** — Inspect host width and height, camera bounds and near/far clipping. An empty host needs an explicit CSS height.

**Pass when** the sphere stays circular in portrait and landscape, rotation works and reset restores the original view.

[Check your reasoning](answers.md#week-3) · [Track index](README.md) · [Next week](week-04.md)
