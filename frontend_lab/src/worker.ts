import { demo } from "./telemetry";

// Week 7. A new calculation overwrites this 15-double scratch buffer.
const memory = new WebAssembly.Memory({ initial: 1 });
const view = new Float64Array(memory.buffer, 0, 15);
self.onmessage = ({ data: { version, id } }) => {
  const tracks = demo();
  view.set(tracks.get(id)![0].positionKm);
  const snapshot = Array.from(view);
  view.set(tracks.get(id === "A" ? "B" : "A")![0].positionKm);
  const result = { version, id, tracks, saved: snapshot[0], live: view[0] };
  // Make stale results easy to reproduce by selecting B immediately after A.
  setTimeout(() => self.postMessage(result), id === "A" ? 300 : 0);
};
