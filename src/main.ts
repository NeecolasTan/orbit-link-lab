import {
  createIcons,
  Orbit,
  Globe,
  Upload,
  Download,
  Link2,
  SlidersHorizontal,
  RotateCcw,
  Radio,
  Scan,
  Activity,
  AudioLines,
  BookOpen,
  Layers,
  Play,
  Pause,
} from "lucide";
import { globe } from "./globe";
import { plot } from "./plot";
const $ = (id: string) => document.getElementById(id)!;
const input = (id: string) => $(id) as HTMLInputElement;
const canvas = (id: string) => $(id) as HTMLCanvasElement;
const icons = () =>
  createIcons({
    icons: {
      Orbit,
      Globe,
      Upload,
      Download,
      Link2,
      SlidersHorizontal,
      RotateCcw,
      Radio,
      Scan,
      Activity,
      AudioLines,
      BookOpen,
      Layers,
      Play,
      Pause,
    },
  });
const dialog = document.querySelector("dialog")!,
  article = document.querySelector("article")!;
function show(html: string) {
  article.innerHTML = html;
  dialog.showModal();
}
$("close").onclick = () => dialog.close();
const configs = [
  ["LEO constellation", [550, 53, 12, 37.77, -122.42, 2200, 12, 18, 100, 2, 5]],
  ["Rain fade", [550, 53, 12, 37.77, -122.42, 2200, 12, 18, 100, 18, 5]],
  ["Polar survey", [850, 90, 24, 65, -160, 437, 6, 12, 25, 1, 10]],
] as const;
const defs: [string, string, number, number, number][] = [
  ["Orbital altitude", "km", 200, 3500, 10],
  ["Inclination", "°", 0, 98, 1],
  ["Satellite count", "", 1, 48, 1],
  ["Latitude", "°", -90, 90, 0.01],
  ["Longitude", "°", -180, 180, 0.01],
  ["Carrier frequency", "MHz", 100, 30000, 1],
  ["Transmit EIRP", "dBW", -10, 60, 1],
  ["Receive gain", "dBi", 0, 50, 1],
  ["Bandwidth", "kHz", 1, 1000, 1],
  ["Atmospheric loss", "dB", 0, 40, 0.5],
  ["Elevation mask", "°", 0, 60, 1],
];
let p: number[] = [...configs[0][1]],
  id = 0,
  t = 0,
  step = 10,
  playing = false,
  version = 0,
  busy = false,
  refresh = true,
  dirty = true,
  tab = 0;
const worker = new Worker(new URL("./worker.ts", import.meta.url), {
  type: "module",
  name: new URL("orbit.wasm", location.href).href,
});
worker.onerror = () =>
  show(
    "Unable to start simulation worker. Reload the page or check the build.",
  );
let view: ReturnType<typeof globe> | undefined;
try {
  view = globe($("space"));
} catch (err) {
  console.error(err);
  $("space").textContent =
    "Enable WebGL 2 for the Earth view. Diagnostics remain available.";
}
$("home").onclick = () => view?.home();
$("plus").onclick = () => view?.zoom(1.2);
$("minus").onclick = () => view?.zoom(1 / 1.2);
function options(name: string, items: (string | number)[], index = 0) {
  $(name).innerHTML = items
    .map(
      (v, i) =>
        '<option value="' +
        i +
        '" ' +
        (i === index ? "selected" : "") +
        ">" +
        v +
        "</option>",
    )
    .join("");
}
options(
  "preset",
  configs.map((c) => c[0]),
);
const speeds = [1, 10, 30, 60, 120, 600];
options(
  "speed",
  speeds.map((s) => s + "×"),
  1,
);
function invalidate() {
  version++;
  refresh = dirty = true;
}
function satList() {
  id = Math.min(p[2] - 1, id);
  options(
    "sat",
    Array.from(
      { length: p[2] },
      (_, i) => "SAT-" + String(i + 1).padStart(2, "0"),
    ),
    id,
  );
}
$("sat").onchange = () => {
  id = +input("sat").value;
  invalidate();
};
function fill(el: HTMLInputElement) {
  el.style.setProperty(
    "--fill",
    (100 * (+el.value - +el.min)) / (+el.max - +el.min) + "%",
  );
}
function fields() {
  const nav = document.querySelector("nav")!;
  nav.innerHTML = ["Orbit", "Station", "RF", "Environment"]
    .map(
      (s, i) =>
        '<button class="' +
        (tab === i ? "active" : "") +
        '">' +
        s +
        "</button>",
    )
    .join("");
  nav.querySelectorAll("button").forEach(
    (b, i) =>
      (b.onclick = () => {
        tab = i;
        fields();
      }),
  );
  const box = $("fields");
  box.innerHTML = "";
  for (const j of [[2, 0, 1], [3, 4, 10], [5, 6, 7, 8], [9]][tab]) {
    const [label, unit, min, max, delta] = defs[j],
      el = document.createElement("div");
    el.innerHTML =
      '<label for="f' +
      j +
      '">' +
      label +
      '<output></output></label><input type="range" id="f' +
      j +
      '" min="' +
      min +
      '" max="' +
      max +
      '" step="' +
      delta +
      '" value="' +
      p[j] +
      '">';
    box.append(el);
    const slider = input("f" + j);
    function update() {
      fill(slider);
      el.querySelector("output")!.value = p[j] + " " + unit;
    }
    slider.oninput = () => {
      p[j] = +slider.value;
      update();
      if (j === 2) satList();
      invalidate();
    };
    update();
  }
  if (tab === 3) {
    box.insertAdjacentHTML(
      "beforeend",
      '<label>Pass sampling<select id="step"></select></label><small>Increase loss to model a fixed rain fade. Compare margin against the 10 dB SNR requirement.</small>',
    );
    options(
      "step",
      ["Fine · 1 s", "Standard · 10 s", "Fast · 30 s"],
      [1, 10, 30].indexOf(step),
    );
    $("step").onchange = () => {
      step = [1, 10, 30][+input("step").value];
      invalidate();
    };
  }
}
function play(value: boolean) {
  playing = value;
  $("play").innerHTML =
    '<i data-lucide="' + (playing ? "pause" : "play") + '"></i>';
  $("play").setAttribute("aria-label", playing ? "Pause" : "Play");
  icons();
}
function seek(value: number) {
  t = value;
  dirty = true;
  input("time").value = String(t);
  fill(input("time"));
  $("clock").textContent = new Date(t * 1000).toISOString().slice(11, 19);
}
$("play").onclick = () => play(!playing);
$("reset").onclick = () => {
  play(false);
  seek(0);
};
$("time").oninput = () => seek(+input("time").value);
$("pass").onclick = (e) =>
  seek(
    Math.round(
      7200 *
        Math.min(
          1,
          Math.max(0, (e.offsetX - 54) / ($("pass").clientWidth - 78)),
        ),
    ),
  );
