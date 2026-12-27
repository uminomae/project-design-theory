// HOME の図「同じ言葉が、人によって…」の形。静止画（scripts/build-stage-words-still.mjs）と、
// 回す図（hero-stage-words-preview.js）が同じものを使う。何を描いているかは、静止画のスクリプトの頭に書いてある。
export const R = 100;
export const GAP = 34;
export const W = 1200;
export const H = Math.round(W * 1.45 / 2.3);
// 斜め上の右から見る。理解負債の図の project と同じ作り（透視、yaw・pitch）。
export const cam = { yaw: -0.78, pitch: 0.24, target: [0, 0, -GAP * 4], dist: 1400 };

const F = Math.min(W * 1.45, H * 2.3);
const zOf = i => -GAP * i; // 手前が衝動、奥がユニティブ
// 角度（度）：−i を 0、左の −1 を 90、上の i を 180、右は負（自他と認知の円の angle の決まり）。
const onCircle = (deg, z, r = R) => { const a = deg * Math.PI / 180; return [-r * Math.sin(a), -r * Math.cos(a), z]; };
const arc = (from, to, z, step = 3) => {
  const n = Math.max(1, Math.ceil(Math.abs(to - from) / step));
  return Array.from({ length: n + 1 }, (_, i) => onCircle(from + (to - from) * i / n, z));
};

function project([x, y, z]) {
  const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
  x -= cam.target[0]; y -= cam.target[1]; z -= cam.target[2];
  const x1 = cy * x + sy * z, z1 = -sy * x + cy * z;
  const y2 = cp * y - sp * z1, z2 = sp * y + cp * z1;
  const s = F / (cam.dist - z2);
  return [W / 2 + x1 * s, H / 2 - y2 * s];
}

export function createFigure(stages) {
  const lines = []; // { pts, a, w, gold, dash }
  const add = (pts, a, o = {}) => lines.push({ pts, a, w: o.w || 0.7, gold: !!o.gold, dash: !!o.dash });

  // 同じ一つの言葉：輪の中心を貫く点線
  add([[0, 0, zOf(0) + 40], [0, 0, zOf(8) - 40]], 0.55, { dash: true });

  stages.forEach((s, i) => {
    const z = zOf(i);
    const fade = 1 - i * 0.045; // 奥ほど少しだけ淡く
    add(arc(-180, 180, z, 4), 0.16 * fade);                         // 円の残り
    if (s.phi > 0) add(arc(0, s.phi, z), 0.45 * fade);              // 前の段階を含む所
    add(arc(s.phi, s.psi, z, 2), 0.95 * fade, { w: 1.8 });          // 自己の帯
    const mid = (s.phi + s.psi) / 2;
    add([[0, 0, z], onCircle(mid, z)], 0.9 * fade, { gold: true, w: 1 }); // この段階から見た言葉の向き
  });
  // 帯の外の端を、手前から奥へ結ぶ（左回りに上へ向かう流れ）
  add(stages.map((s, i) => onCircle(s.psi, zOf(i))), 0.35, { w: 0.6 });

  const labels = stages.map((s, i) => ({ text: s.ja, pos: onCircle(s.psi + 8, zOf(i), R * 1.14), a: 0.75 }));
  // 軸の語：自他と認知の円と同じ（左＝自分、右＝自分以外）
  labels.push({ text: '自分', pos: [-R * 1.32, 0, zOf(0)], a: 0.5, end: true });
  labels.push({ text: '自分以外', pos: [R * 1.32, 0, zOf(0)], a: 0.5 });

  // 線と字が枠に収まるよう、写した点の外接の箱から、縮尺と位置を合わせる
  const all = lines.flatMap(l => l.pts.map(project));
  const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
  const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
  const k = Math.min((W - 260) / (x1 - x0), (H - 120) / (y1 - y0));
  const cx = (x0 + x1) / 2, cy = (y0 + y1) / 2;
  const to = p => { const [x, y] = project(p); return [W / 2 + (x - cx) * k, H / 2 + (y - cy) * k]; };
  // three.js のカメラを同じ写し方にするための値：焦点距離と、枠の中心からのずれ（どちらも W×H の枠の単位。上が正）
  const view = { focal: F * k, dx: (W / 2 - cx) * k, dy: -(H / 2 - cy) * k };
  return { lines, labels, to, view };
}
