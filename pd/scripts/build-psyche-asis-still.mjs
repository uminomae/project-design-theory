// 心の現状分析手法の静止画（HOME のスライダーの一枚。行き先は pd/reader/psyche-asis.html）。
// 地は塗らない（HOME の頭のガラス面の上に置くため。段階の言葉・理解負債の静止画と同じ）。PNG は白い地で写る。
// 使い方：node pd/scripts/build-psyche-asis-still.mjs
//   → pd/assets/img/psyche-asis-still.svg（と、Google Chrome があれば同じ絵の PNG）
//
// 何を描くか（2026-12-12・判断のページで pjdhiro が「OSI 参照モデルの像で、階層と、やりとりする境と信号の流れ」と決めた）：
//   ・自分と相手の二人を、通信の OSI 参照モデルの二つの局のように、層を積んだ板の束として並べる（左が自分、右が相手。HOME のフローの図と同じ向き）。
//   ・層は、感情処理とはの心の層の三つ（下から、身体や心の信号・感情や認知の処理・思考や言葉）。情報処理と感情処理を層の一つずつに当てない。
//   ・板と板のあいだが層の境、二つの束のあいだの縦の点線の面が、自分と相手の境。
//   ・同じ層どうしの点線は、見かけのやりとり（言葉と言葉が話しているように見える）。
//   ・金の線は、信号の流れだけに使う：相手の思考や言葉から層を下り、信号として境を越え、自分の層を上る。上の層には下の層の処理が見えず、結果だけが届く。
//   OSI 参照モデルは構造の類似の足場で、心が通信の仕組みと同じだとは言わない。
// 見た目は段階の言葉の静止画（build-stage-words-still.mjs）にそろえる：黒い細い線と、金の線を一つの役だけに。
// three.js にするときも、この形（二つの束・境の面・見かけのやりとり・金の流れ）を写す。
import { writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const root = new URL('..', import.meta.url);

const layers = [ // 下から
  { ja: '身体や心の信号', y: -130 },
  { ja: '感情や認知の処理', y: 0 },
  { ja: '思考や言葉', y: 130 },
];
const SX = 250, P = 95; // 束の中心の x、板の半幅
const self = -SX, other = SX;

// 斜め上の右手前から見る（段階の言葉の静止画と同じ作り：透視、yaw・pitch）
const cam = { yaw: -0.15, pitch: 0.42, target: [0, 0, 0], dist: 3200 };
function project(w, h) {
  const cy = Math.cos(cam.yaw), sy = Math.sin(cam.yaw), cp = Math.cos(cam.pitch), sp = Math.sin(cam.pitch);
  const f = Math.min(w * 1.45, h * 2.3);
  return ([x, y, z]) => {
    x -= cam.target[0]; y -= cam.target[1]; z -= cam.target[2];
    const x1 = cy * x + sy * z, z1 = -sy * x + cy * z;
    const y2 = cp * y - sp * z1, z2 = sp * y + cp * z1;
    const s = f / (cam.dist - z2);
    return [w / 2 + x1 * s, h / 2 - y2 * s, z2];
  };
}

const L = []; // { pts, a, w, gold, dash }
const add = (pts, a, o = {}) => L.push({ pts, a, w: o.w || 0.7, gold: !!o.gold, dash: o.dash || '' });
const plate = (cx, y) => [[cx - P, y, -P], [cx + P, y, -P], [cx + P, y, P], [cx - P, y, P], [cx - P, y, -P]];

for (const cx of [self, other]) {
  layers.forEach((l, i) => add(plate(cx, l.y), 0.85, { w: i === 0 ? 1.1 : 0.9 }));
  // 束の四隅を淡く結ぶ（層が一つの局として積み上がっていること）
  for (const [dx, dz] of [[-1, -1], [1, -1], [1, 1], [-1, 1]]) {
    add([[cx + dx * P, layers[0].y, dz * P], [cx + dx * P, layers[2].y, dz * P]], 0.14);
  }
}
// 自分と相手の境：縦の点線の面
const B = 125;
add([[0, -175, -B], [0, 175, -B], [0, 175, B], [0, -175, B], [0, -175, -B]], 0.4, { dash: '5 4' });
// 見かけのやりとり：上の二つの層の、同じ層どうし
for (const l of layers.slice(1)) add([[other, l.y, 0], [self, l.y, 0]], 0.32, { dash: '3 4' });
// 信号の流れ（金）：相手の上から下り、境を越え、自分の層を上る
const flow = [[other, layers[2].y, 0], [other, layers[0].y, 0], [self, layers[0].y, 0], [self, layers[2].y + 26, 0]];
add(flow, 0.95, { gold: true, w: 1.5 });

const W = 1200, H = Math.round(W * 1.45 / 2.3);
const raw = project(W, H);
const all = L.flatMap(l => l.pts.map(raw));
const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
const k = Math.min((W - 380) / (x1 - x0), (H - 110) / (y1 - y0));
const to = p => { const [x, y] = raw(p); return [W / 2 + 60 + (x - (x0 + x1) / 2) * k, H / 2 + (y - (y0 + y1) / 2) * k]; };
const r = n => Math.round(n * 10) / 10;
const ink = '#0f172a', gold = '#8a7040';
const paths = L.map(l => {
  const d = l.pts.map((p, i) => { const [x, y] = to(p); return (i ? 'L' : 'M') + r(x) + ' ' + r(y); }).join(' ');
  return `    <path d="${d}" stroke="${l.gold ? gold : ink}" stroke-opacity="${r(l.a * 100) / 100}" stroke-width="${l.w}"${l.dash ? ` stroke-dasharray="${l.dash}"` : ''}/>`;
});
// 流れの始めの点と、終わりの矢じり（写した平面の上で描く）
const [sx, sy] = to(flow[0]);
const [ex, ey] = to(flow.at(-1)), [px, py] = to(flow.at(-2));
const ang = Math.atan2(ey - py, ex - px), ah = 11;
const head = [ang + 2.6, ang - 2.6].map(a => [ex + ah * Math.cos(a), ey + ah * Math.sin(a)]);
const marks = [
  `    <circle cx="${r(sx)}" cy="${r(sy)}" r="3.6" fill="${gold}" fill-opacity="0.95"/>`,
  `    <path d="M${r(head[0][0])} ${r(head[0][1])} L${r(ex)} ${r(ey)} L${r(head[1][0])} ${r(head[1][1])}" fill="none" stroke="${gold}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>`,
];
const labels = layers.map(l => {
  const [x, y] = to([self - P - 18, l.y, -P]);
  return `    <text x="${r(x)}" y="${r(y + 4)}" text-anchor="end">${l.ja}</text>`;
});
const [mx, my] = to([self, layers[0].y - 70, P]);
const [nx, ny] = to([other, layers[0].y - 70, P]);
const [bx, by] = to([0, 192, -B]);
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
  <!-- 心の現状分析手法の静止画。pd/scripts/build-psyche-asis-still.mjs が作る。手で直さない。 -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
${paths.join('\n')}
  </g>
${marks.join('\n')}
  <g font-family="'Noto Sans JP', 'Hiragino Sans', sans-serif" font-size="14" fill="${ink}" fill-opacity="0.75">
${labels.join('\n')}
    <text x="${r(mx)}" y="${r(my)}" text-anchor="middle" fill-opacity="0.55">自分</text>
    <text x="${r(nx)}" y="${r(ny)}" text-anchor="middle" fill-opacity="0.55">相手</text>
    <text x="${r(bx)}" y="${r(by)}" text-anchor="middle" fill-opacity="0.45">境</text>
  </g>
</svg>
`;
const out = new URL('assets/img/psyche-asis-still.svg', root);
writeFileSync(out, svg);
console.log('wrote pd/assets/img/psyche-asis-still.svg', paths.length, 'paths');

// PNG：Google Chrome の headless で、同じ SVG を 2 倍で写す（無ければ SVG だけ）。
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (existsSync(chrome)) {
  const dir = mkdtempSync(join(tmpdir(), 'psyche-still-'));
  const html = join(dir, 'p.html');
  writeFileSync(html, `<!doctype html><meta charset="utf-8"><style>html,body{margin:0}img{display:block;width:${W}px;height:${H}px}</style><img src="${out.href}">`);
  const png = new URL('assets/img/psyche-asis-still.png', root).pathname;
  const res = spawnSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
    `--window-size=${W},${H}`, `--user-data-dir=${join(dir, 'prof')}`, `--screenshot=${png}`, 'file://' + html], { stdio: 'ignore' });
  console.log(res.status === 0 ? 'wrote pd/assets/img/psyche-asis-still.png' : 'PNG を作れなかった（SVG だけ）');
}
