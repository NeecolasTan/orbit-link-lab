export function plot(
  canvas: HTMLCanvasElement,
  rows: number[][],
  idx: number,
  unit: string,
  color: string,
  time?: number,
) {
  const w = canvas.clientWidth,
    h = canvas.clientHeight,
    c = canvas.getContext("2d")!;
  canvas.width = w * 2;
  canvas.height = h * 2;
  c.scale(2, 2);
  const vals = rows.map((r) => r[idx]),
    low = Math.min(...vals),
    high = Math.max(...vals);
  const min = Math.floor(low) - 1,
    max = Math.ceil(high) + 1;
  const first = rows[0][0],
    last = rows.at(-1)![0];
  const x = (v: number) => 54 + ((v - first) / (last - first)) * (w - 78),
    y = (v: number) => 12 + ((max - v) / (max - min)) * (h - 44);
  c.font = "11px monospace";
  c.fillStyle = "#97acc5";
  c.textAlign = "right";
  for (let i = 0; i <= 4; i++) {
    const v = min + ((max - min) * i) / 4;
    c.fillText(v.toFixed(0), 46, y(v) + 4);
    c.fillStyle = "#263348";
    c.fillRect(54, y(v), w - 78, 1);
    c.fillStyle = "#97acc5";
  }
  c.textAlign = "center";
  for (let i = 0; i <= 4; i++) {
    const v = first + ((last - first) * i) / 4;
    c.fillText(
      time === undefined ? v.toFixed(0) + "k" : v / 60 + "m",
      x(v),
      h - 8,
    );
  }
  const path = new Path2D();
  rows.forEach((r) => path.lineTo(x(r[0]), y(r[idx])));
  c.strokeStyle = color;
  c.lineWidth = 2;
  c.stroke(path);
  path.lineTo(w - 24, h - 32);
  path.lineTo(54, h - 32);
  const grad = c.createLinearGradient(0, 0, 0, h);
  grad.addColorStop(0, color + "50");
  grad.addColorStop(1, color + "00");
  c.fillStyle = grad;
  c.fill(path);
  if (time !== undefined) {
    c.fillStyle = "#ffffffaa";
    c.fillRect(x(time), 10, 1, h - 42);
  }
  const offset = (e: MouseEvent) =>
    Math.max(0, Math.min(1, (e.offsetX - 54) / (w - 78)));
  canvas.onmousemove = (e) => {
    const r = rows[Math.round(offset(e) * (rows.length - 1))];
    canvas.title =
      r[0].toFixed(2) +
      (time === undefined ? " kHz" : " s") +
      " · " +
      r[idx].toFixed(2) +
      " " +
      unit;
  };
}
