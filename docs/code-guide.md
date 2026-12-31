# OrbitLab code guide

Start in [src/main.ts](../src/main.ts) to follow a control change, or jump to [src/lib.rs](../src/lib.rs) to see the equations. The browser handles the interface and runs the Rust simulator locally through WebAssembly.

## How localhost works

With Node 22.12+, npm, and Rust stable installed, run these commands from the repository root and open the local URL Vite prints.

```sh
rustup target add wasm32-unknown-unknown
npm ci
npm run dev
```

[package.json](../package.json) defines the build steps. The dev script compiles the Rust library to WebAssembly, copies it to `public/orbit.wasm`, then starts Vite. [index.html](../index.html) loads the TypeScript entry point. Vite converts TypeScript to JavaScript as the browser requests it. After Rust edits, run `npm run wasm` and reload the page. For production, `npm run build` rebuilds WebAssembly, checks TypeScript, and bundles the site into `dist/`.

## Follow one frame

1. [main.ts](../src/main.ts) reads the controls and sends the simulation time, settings, and selected satellite to a background worker. Start with `frame()`.
2. [worker.ts](../src/worker.ts) loads WebAssembly once and calls Rust’s `run()` for each satellite. It reads 15 numbers per satellite from WebAssembly memory. On refresh it also samples two hours of the selected satellite’s pass.
3. The worker sends results back to the interface. [globe.ts](../src/globe.ts) draws the Three.js scene and [plot.ts](../src/plot.ts) draws the charts.

## How the orbit drives the radio link

In [lib.rs](../src/lib.rs), `sample()` places satellites in up to three circular orbital planes. Altitude sets orbital speed, inclination tilts the planes, and elapsed time advances each satellite while Earth rotates underneath. The model uses a spherical Earth. It calculates distance to the ground station (range) and angle above the local horizon (elevation). The elevation mask sets the visibility cutoff.

The radio-frequency (RF) calculations use those results:

- **Doppler** depends on how quickly range changes. An approaching satellite shifts the carrier higher, and a receding one shifts it lower.
- **Received power** starts with effective isotropic radiated power (EIRP), converts dBW to dBm, adds receiver gain, then subtracts free-space path loss and extra losses such as rain fade. Greater distance or higher carrier frequency increases path loss.
- **Link margin** equals received power minus noise power minus the required 10 dB signal-to-noise ratio. The model assumes 290 K and a 3 dB noise figure. Increasing bandwidth raises noise and reduces margin.
- **Spectrum** comes from 401 calls to Rust’s `spectrum()` across frequency offsets around the carrier. The worker supplies Doppler, bandwidth, power, noise, and visibility.

Try **Rain fade** at the same time and satellite. The extra 16 dB of loss lowers margin by 16 dB while range and Doppler stay fixed.

[main.rs](../src/main.rs) runs the same equations from the command line. See the [README](../README.md) for CSV examples and [engineering notes](engineering.md) for model details.
