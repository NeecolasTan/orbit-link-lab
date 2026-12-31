# Week 5 · Paths and markers

Draw several telemetry paths and distinguish a plane ring from a sampled trajectory.

**Read** — [globe.ts](../../../src/globe.ts) — follow `orbitGroup`, `cross()` and `setFromPoints()`.

## Model and worked example

Two vectors in an orbital plane give a normal through their cross product. For position +X and velocity +Y the normal is +Z in physical coordinates. Rotating a position around that axis preserves radius. Joining samples instead preserves the data’s actual shape.

## Predict

Could a circle constructed from a single position and velocity describe a complete eccentric trajectory?

## Experiment

**[Worked TypeScript solution](../../../frontend_lab/src/globe.ts)** · [Start the viewer](README.md#run-the-solutions) and select lesson 5 or append `?week=5` to its URL.

### Walk through the code

1. Generate both synthetic paths from [Architecture](ARCHITECTURE.md) at 1 s intervals. Convert to scene coordinates and construct a BufferGeometry for each path. Use Line and LineBasicMaterial.
2. Add separate markers, highlight the selected path and draw an optional surface trace from normalized copies of its points.
3. Change one synthetic radius by a periodic ±100 km. Compare the sampled path with a constant-radius ring. Dispose of replaced geometries and materials.

**Debug** — Inspect first and last points. Use LineLoop only for a complete closed cycle. Check for duplicated objects after changing selection.

**Pass when** two trajectories remain visible, the selected marker matches its path and the surface trace follows the unit sphere.

[Check your reasoning](answers.md#week-5) · [Track index](README.md) · [Next week](week-06.md)