function load(s: any) {
  if (
    s.v !== 1 ||
    !Array.isArray(s.p) ||
    s.p.length !== defs.length ||
    defs.some(
      ([, , min, max, d], i) =>
        !Number.isFinite(s.p[i]) ||
        s.p[i] < min ||
        s.p[i] > max ||
        Math.abs(s.p[i] / d - Math.round(s.p[i] / d)) > 1e-6,
    ) ||
    !Number.isInteger(s.id) ||
    s.id < 0 ||
    s.id >= s.p[2] ||
    ![1, 10, 30].includes(s.step) ||
    !Number.isFinite(s.t) ||
    s.t < 0 ||
    s.t > 7200 ||
    !configs[s.preset] ||
    !Number.isInteger(s.preset)
  )
    throw Error();
  p = [...s.p];
  id = s.id;
  step = s.step;
  input("preset").value = String(s.preset);
  play(false);
  seek(s.t);
  satList();
  fields();
  invalidate();
}
function preset() {
  const preset = +input("preset").value;
  load({ v: 1, p: configs[preset][1], id: 0, t: 0, step: 10, preset });
}
$("preset").onchange = preset;
$("defaults").onclick = preset;
preset();
function config() {
  return JSON.stringify({
    v: 1,
    p,
    id,
    t,
    step,
    preset: +input("preset").value,
  });
}
function read(raw: string) {
  try {
    load(JSON.parse(raw));
  } catch {
    show(
      "Invalid scenario. Use a version 1 OrbitLab JSON export with parameters inside the slider ranges.",
    );
  }
}
if (location.hash)
  try {
    read(decodeURIComponent(location.hash.slice(1)));
  } catch {
    show("Invalid share link");
  }
