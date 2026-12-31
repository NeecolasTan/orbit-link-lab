import * as T from "three";
import { OrbitControls } from "three/addons/controls/OrbitControls.js";
import { feature } from "topojson-client";
import land from "world-atlas/land-110m.json";
import { position, type XYZ, type Tracks } from "./telemetry";

// Week 3. Rasterize the local atlas once, then wrap it around a unit sphere.
function surface() {
  const map = document.createElement("canvas");
  map.width = 2048;
  map.height = 1024;
  const ctx = map.getContext("2d")!;
  ctx.fillStyle = "#113b61";
  ctx.fillRect(0, 0, map.width, map.height);
  const data = feature(land as any, land.objects.land as any) as any;
  ctx.fillStyle = "#217479";
  ctx.strokeStyle = "#65c6bd";
  for (const polygon of data.features[0].geometry.coordinates) {
    ctx.beginPath();
    for (const ring of polygon) {
      for (const [i, [lon, lat]] of ring.entries()) {
        const x = ((lon + 180) * map.width) / 360,
          y = ((90 - lat) * map.height) / 180;
        if (i === 0) ctx.moveTo(x, y);
        else ctx.lineTo(x, y);
      }
      ctx.closePath();
    }
    ctx.fill("evenodd");
    ctx.stroke();
  }
  for (let i = 0; i < 24; i++) {
    ctx.fillStyle = i === 12 ? "#94fce798" : "#d7faff31";
    ctx.fillRect((i * map.width) / 24, 0, 1.5, map.height);
    if (i % 2 === 0) ctx.fillRect(0, (i * map.height) / 24, map.width, 1.5);
  }
  const texture = new T.CanvasTexture(map);
  texture.colorSpace = T.SRGBColorSpace;
  return texture;
}

// Week 4. North becomes scene +Y. Negate the east axis to preserve handedness.
export const scenePoint = ([x, y, z]: XYZ) =>
  new T.Vector3(x, z, -y).divideScalar(6371);
export function station(lat: number, lon: number) {
  const phi = (lat * Math.PI) / 180,
    lambda = (lon * Math.PI) / 180;
  return new T.Vector3(
    Math.cos(phi) * Math.cos(lambda),
    Math.sin(phi),
    -Math.cos(phi) * Math.sin(lambda),
  );
}

export function globe(host: HTMLElement, week: number) {
  const scene = new T.Scene();
  const camera = new T.OrthographicCamera(-1, 1, 1, -1, 0.01, 100);
  const renderer = new T.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  host.append(renderer.domElement);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enablePan = false;
  controls.minZoom = 0.65;
  controls.maxZoom = 3;
  let dirty = true;
  controls.addEventListener("change", () => (dirty = true));
  function reset() {
    camera.position.copy(station(22, -62)).multiplyScalar(5);
    camera.zoom = 1;
    camera.updateProjectionMatrix();
    controls.update();
    dirty = true;
  }
  reset();
  new ResizeObserver(() => {
    const w = host.clientWidth,
      h = host.clientHeight;
    if (!w || !h) return;
    const scale = 1.38 / Math.min(w, h);
    camera.right = w * scale;
    camera.left = -camera.right;
    camera.top = h * scale;
    camera.bottom = -camera.top;
    camera.updateProjectionMatrix();
    renderer.setSize(w, h);
    dirty = true;
  }).observe(host);

  scene.add(
    new T.Mesh(
      new T.SphereGeometry(1, 96, 64),
      new T.MeshStandardMaterial({ map: surface() }),
    ),
  );
  const sun = new T.DirectionalLight(0xfffaff, 2.4);
  sun.position.set(1, 2, 3);
  scene.add(sun, new T.AmbientLight(0xbbddff, 1.25));
  const sites = new Map<HTMLSpanElement, T.Vector3>();
  function site(name: string, lat: number, lon: number) {
    const point = station(lat, lon);
    const marker = new T.Mesh(
      new T.SphereGeometry(0.018),
      new T.MeshBasicMaterial({ color: 0xffca74 }),
    );
    marker.position.copy(point);
    scene.add(marker);
    const label = document.createElement("span");
    label.textContent = name;
    host.append(label);
    sites.set(label, point);
  }
  if (week >= 4) site("Pacific", 0, -90);
  if (week === 4) {
    site("North", 90, 0);
    site("South", -90, 0);
    for (const lon of [0, 90, 180]) site(lon + "°", 0, lon);
    const axis = new T.Vector3(0, 1, 0);
    const x = new T.Vector3(1, 0, 0);
    const q = x
      .clone()
      .applyQuaternion(new T.Quaternion().setFromAxisAngle(axis, Math.PI / 2));
    const m = x
      .clone()
      .applyMatrix4(new T.Matrix4().makeRotationY(Math.PI / 2));
    document.querySelector("#basis")!.textContent =
      "North → +Y · East at 0° → −Z. Quarter turn of +X about +Y: quaternion and matrix agree within " +
      q.distanceTo(m).toExponential(1) +
      ".";
  }

  // Week 5. Keep geometry alive during playback and dispose it on replacement.
  const paths = new T.Group<T.Object3DEventMap>();
  scene.add(paths);
  const markers = new Map<string, T.Mesh>();
  let tracks: Tracks = new Map();
  function replace(next: Tracks, selected: string, trace: boolean) {
    tracks = next;
    for (const child of paths.children) {
      if (child instanceof T.Mesh || child instanceof T.Line) {
        child.geometry.dispose();
        child.material.dispose();
      }
    }
    paths.clear();
    markers.clear();
    for (const [id, samples] of tracks) {
      const active = id === selected;
      const color = active ? 0x72ffd6 : 0xffbe70;
      const points = samples.map((s) => scenePoint(s.positionKm));
      function line(vertices: T.Vector3[], opacity: number) {
        paths.add(
          new T.Line(
            new T.BufferGeometry().setFromPoints(vertices),
            new T.LineBasicMaterial({ color, transparent: true, opacity }),
          ),
        );
      }
      line(points, active ? 1 : 0.6);
      if (trace && active)
        line(
          points.map((p) => p.clone().normalize().multiplyScalar(1.004)),
          0.65,
        );
      const marker = new T.Mesh(
        new T.SphereGeometry(active ? 0.035 : 0.023),
        new T.MeshBasicMaterial({ color }),
      );
      markers.set(id, marker);
      paths.add(marker);
    }
    dirty = true;
  }

  let previous = NaN;
  function draw(t: number) {
    if (!dirty && previous === t) return;
    previous = t;
    dirty = false;
    for (const [id, track] of tracks)
      markers.get(id)!.position.copy(scenePoint(position(track, t)));
    renderer.render(scene, camera);
    host.dataset.geometries = String(renderer.info.memory.geometries);
    for (const [label, point] of sites) {
      const projected = point.clone().project(camera);
      label.hidden = point.dot(camera.position) <= 0;
      label.style.left = ((projected.x + 1) * host.clientWidth) / 2 + 6 + "px";
      label.style.top = ((1 - projected.y) * host.clientHeight) / 2 + "px";
    }
  }
  return { reset, replace, draw };
}
