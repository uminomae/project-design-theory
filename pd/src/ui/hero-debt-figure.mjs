// HOME の図「理解負債とは」：会計と金融でいう負債の図を、細い線の立体で動かす。
// 読み物 reader/comprehension-debt.html の章「負債を負うと、何が手に入るのか」の図と同じ数（B＝100、E＝40）。
// three.js を使わず、線を 2D に投影する。DOM に触れないので、静止画（SVG）を作るスクリプトからも使う。
// 段：貸借対照表 → 右の列を V の軸へ倒す → 債務者（手前）と債権者（奥）の損益の面を立てる
//     → 満期の V を動かす → 同じ人なら、二枚を重ねて一本の線 V −（B＋E）にする。
// 時間（秒）：HOME のスライドの表示（8 秒）のうちに、一本の線に重ねたところまで見せる。
//   0〜0.7 貸借対照表のまま → 0.7〜1.9 倒す → 2.0〜3.0 面を立てる → 3.0〜5.6 満期の V
//   → 5.6〜6.5 一本に重ねる → 終わりの絵のまま。ENDS（6.5 秒）を過ぎたら、あとは終わりの絵を見せる間。
// 表示時間がもっと短いときは、hero-debt-preview.js が時間を早回しして、ENDS が切り替えの前に来るようにする。

export const CYCLE = 9;
export const ENDS = 6.5;
const B = 100, E = 40, VMAX = 200, ZS = 30, W = 40, D = 16, TH = 0.12;
const sh = v => Math.max(0, v - B) - E;
const cr = v => Math.min(v, B) - B;
const clamp = x => Math.max(0, Math.min(1, x));
const ease = t => t * t * (3 - 2 * t);
const lerp = (a, b, k) => a + (b - a) * k;

// 線の組：{ pts, a（濃さ）, w（太さ）, gold, dash }
function boxEdges(cx, cy, cz, w, h, d, map) {
  const x = w / 2, y = h / 2, z = d / 2;
  const c = [[-x, -y, -z], [x, -y, -z], [x, y, -z], [-x, y, -z], [-x, -y, z], [x, -y, z], [x, y, z], [-x, y, z]]
    .map(([a, b, e]) => map([cx + a, cy + b, cz + e]));
  return [[0, 1, 2, 3, 0], [4, 5, 6, 7, 4], [0, 4], [1, 5], [2, 6], [3, 7]].map(ix => ix.map(i => c[i]));
}

