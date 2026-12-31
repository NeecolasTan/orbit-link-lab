import { altitude, demo, parse, position, type Tracks } from "./telemetry";
import { globe } from "./globe";

const lessons = [
  "Typed telemetry",
  "Local dashboard",
  "Textured Earth",
  "Coordinate frames",
  "Satellite paths",
  "Playback",
  "Worker memory",
  "Telemetry viewer",
];
const param = Number(new URLSearchParams(location.search).get("week"));
const week = Number.isInteger(param) && param >= 1 && param <= 8 ? param : 8;
const el = (id: string) => document.getElementById(id)!;
const input = (id: string) => el(id) as HTMLInputElement;
const select = (id: string) => el(id) as HTMLSelectElement;
const show = (id: string, visible: boolean) => (el(id).hidden = !visible);
const chooser = select("week");
lessons.forEach((title, i) =>
  chooser.add(new Option(i + 1 + " · " + title, String(i + 1))),
);
chooser.value = String(week);
chooser.onchange = () => (location.search = "?week=" + chooser.value);
document.querySelector("h1")!.textContent = lessons[week - 1];
for (const [id, target] of [
  ["back", week - 1],
  ["next", week + 1],
] as const) {
  show(id, target >= 1 && target <= 8);
  el(id).setAttribute("href", "?week=" + target);
}
const hasData = week === 2 || week >= 5;
const animated = week >= 6;
show("data", week <= 2);
show("space", week >= 3);
show("selection", hasData);
show("readout", hasData);
show("timeline", hasData);
show("play", animated);
show("speed", animated);
show("chart", animated);
show("coordinates", week === 4);
show("paths", week >= 5);
show("variation", week === 5);
show("memory", week === 7);
show("imports", week === 8);
show("parsed", week <= 2);

const view = week >= 3 ? globe(el("stage"), week) : null;
el("reset").onclick = () => view?.reset();
if (week === 3 || week === 4)
  el("status").textContent =
    "Drag to rotate. Scroll to zoom. Reset camera to return to the Atlantic view.";
const sat = select("sat");
const seek = input("seek");
const speed = select("speed");
const graph = el("graph") as HTMLCanvasElement;
const ctx = graph.getContext("2d")!;
let tracks: Tracks = new Map();
let time = 0,
  playing = false,
  last = 0,
  version = 0;
let chartValues: number[] = [];
const selected = () => tracks.get(sat.value)!;

function status(message: string, error = false) {
  el("status").textContent = message;
  el("status").classList.toggle("error", error);
}

function pause() {
  playing = false;
  el("play").textContent = "Play";
}

function chart() {
  const w = graph.width,
    h = graph.height;
  const low = Math.min(...chartValues),
    high = Math.max(...chartValues);
  // Keep sub-kilometer chord interpolation errors in proportion on circular demos.
  const padding = Math.max(1, (100 - (high - low)) / 2);
  const min = Math.round(low - padding);
  const max = Math.round(high + padding);
  ctx.clearRect(0, 0, w, h);
  ctx.strokeStyle = "#70ebce";
  ctx.lineWidth = 3;
  ctx.beginPath();
  chartValues.forEach((value, i) =>
    ctx.lineTo(i, ((h - 40) * (max - value)) / (max - min)),
  );
  ctx.stroke();
  ctx.fillStyle = "#a2bbcc";
  ctx.font = "22px system-ui";
  ctx.fillText(min + " – " + max + " km", 6, h - 6);
  ctx.fillStyle = "#ffbe70";
  ctx.fillRect(
    ((time - Number(seek.min)) / (Number(seek.max) - Number(seek.min))) *
      (w - 3),
    0,
    3,
    h - 36,
  );
}

function render() {
  if (!tracks.size) return;
  const xyz = position(selected(), time);
  el("time").textContent = time.toFixed(2) + " s";
  el("height").textContent = altitude(xyz).toFixed(2);
  el("position").textContent = xyz.map((v) => Number(v.toFixed(2))).join(" / ");
  seek.value = String(time);
  if (animated) chart();
}

function changeTrack(reset = false) {
  const track = selected();
  const start = track[0].timeS,
    end = track[track.length - 1].timeS;
  seek.min = String(start);
  seek.max = String(end);
  time = reset ? start : Math.min(end, Math.max(start, time));
  chartValues = Array.from({ length: graph.width }, (_, i) =>
    altitude(position(track, start + ((end - start) * i) / (graph.width - 1))),
  );
  view?.replace(tracks, sat.value, input("trace").checked);
  render();
}

function load(next: Tracks, message: string, id = "") {
  pause();
  tracks = next;
  sat.replaceChildren(
    ...Array.from(next.keys(), (key) => new Option(key, key)),
  );
  if (next.has(id)) sat.value = id;
  changeTrack(true);
  status(message);
  if (week <= 2) {
    const rows = Array.from(next.values()).flat();
    console.table(rows);
    el("parsed").textContent = Array.from(
      next,
      ([key, samples]) =>
        key +
        " · " +
        samples.length +
        " samples · initial altitude " +
        altitude(samples[0].positionKm).toFixed(1) +
        " km",
    ).join("  /  ");
  }
}

// Week 7. A late reply must never replace a newer selection.
const worker =
  week === 7
    ? new Worker(new URL("./worker.ts", import.meta.url), { type: "module" })
    : null;
function request() {
  status("Generating " + sat.value + "…");
  worker!.postMessage({ version: ++version, id: sat.value });
}
if (worker) {
  worker.onerror = (event) => status(event.message, true);
  worker.onmessage = ({ data }) => {
    if (data.version !== version) return;
    load(
      data.tracks,
      "Received " + data.id + " · request " + data.version,
      data.id,
    );
    el("snapshot").textContent =
      "Copied X: " + data.saved + " km. Reused memory X: " + data.live + " km.";
  };
}
sat.onchange = () => {
  changeTrack();
  if (worker) request();
};
input("trace").onchange = () => changeTrack();
input("vary").onchange = () =>
  load(demo(input("vary").checked), "Synthetic paths", sat.value);
seek.oninput = () => {
  time = seek.valueAsNumber;
  render();
};
el("play").onclick = () => {
  if (playing) return pause();
  if (time >= Number(seek.max)) time = Number(seek.min);
  playing = true;
  last = performance.now();
  el("play").textContent = "Pause";
};

// Week 8. Commit only the latest successfully parsed file.
async function read(pending: Promise<string>, name: string) {
  const ticket = ++version;
  try {
    const text = await pending;
    if (ticket !== version) return;
    if (week <= 2) input("source").value = text;
    load(parse(text), name);
  } catch (error) {
    if (ticket === version) status(String(error), true);
  }
}
input("file").onchange = () => {
  const file = input("file").files?.[0];
  if (file) read(file.text(), file.name);
  input("file").value = "";
};
el("parse").onclick = () =>
  read(Promise.resolve(input("source").value), "Parsed telemetry");
function restore() {
  version++;
  load(demo(), "Synthetic demo · 1 s samples");
}
el("demo").onclick = restore;
if (week <= 2)
  read(
    fetch("./demo.csv").then((r) => r.text()),
    "demo.csv",
  );
if (week >= 5) restore();
if (worker) request();

// Week 6. Playback, chart and markers share one clock.
function frame(now: number) {
  if (playing) {
    const delta = Math.max(0, Math.min(250, now - last));
    last = now;
    time = Math.min(
      Number(seek.max),
      time + (delta / 1000) * Number(speed.value),
    );
    if (time >= Number(seek.max)) pause();
    render();
  }
  view?.draw(time);
  requestAnimationFrame(frame);
}
if (view) requestAnimationFrame(frame);
