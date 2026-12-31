# From a CSV row to a pixel

## Input contract

Save this as `demo.csv`. The exercise format uses Earth-fixed kilometers and elapsed seconds. It deliberately contains only a few points for debugging.

```csv
time_s,id,x_km,y_km,z_km
0,A,6771,0,0
0,B,6921,0,0
30,A,0,6771,0
30,B,0,0,6921
60,A,-6771,0,0
60,B,-6921,0,0
90,A,0,-6771,0
90,B,0,0,-6921
120,A,6771,0,0
120,B,6921,0,0
```

Use simple unquoted fields with a single header. Ignore trailing empty lines. Require a nonempty ID, finite numbers, nonzero position and strictly increasing time per ID. Require at least two samples per ID. Keep values in kilometers until rendering. These teaching files use a different header and frame from spacecraft_sim’s inertial meter telemetry.

## Dense synthetic data

For t = 0 through 120 seconds set θ = 2πt/120. Generate A = 6771[cos θ, sin θ, 0] and B = 6921[cos θ, 0, sin θ] in kilometers. The period is chosen for fast playback. Use 1 s spacing for normal animation. Compare against the CSV at multiples of 30 seconds.

## Scene mapping

- **Position** — Convert (x,y,z) to (x,z,−y)/6371. Earth has radius one. Scale distances once.
- **Station** — For latitude φ and longitude λ in radians, use (cos φ cos λ, sin φ, −cos φ sin λ). Test latitude 0°, longitude −90°.
- **Label** — Project a clone of the scene point with the camera. Map normalized (u,v) to CSS pixels ((u+1)width/2, (1−v)height/2). Canvas Y increases downward.

## Data flow

```mermaid
flowchart LR
  File[CSV input] --> Parser[Validated samples]
  Worker[Synthetic path worker] --> Parser
  Parser --> State[Dataset, selection and time]
  Controls[Playback controls] --> State
  State --> Sample[Interpolated sample]
  Sample --> Globe[Three.js marker]
  Sample --> Readout[Readout and chart cursor]
```

Build path geometry when the dataset changes. Update marker positions when time changes. Move the camera independently. The [OrbitLab worker](../../../src/worker.ts) uses compiled Rust for the numbers. Your synthetic worker exercises the same message flow with local math.

[Track index](README.md)