$("import").onclick = () => input("file").click();
$("file").onchange = async () => {
  const f = input("file").files?.[0];
  if (f) read(await f.text());
  input("file").value = "";
};
$("share").onclick = async () => {
  const url = location.href.split("#")[0] + "#" + encodeURIComponent(config());
  show(
    '<h2>Share scenario</h2><p>Open this link to reproduce the current configuration and time.</p><input aria-label="Scenario URL" id="url" readonly><button id="copy">Copy link</button>',
  );
  input("url").value = url;
  input("url").select();
  $("copy").onclick = async () => {
    try {
      await navigator.clipboard.writeText(url);
      $("copy").textContent = "Copied";
    } catch {
      input("url").select();
    }
  };
};
let historyRows: number[][] = [];
function save(ext: string, content: string) {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([content]));
  a.download = "orbitlab." + ext;
  a.click();
  setTimeout(() => URL.revokeObjectURL(a.href), 1000);
  dialog.close();
}
$("export").onclick = () => {
  show(
    '<h2>Export</h2><button id="json">Scenario JSON</button><button id="csv">Tracked satellite · 2 h CSV</button>',
  );
  $("json").onclick = () => save("json", config());
  $("csv").onclick = () => {
    if (refresh) return show("Updating the pass. Please retry shortly.");
    save(
      "csv",
      "time_s,satellite,x_km,y_km,z_km,range_km,elevation_deg,doppler_hz,power_dbm,snr_db,margin_db,visible,loss_db,noise_dbm,inertial_vx_kms,inertial_vy_kms,inertial_vz_kms\n" +
        historyRows
          .map(([time, ...r]) => [time, id + 1, ...r].join(","))
          .join("\n"),
    );
  };
};
$("guide").onclick = () =>
  show(`<h2>OrbitLab field guide</h2><p>Drag Earth to rotate, scroll to zoom or use the camera buttons. Choose a satellite in Link diagnostics. Press Play or use the timeline arrow keys. Click a pass plot to seek. Hover for values or export CSV for a table.</p>
<h3>Try a pass</h3>Start LEO constellation at 10×. Watch the Doppler shift change sign at closest approach. Switch to Rain fade and compare the margin at the same time. A 16 dB increase in loss costs 16 dB of margin.
<h3>Read the link</h3>Green indicates a visible link with SNR ≥ 10 dB. Below the station mask, geometry and hypothetical free-space margin remain available in CSV. The Gaussian spectrum shows only noise then. Horizontal axes use minutes and kHz offset. Spectrum units are dBm/Hz.
<h3>Model limits</h3>Circular two-body motion, spherical rotating Earth, one station, fixed atmospheric loss, 290 K noise and 3 dB noise figure. Synthetic orbits for learning, unsuitable for operational tracking. Under Environment, choose finer sampling to study short passes.`);
let latest: any;
function charts() {
  if (!latest || !historyRows.length) return;
  const idx = +input("metric").value;
  plot(
    canvas("pass"),
    historyRows,
    idx,
    ["", "", "", "", "km", "°", "Hz", "", "", "dB"][idx],
    "#51e4c0",
    latest.t,
  );
  plot(canvas("spec"), latest.spectrum, 1, "dBm/Hz", "#8faaff");
}
$("metric").onchange = charts;
window.addEventListener("resize", charts);
worker.onmessage = ({ data }) => {
  busy = false;
  if (data.version !== version) return;
  latest = data;
  if (data.history) {
    historyRows = data.history;
    refresh = false;
  }
  const s = data.rows[id],
    ok = s[9] && s[8] >= 0;
  $("status").className = ok ? "" : "off";
  $("status").textContent =
    "●  " + (ok ? "Link active" : s[9] ? "Low SNR" : "Below mask");
  $("metrics").innerHTML = [
    ["Slant range", s[3].toFixed(1) + " km"],
    ["Elevation", s[4].toFixed(1) + "°"],
    ["Doppler shift", (s[5] / 1000).toFixed(2) + " kHz"],
    ["Link margin", s[9] ? s[8].toFixed(2) + " dB" : "—"],
  ]
    .map(([a, b]) => "<div><small>" + a + "</small><b>" + b + "</b></div>")
    .join("");
  $("freq").textContent = p[5] + " MHz · dBm/Hz";
  view?.update(data.rows, p, id);
  charts();
};
let last = performance.now();
function frame(now: number) {
  if (now - last >= 50) {
    if (playing)
      seek(
        (t +
          (Math.min(250, now - last) / 1000) * speeds[+input("speed").value]) %
          7200,
      );
    last = now;
    if (!busy && dirty) {
      busy = true;
      dirty = false;
      worker.postMessage({ t, p, id, step, refresh, version });
    }
  }
  requestAnimationFrame(frame);
}
requestAnimationFrame(frame);
$("details").onclick = () => {
  if (!latest || refresh) return;
  play(false);
  const s = latest.rows[id];
  show(
    "<h2>Link budget at " +
      $("clock").textContent +
      "</h2><p>" +
      (s[9]
        ? "Above the station mask."
        : "Below mask. These theoretical values ignore Earth blockage.") +
      "</p><dl>" +
      [
        ["Orbit period", latest.period / 60, "min"],
        ["EIRP", p[6], "dBW"],
        ["Free-space loss", s[10], "dB"],
        ["Atmospheric loss", p[9], "dB"],
        ["Receive gain", p[7], "dBi"],
        ["Received power", s[6], "dBm"],
        ["Noise power", s[11], "dBm"],
        ["SNR", s[7], "dB"],
        ["Margin over 10 dB", s[8], "dB"],
      ]
        .map(
          ([name, value, unit]) =>
            "<dt>" +
            name +
            "</dt><dd>" +
            Number(value).toFixed(2) +
            " " +
            unit +
            "</dd>",
        )
        .join("") +
      "</dl>",
  );
};