export function frameLines(seconds) {
  const t = ((seconds % CYCLE) + CYCLE) % CYCLE;
  const fall = ease(clamp((t - 0.7) / 1.2));
  const rise = ease(clamp((t - 2.0) / 1.0));
  const merge = ease(clamp((t - 5.6) / 0.9));
  const out = ease(clamp((t - 8.3) / 0.7)); // 終わりに薄くして、初めの絵へ戻す
  const keep = 1 - out;
  const L = [];
  const add = (pts, a, o = {}) => { if (a * keep > 0.004) L.push({ pts, a: a * keep, w: o.w || 0.7, gold: !!o.gold, dash: !!o.dash }); };

  // 左の列：資産 V（倒し始めると消える）
  const sheetA = 1 - fall;
  boxEdges(-60 - W / 2, (B + E) / 2, 0, W, B + E, D, p => p).forEach(p => add(p, 0.55 * sheetA));

  // 右の列：負債 B と純資産 E。倒して V の軸の上の薄い帯にし、面が立つと奥行きに広げる
  const ang = (Math.PI / 2) * fall, ca = Math.cos(ang), sa = Math.sin(ang);
  const px = lerp(-60 + W / 2, (B + E) / 2, fall), py = lerp((B + E) / 2, -W * TH / 2 - 1, fall);
  const sx = 1 + (TH - 1) * fall, sz = 1 + ((2 * ZS + 16) / D - 1) * rise * (1 - merge);
  const map = ([x, y, z]) => { x *= sx; z *= sz; return [px + ca * x - sa * y, py + sa * x + ca * y, z]; };
  const bandA = 0.6 * (1 - 0.7 * rise); // 面が立つと、帯は薄くして面を見せる
  boxEdges(0, (B + E) / 2 - B / 2, 0, W, B, D, map).forEach(p => add(p, bandA));
  boxEdges(0, -(B + E) / 2 + E / 2, 0, W, E, D, map).forEach(p => add(p, bandA));

  // V の軸
  add([[0, 0, 0], [VMAX + 14, 0, 0]], 0.5 * fall);
  add([[VMAX + 8, 3, 0], [VMAX + 14, 0, 0], [VMAX + 8, -3, 0]], 0.5 * fall);

  // 二人の損益の面：手前が債務者、奥が債権者。損の側に縦の細い線を引く
  const z = ZS * (1 - merge);
  const wallA = rise * (1 - 0.55 * merge);
  for (const [f, zz, ks] of [[sh, z, [B, B + E]], [cr, -z, [B]]]) {
    const xs = [0, ...ks, VMAX];
    add(xs.map(x => [x, f(x) * rise, zz]), 0.85 * wallA, { w: 0.9 });
    add([[0, 0, zz], [VMAX, 0, zz]], 0.3 * wallA, { dash: true });
    for (let x = 0; x <= VMAX; x += 6) {
      const y = f(x) * rise;
      if (Math.abs(y) > 0.5) add([[x, 0, zz], [x, y, zz]], (y < 0 ? 0.2 : 0.1) * wallA, { w: 0.5 });
    }
  }
  // 折れ目の点線（V＝B と V＝B＋E）
  for (const k of [B, B + E]) add([[k, -105, -ZS - 8], [k, 70, -ZS - 8], [k, 70, ZS + 8], [k, -105, ZS + 8], [k, -105, -ZS - 8]], 0.28 * rise, { dash: true });

  // 同じ人なら一本：V −（B＋E）
  add([[0, -B - E, 0], [VMAX, VMAX - B - E, 0]], 0.9 * merge, { w: 1.3 });

  // 満期の V：金の線と、その V での損益の柱
  if (rise > 0.5) {
    const s = clamp((t - 3.0) / 2.6);
    const v = Math.round(VMAX / 2 - (VMAX / 2) * Math.cos(Math.PI * 2 * s * 1.25 + 0.4) * 0.98);
    const ga = clamp((rise - 0.5) * 2);
    add([[v, -110, -ZS], [v, -110, ZS], [v, 70, ZS], [v, 70, -ZS], [v, -110, -ZS]], 0.45 * ga, { gold: true, dash: true });
    if (merge < 0.5) {
      add([[v, 0, z], [v, sh(v), z]], 0.95 * ga, { gold: true, w: 2.2 });
      add([[v, 0, -z], [v, cr(v), -z]], 0.95 * ga, { gold: true, w: 2.2 });
    } else {
      add([[v, 0, 0], [v, v - B - E, 0]], 0.95 * ga, { gold: true, w: 2.2 });
    }
  }
  return L;
}

// 見る向き：初めは貸借対照表を正面から、倒すと斜め上から。少しだけ揺らす
export function camera(seconds) {
  const t = ((seconds % CYCLE) + CYCLE) % CYCLE;
  const k = ease(clamp((t - 0.7) / 1.8));
  const sway = Math.sin(seconds * 0.35) * 0.06;
  return {
    yaw: lerp(0.05, -0.4, k) + sway,
    pitch: lerp(0.08, 0.26, k),
    target: [lerp(-40, 95, k), lerp(70, -30, k), 0],
    dist: lerp(520, 560, k),
  };
}

export function project(cam, w, h) {
  const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
  const f = Math.min(w * 1.45, h * 2.3);
  return ([x, y, z]) => {
    x -= cam.target[0]; y -= cam.target[1]; z -= cam.target[2];
    const x1 = cy * x + sy * z, z1 = -sy * x + cy * z;
    const y2 = cp * y - sp * z1, z2 = sp * y + cp * z1;
    const s = f / (cam.dist - z2);
    return [w / 2 + x1 * s, h / 2 - y2 * s];
  };
}
