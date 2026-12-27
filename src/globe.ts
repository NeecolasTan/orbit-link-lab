import * as T from "three";
import { OrbitControls } from "three/examples/jsm/controls/OrbitControls.js";
import { feature } from "topojson-client";
import land from "world-atlas/land-50m.json";
const rad = Math.PI / 180;
function point(lat: number, lon: number) {
  return new T.Vector3(
    Math.cos(lat * rad) * Math.cos(lon * rad),
    Math.sin(lat * rad),
    -Math.cos(lat * rad) * Math.sin(lon * rad),
  );
}
function surface() {
  const map = document.createElement("canvas");
  map.width = 4096;
  map.height = 2048;
  const c = map.getContext("2d")!;
  c.fillStyle = "#0c2747";
  c.fillRect(0, 0, 4096, 2048);
  c.fillStyle = "#226078";
  c.strokeStyle = "#5696a8";
  c.lineWidth = 1.5;
  const data = feature(land as any, land.objects.land as any) as any;
  for (const poly of data.features[0].geometry.coordinates) {
    c.beginPath();
    for (const ring of poly) {
      c.moveTo(
        ((180 + ring[0][0]) * 4096) / 360,
        ((90 - ring[0][1]) * 2048) / 180,
      );
      for (const [x, y] of ring)
        c.lineTo(((180 + x) * 4096) / 360, ((90 - y) * 2048) / 180);
      c.closePath();
    }
    c.fill("evenodd");
    c.stroke();
  }
  c.fillStyle = "#a5f3ff44";
  for (let y = 0; y < 2048; y += 6)
    for (let x = 0; x < 4096; x += 6) c.fillRect(x, y, 1.6, 1.6);
  c.strokeStyle = "#9ec6ed38";
  c.lineWidth = 1;
  for (let j = 0; j <= 24; j++) {
    const a = (j * 4096) / 24;
    c.beginPath();
    c.moveTo(a, 0);
    c.lineTo(a, 2048);
    c.moveTo(0, a);
    c.lineTo(4096, a);
    c.stroke();
  }
  return new T.CanvasTexture(map);
}
export function globe(host: HTMLElement) {
  const scene = new T.Scene(),
    camera = new T.OrthographicCamera(-1, 1, 1, -1, 0.01, 100);
  const renderer = new T.WebGLRenderer({ antialias: true, alpha: true });
  renderer.setPixelRatio(Math.min(devicePixelRatio, 2));
  const labels = document.createElement("canvas"),
    ctx = labels.getContext("2d")!;
  labels.style.cssText =
    "position:absolute;inset:0;pointer-events:none;width:100%;height:100%";
  host.append(renderer.domElement, labels);
  const controls = new OrbitControls(camera, renderer.domElement);
  controls.enablePan = false;
  controls.minZoom = 0.55;
  controls.maxZoom = 3;
  function home() {
    camera.position.copy(point(25, -99)).multiplyScalar(5);
    camera.zoom = 1;
    camera.updateProjectionMatrix();
    controls.update();
  }
  home();
  const earth = new T.Mesh(
    new T.SphereGeometry(1, 128, 96),
    new T.ShaderMaterial({
      uniforms: { atlas: { value: surface() } },
      vertexShader:
        "varying vec2 v;varying vec3 n;void main(){v=uv;n=normalMatrix*normal;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}",
      fragmentShader:
        "varying vec2 v;varying vec3 n;uniform sampler2D atlas;void main(){float a=max(0.,normalize(n).z);vec3 col=texture2D(atlas,v).rgb*(.48+.52*a+.19*n.y);gl_FragColor=vec4(col+vec3(.18,.55,1.)*pow(1.-a,4.),1.);}",
    }),
  );
  scene.add(earth);
  let rows: number[][] = [],
    p: number[] = [],
    id = 0,
    dirty = true;
  controls.addEventListener("change", () => (dirty = true));
  const orbitGroup = new T.Group();
  scene.add(orbitGroup);
  let w = 1,
    h = 1;
  new ResizeObserver(() => {
    w = host.clientWidth;
    h = host.clientHeight;
    renderer.setSize(w, h);
    labels.width = w * 2;
    labels.height = h * 2;
    ctx.scale(2, 2);
    camera.top = Math.max(1.28, (1.24 * h) / w);
    camera.bottom = -camera.top;
    camera.right = (camera.top * w) / h;
    camera.left = -camera.right;
    camera.updateProjectionMatrix();
    const stars = document.createElement("canvas");
    stars.width = w;
    stars.height = h;
    const c = stars.getContext("2d")!;
    for (let i = 0; i < (w * h) / 750; i++) {
      c.fillStyle = "rgba(187,214,255," + Math.random() * 0.8 + ")";
      c.fillRect(Math.random() * w, Math.random() * h, 1.3, 1.3);
    }
    host.style.background = "url(" + stars.toDataURL() + ")";
    dirty = true;
  }).observe(host);
  function pos(r: number[]) {
    return new T.Vector3(r[0], r[2], -r[1]).divideScalar(6371);
  }
  function draw() {
    requestAnimationFrame(draw);
    if (!dirty || !rows.length) return;
    dirty = false;
    for (const line of orbitGroup.children as T.Line[]) {
      line.geometry.dispose();
      (line.material as T.Material).dispose();
    }
    orbitGroup.clear();
    const count = Math.min(rows.length, 3);
    for (let i = 0; i < count; i++) {
      const a = pos(rows[i]);
      // The engine supplies the in-plane velocity in Earth-fixed axes.
      const b = pos(rows[i].slice(12)),
        normal = a.clone().cross(b).normalize();
      const pts = Array.from({ length: 181 }, (_, k) =>
        a.clone().applyAxisAngle(normal, (k * Math.PI) / 90),
      );
      orbitGroup.add(
        new T.Line(
          new T.BufferGeometry().setFromPoints(pts),
          new T.LineBasicMaterial({
            color: id % count === i ? 0x58efcc : 0x9ab9ef,
            transparent: true,
            opacity: 0.8,
          }),
        ),
      );
    }
    const station = point(p[3], p[4]),
      sat = pos(rows[id]);
    if (rows[id][9])
      orbitGroup.add(
        new T.Line(
          new T.BufferGeometry().setFromPoints([station, sat]),
          new T.LineBasicMaterial({ color: 0xffc366 }),
        ),
      );
    renderer.render(scene, camera);
    ctx.clearRect(0, 0, w, h);
    const radius = ((h / 2) * camera.zoom) / camera.top;
    const glow = ctx.createRadialGradient(
      w / 2,
      h / 2,
      radius,
      w / 2,
      h / 2,
      radius * 1.23,
    );
    glow.addColorStop(0, "transparent");
    glow.addColorStop(0.01, "#378cea88");
    glow.addColorStop(0.2, "#236adb33");
    glow.addColorStop(1, "#236adb00");
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, w, h);
    function marker(v: T.Vector3, color: string, label = "") {
      const behind = v.dot(camera.position) < 0,
        proj = v.project(camera);
      const x = (proj.x * w) / 2,
        y = (-proj.y * h) / 2;
      if (behind && Math.hypot(x, y) < radius) return;
      ctx.save();
      ctx.translate(x + w / 2, y + h / 2);
      ctx.fillStyle = color;
      ctx.shadowColor = color;
      ctx.shadowBlur = 14;
      ctx.beginPath();
      ctx.arc(0, 0, label ? 5 : 3.5, 0, 7);
      ctx.fill();
      if (label) {
        ctx.strokeStyle = color;
        ctx.beginPath();
        ctx.arc(0, 0, 9, 0, 7);
        ctx.stroke();
        ctx.shadowBlur = 0;
        ctx.font = "bold 12px system-ui";
        const width = ctx.measureText(label).width + 16;
        const left = color === "#ffbd59" ? 14 : -width - 14;
        ctx.fillStyle = "#071421ee";
        ctx.beginPath();
        ctx.roundRect(left, -12, width, 24, 5);
        ctx.fill();
        ctx.fillStyle = color;
        ctx.fillText(label, left + 8, 4);
      }
      ctx.restore();
    }
    rows.forEach((r, j) => {
      if (j !== id) marker(pos(r), "#63fada");
    });
    marker(station, "#ffbd59", "GS-01");
    marker(sat, "#63fada", "SAT-" + String(id + 1).padStart(2, "0"));
  }
  draw();
  return {
    update(r: number[][], params: number[], j: number) {
      rows = r;
      p = params;
      id = j;
      dirty = true;
    },
    home,
    zoom(f: number) {
      camera.zoom = T.MathUtils.clamp(camera.zoom * f, 0.55, 3);
      camera.updateProjectionMatrix();
      dirty = true;
    },
  };
}
