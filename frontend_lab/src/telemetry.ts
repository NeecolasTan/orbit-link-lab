// Weeks 1 and 2. Parse into a fresh map so an invalid file cannot partially replace the view.
export type XYZ = [number, number, number];
export type Sample = { timeS: number; id: string; positionKm: XYZ };
export type Tracks = Map<string, Sample[]>;
export const altitude = (p: XYZ) => Math.hypot(...p) - 6371;

export function parse(text: string): Tracks {
  const lines = text.trimEnd().split(/\r?\n/);
  if (lines[0].trim() !== "time_s,id,x_km,y_km,z_km")
    throw Error("Row 1: expected time_s,id,x_km,y_km,z_km");
  const tracks: Tracks = new Map();
  const first = new Map<string, number>();
  for (let i = 1; i < lines.length; i++) {
    const fields = lines[i].split(",").map((value) => value.trim());
    const [time, id, x, y, z] = fields;
    const positionKm: XYZ = [Number(x), Number(y), Number(z)];
    const timeS = Number(time);
    if (
      fields.length !== 5 ||
      fields.includes("") ||
      !Number.isFinite(timeS) ||
      !Number.isFinite(Math.hypot(...positionKm)) ||
      !Math.hypot(...positionKm)
    )
      throw Error(
        "Row " + (i + 1) + ": supply a time, ID and nonzero finite position",
      );
    const track = tracks.get(id) ?? [];
    if (!track.length) first.set(id, i + 1);
    if (track.length && timeS <= track[track.length - 1].timeS)
      throw Error("Row " + (i + 1) + ": time must increase for " + id);
    track.push({ timeS, id, positionKm });
    tracks.set(id, track);
  }
  if (!tracks.size) throw Error("Row 2: missing telemetry");
  for (const [id, track] of tracks)
    if (track.length < 2)
      throw Error("Row " + first.get(id) + ": need two samples for " + id);
  return tracks;
}

export function demo(vary = false): Tracks {
  const tracks: Tracks = new Map();
  for (const id of ["A", "B"]) {
    const samples: Sample[] = [];
    for (let timeS = 0; timeS <= 120; timeS++) {
      const angle = (Math.PI * timeS) / 60;
      const radius =
        (id === "A" ? 6771 : 6921) + (vary ? 100 * Math.sin(angle) : 0);
      const x = radius * Math.cos(angle),
        y = radius * Math.sin(angle);
      samples.push({
        id,
        timeS,
        positionKm: id === "A" ? [x, y, 0] : [x, 0, y],
      });
    }
    tracks.set(id, samples);
  }
  return tracks;
}

// Week 6. Interpolate each Cartesian component. Sparse samples cut across chords.
export function position(track: Sample[], t: number): XYZ {
  let lo = 0,
    hi = track.length - 1;
  if (t <= track[lo].timeS) return track[lo].positionKm;
  if (t >= track[hi].timeS) return track[hi].positionKm;
  while (hi - lo > 1) {
    const mid = Math.floor((hi + lo) / 2);
    if (track[mid].timeS <= t) lo = mid;
    else hi = mid;
  }
  const left = track[lo],
    right = track[hi];
  const u = (t - left.timeS) / (right.timeS - left.timeS);
  return left.positionKm.map(
    (v, i) => v + u * (right.positionKm[i] - v),
  ) as XYZ;
}
