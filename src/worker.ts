const engine = fetch(new URL(self.name, self.location.href)).then(
  async (r) =>
    (await WebAssembly.instantiate(await r.arrayBuffer())).instance
      .exports as any,
);
self.onmessage = async ({ data: { t, p, id, step, refresh, version } }) => {
  const w = await engine;
  function sample(time: number, j: number) {
    return Array.from(
      new Float64Array(w.memory.buffer, w.run(time, j, ...p), 15),
    );
  }
  const rows = Array.from({ length: p[2] }, (_, j) => sample(t, j));
  const s = rows[id],
    span = Math.max(p[8] * 1500, p[5] * 35 + p[8] * 600);
  const spectrum = Array.from({ length: 401 }, (_, i) => {
    const x = span * (i / 200 - 1);
    return [x / 1000, w.spectrum(x, s[5], p[8], s[6], s[11], s[9])];
  });
  const history = refresh
    ? Array.from({ length: 7200 / step + 1 }, (_, i) => [
        i * step,
        ...sample(i * step, id),
      ])
    : null;
  self.postMessage({
    rows,
    spectrum,
    history,
    version,
    t,
    period: w.period(p[0]),
  });
};
