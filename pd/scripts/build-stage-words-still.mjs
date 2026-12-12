// 段階を主題にした図の静止画（HOME のスライダーの一枚。行き先は段階ごとの言葉をまとめたページ）。
// 地は塗らない（HOME の頭のガラス面の上に置くため。理解負債の静止画と同じ）。PNG は白い地で写る。
// 使い方：node pd/scripts/build-stage-words-still.mjs
//   → pd/assets/img/stage-words-still.svg（と、Google Chrome があれば同じ絵の PNG）
//
// 何を描くか：
//   ・段階は、言葉の受け取られ方の表（pd/knowledge/research/mind-state-words/mind-state-words.json の stages）の九つ。
//   ・一つの段階を、自他と認知の円（reader/self-stage-circle.json）の一枚の輪として描き、九枚を手前から奥へ順に重ねる。
//     円の読み方は自他と認知の円と同じ：左が自分、右が自分以外、下の −i が出発点で、段階が進むと左回りに上の i へ向かう。
//     角度・自己の帯の両端（φ・ψ）は、自他と認知の円のデータの同じ段階の値をそのまま使う（出発点の 1 は、表に無いので描かない）。
//   ・太い線：その段階の自己の帯（φ〜ψ）。細い線：前の段階を含む所（0〜φ）。淡い線：円の残り。
//   ・輪の中心を貫く点線は、同じ一つの言葉。言葉は同じでも、段階ごとに、輪の中心から自己の帯へ向かう向き（金の細い線）が違う。
//     段階ごとに、同じ言葉のどこを見ているかが違う、を一枚で見せるための線で、値に意味を当てない。
//   ・奥行きは段階の順を等しい間で並べたもの。年齢や人の比べに読まないように、間をそろえる。
// 見た目は HOME の「理解負債とは」の図（src/ui/hero-debt-figure.mjs）にそろえる：黒い細い線と、金の線を一つの役だけに。
// three.js にするときも、この形（輪・帯・中心の点線・金の向き）を写す。
import { readFileSync, writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const root = new URL('..', import.meta.url);
const words = JSON.parse(readFileSync(new URL('knowledge/research/mind-state-words/mind-state-words.json', root)));
const circle = JSON.parse(readFileSync(new URL('reader/self-stage-circle.json', root)));

// 自他と認知の円の stages は 1（出発点）から 6 の十。表の九つは 2 から 6 に、順に当たる。
const stages = words.stages.map((s, i) => ({ ...s, ...pick(circle.stages[i + 1]) }));
function pick(c) { return { phi: c.phi, psi: c.psi }; }
if (stages.length !== 9 || circle.stages.length !== 10) throw new Error('段階の数が九・十でない');

// 角度（度）：−i を 0、左の −1 を 90、上の i を 180、右は負（自他と認知の円の angle の決まり）。
const R = 100, GAP = 34;
const onCircle = (deg, z) => { const a = deg * Math.PI / 180; return [-R * Math.sin(a), -R * Math.cos(a), z]; };
const arc = (from, to, z, step = 3) => {
  const pts = [];
  const n = Math.max(1, Math.ceil(Math.abs(to - from) / step));
  for (let i = 0; i <= n; i++) pts.push(onCircle(from + (to - from) * i / n, z));
  return pts;
};

// 斜め上の右から見る。理解負債の図の project と同じ作り（透視、yaw・pitch）。
const cam = { yaw: -0.78, pitch: 0.24, target: [0, 0, -GAP * 4], dist: 1400 };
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

const L = []; // { pts, a, w, gold, dash, depth }
const add = (pts, a, o = {}) => L.push({ pts, a, w: o.w || 0.7, gold: !!o.gold, dash: !!o.dash });
const zOf = i => -GAP * i; // 手前が衝動、奥がユニティブ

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

// 軸の語：自他と認知の円と同じ（左＝自分、右＝自分以外）
const W = 1200, H = Math.round(W * 1.45 / 2.3);
// 線と字が枠に収まるよう、写した点の外接の箱から、縮尺と位置を合わせる
const raw = project(W, H);
const all = L.flatMap(l => l.pts.map(raw));
const xs = all.map(p => p[0]), ys = all.map(p => p[1]);
const [x0, x1, y0, y1] = [Math.min(...xs), Math.max(...xs), Math.min(...ys), Math.max(...ys)];
const k = Math.min((W - 260) / (x1 - x0), (H - 120) / (y1 - y0));
const to = p => { const [x, y] = raw(p); return [W / 2 + (x - (x0 + x1) / 2) * k, H / 2 + (y - (y0 + y1) / 2) * k]; };
const r = n => Math.round(n * 10) / 10;
const ink = '#0f172a', gold = '#8a7040';
const paths = L.map(l => {
  const d = l.pts.map((p, i) => { const [x, y] = to(p); return (i ? 'L' : 'M') + r(x) + ' ' + r(y); }).join(' ');
  return `    <path d="${d}" stroke="${l.gold ? gold : ink}" stroke-opacity="${r(l.a * 100) / 100}" stroke-width="${l.w}"${l.dash ? ' stroke-dasharray="4 3"' : ''}/>`;
});
const labels = stages.map((s, i) => {
  const [x, y] = to(onCircle(s.psi + 8, zOf(i)).map((v, k) => k < 2 ? v * 1.14 : v));
  return `    <text x="${r(x)}" y="${r(y)}">${s.ja}</text>`;
});
const front = to([-R * 1.32, 0, zOf(0)]), frontR = to([R * 1.32, 0, zOf(0)]);
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
  <!-- 段階を主題にした図の静止画の案。pd/scripts/build-stage-words-still.mjs が作る。手で直さない。 -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
${paths.join('\n')}
  </g>
  <g font-family="'Noto Sans JP', 'Hiragino Sans', sans-serif" font-size="13" fill="${ink}" fill-opacity="0.75">
${labels.join('\n')}
    <text x="${r(front[0])}" y="${r(front[1])}" text-anchor="end" fill-opacity="0.5">自分</text>
    <text x="${r(frontR[0])}" y="${r(frontR[1])}" fill-opacity="0.5">自分以外</text>
  </g>
</svg>
`;
const out = new URL('assets/img/stage-words-still.svg', root);
writeFileSync(out, svg);
console.log('wrote pd/assets/img/stage-words-still.svg', paths.length, 'paths');

// PNG：Google Chrome の headless で、同じ SVG を 2 倍で写す（無ければ SVG だけ）。
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (existsSync(chrome)) {
  const dir = mkdtempSync(join(tmpdir(), 'stage-still-'));
  const html = join(dir, 'p.html');
  writeFileSync(html, `<!doctype html><meta charset="utf-8"><style>html,body{margin:0}img{display:block;width:${W}px;height:${H}px}</style><img src="${out.href}">`);
  const png = new URL('assets/img/stage-words-still.png', root).pathname;
  const res = spawnSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
    `--window-size=${W},${H}`, `--user-data-dir=${join(dir, 'prof')}`, `--screenshot=${png}`, 'file://' + html], { stdio: 'ignore' });
  console.log(res.status === 0 ? 'wrote pd/assets/img/stage-words-still.png' : 'PNG を作れなかった（SVG だけ）');
}
