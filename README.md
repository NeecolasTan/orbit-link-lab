# OrbitLab

> [CAUTION]
> This is purely vibe oded slop from a single prompt. \
> I wanted to test the AI's capability on creating something from a single verbose prompt. \
> The original (slightly redacted) prompt is here: [docs/starting_prompt.md](docs/starting_prompt.md) 

Explore how a satellite pass changes range, Doppler, received spectrum and link margin. This static application runs a Rust engine in a Web Worker. The native CLI runs the same equations. There is no account, telemetry, tile service or application server.

![OrbitLab showing a pass over California, station diagnostics, elevation and received spectrum](docs/orbitlab.png)

The [eight-week learning workbooks](docs/learning/README.md) cover RF engineering, orbital mechanics and TypeScript globe rendering. Each track has its own setup, experiments and worked answers.

## First experiment

1. Start **LEO constellation** with SAT-01. The station is near San Francisco. Open the book beside Link diagnostics to inspect the budget.
2. Play at 10×. As the satellite approaches, Doppler is positive. Pause near peak elevation and switch the pass plot to Doppler. Click to seek or use arrow keys on the time slider. Look for the zero crossing.
3. Reset time and select **Rain fade**. The added 16 dB of loss takes the starting margin from +10.30 to −5.70 dB. The orbit stays the same. Try restoring service with receive gain.
4. Choose **Polar survey** and compare access for a high-latitude station. Change the elevation mask and watch when the simulated carrier disappears. The model follows a single selected satellite and station at a time.

Drag the globe, scroll to zoom and use the square camera button to reset. The charts use minutes and kHz offset from the carrier. Hover to inspect samples. **Environment** switches the pass grid between 1, 10 and 30 seconds. Coarse sampling can miss short events.

**Share** encodes the parameters, preset, tracked satellite, sample spacing and elapsed time in a URL fragment. It opens paused. Camera and display preferences stay local. Anyone with the link can see the station coordinates. **Export** produces either a reusable JSON scenario or a two-hour CSV for the selected spacecraft. Import accepts exported JSON. A full tabular alternative to the charts is available through CSV for the pass and the link budget dialog for instantaneous values.

## Run locally

Use Rust stable, Node 22.12+ and npm on Linux or macOS.

```sh
rustup target add wasm32-unknown-unknown
npm ci
npm run dev
```

Rebuild after Rust changes with `npm run wasm` and reload. For a static deployment use `npm run build` and serve the contents of `dist/` over HTTP(S). Relative asset paths support GitHub project subdirectories. WebGL 2 is required for the globe.

## Headless mode

```sh
cargo test --locked
cargo run --release > constellation.csv
cargo run --release -- 550 53 12 37.77 -122.42 2200 12 18 100 18 5 > fade.csv
```

Supply all eleven numbers in this order, also used by the JSON `p` array. Use the slider ranges. Without arguments the CLI uses the first preset. It writes all satellites every ten seconds through 7200 s inclusive. CSV IDs start at 1. JSON satellite and preset indices start at 0.

| Argument | Units |
| --- | --- |
| Circular altitude | km |
| Inclination | degrees |
| Spacecraft count | 1–48 |
| Station latitude, longitude | degrees north, east |
| Carrier | MHz |
| EIRP | dBW |
| Receive gain | dBi |
| Bandwidth | kHz |
| Fixed atmospheric attenuation | dB |
| Elevation mask | degrees |

## Validation and deployment

See [design decisions, comparisons and numerical checks](docs/engineering.md). Run `npm run build`, then `npx vite preview --port 4173`. In another terminal run `npm run smoke` with Chromium installed or set `CHROME_PATH` to the Chrome executable. The test loads the built site, exercises playback, sharing and file transfers, compares browser and CLI output and checks a 375 px viewport.

For a public repository select **Settings → Pages → Source → GitHub Actions**. Run **Validate and deploy OrbitLab** on the default branch. Pushes to main or master rerun validation. Only the default branch deploys. Pull requests run validation without deployment credentials.

Map geometry comes from [Natural Earth](https://www.naturalearthdata.com/) via [world-atlas](https://github.com/topojson/world-atlas). Graphics use Three.js and Lucide icons.
