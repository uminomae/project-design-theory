// 創造の現状分析フレームワークの静止画（HOME のスライダーの一枚。行き先は pd/reader/creation-framework.html）。
// 地は塗らない（HOME の頭のガラス面の上に置くため。心の現状分析手法・段階の言葉・理解負債の静止画と同じ）。PNG は白い地で写る。
// 使い方：node pd/scripts/build-creation-framework-still.mjs
//   → pd/assets/img/creation-framework-still.svg（と、Google Chrome があれば同じ絵の PNG）
//
// この絵が見せる一点：一つの海の面に、場・波・縁・渦・束が同時にあり、入り込み合っている。
//   ・場は、静かな水面の線。面の全体に広がり、ほかの四つもこの面の上にある。
//   ・波は、左と右から来る二つの揺れ。黒と金で見分ける。金は「出会う二つの一方」だけに使う。
//   ・縁は、二つがぶつかる境目（縦の点線）。
//   ・渦は、縁の上で二つが巻き合う所。黒と金の腕は混ざらず、見分けられるまま一つに見える。
//   ・束は、小さな渦の集まり。渦どうしを淡い線で結ぶ。
//   番号・矢印は置かず、左から右へ段の順に並べない（五つの段は、順に進むとは限らない。ページの「陰に隠れる細かな事柄」）。
//   語と定義は、ページの五つの語の表に合わせる。
// 見た目は心の現状分析手法の静止画（build-psyche-asis-still.mjs）にそろえる：斜め上から見た、細い線だけの立体。
import { writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const root = new URL('..', import.meta.url);
const W = 1200, H = 757;
const ink = '#0f172a', gold = '#8a7040';
const { PI, sin, cos, exp, hypot } = Math;
const r = n => Math.round(n * 10) / 10;

// 絵の真ん中（y 200〜490 あたり）には、スライダーの問いと行き先の題が重なる。束と縁の札は上、渦と波は下に置く。
// 海の面 (x：右, z：手前, y：上) を、斜め上の手前から透視で写す
const pitch = 0.75, dist = 2600, f = 2600;
function to([x, y, z]) {
  const y2 = cos(pitch) * y - sin(pitch) * z;
  const z2 = sin(pitch) * y + cos(pitch) * z;
  const s = f / (dist - z2);
  return [W / 2 + x * s, 368 - y2 * s];
}

const paths = [];
function line(pts, a, o = {}) {
  const d = pts.map((p, i) => { const [x, y] = to(p); return (i ? 'L' : 'M') + r(x) + ' ' + r(y); }).join(' ');
  paths.push(`    <path d="${d}" stroke="${o.gold ? gold : ink}" stroke-opacity="${r(a * 100) / 100}" stroke-width="${o.w || 0.8}"${o.dash ? ` stroke-dasharray="${o.dash}"` : ''}/>`);
}
const range = (n, fn) => Array.from({ length: n + 1 }, (_, i) => fn(i / n));

const V = { x: 0, z: 278, R: 155 };        // 大きな渦（縁の上）
const B = { x: -330, z: -410 };            // 束の中心
const small = [[0, 0], [-122, -40], [-8, -92], [118, -36], [84, 76], [-88, 80]];

// 場：静かな水面の線。渦と束の所では、上に描くものが読めるよう間を空ける
for (let z = -510; z <= 460; z += 60) {
  let run = [];
  const flush = () => { if (run.length > 1) line(run, 0.2, { w: 0.7 }); run = []; };
  for (let x = -520; x <= 520; x += 8) {
    const inVortex = hypot(x - V.x, z - V.z) < V.R + 6;
    const inBundle = x < B.x + 40 ? hypot(0, z - B.z) < 125 : hypot((x - B.x) / 1.3, z - B.z) < 135;
    if (inVortex || inBundle) flush(); else run.push([x, 0, z]);
  }
  flush();
}

// 縁：二つがぶつかる境目
line([[0, 0, -510], [0, 0, V.z - V.R - 8]], 0.5, { dash: '5 4' });
line([[0, 0, V.z + V.R + 8], [0, 0, 452]], 0.5, { dash: '5 4' });

// 波と渦：左から黒、右から金。揺れながら来て、渦の腕へそのままつながる
const N = 5, turns = 1.35;
for (const side of [-1, 1]) {
  for (let j = 0; j < N; j++) {
    const u = j / (N - 1) - 0.5;
    const th0 = (side < 0 ? PI : 0) + u * 0.62;
    const start = [V.x + V.R * cos(th0), V.z + V.R * sin(th0)];
    const from = [side * 520, V.z - 30 + side * u * 230];
    // 終わりの向きを腕の始まりの向きに合わせ、折れずにつなぐ
    const w = turns * 2 * PI, tx = -1.15 * cos(th0) - w * sin(th0), tz = -1.15 * sin(th0) + w * cos(th0), k = 300 / hypot(tx, tz);
    const wave = range(90, t => {
      const h0 = 2 * t ** 3 - 3 * t * t + 1, h1 = t ** 3 - 2 * t * t + t, h2 = -2 * t ** 3 + 3 * t * t, h3 = t ** 3 - t * t;
      const x = h0 * from[0] + h1 * -side * 420 + h2 * start[0] + h3 * k * tx;
      const z = h0 * from[1] + h2 * start[1] + h3 * k * tz;
      return [x, 34 * 6.75 * t * (1 - t) ** 2 * sin(t * 4.4 * PI + j * 0.22), z];
    });
    const arm = range(110, t => {
      const R = V.R * (1 - t) ** 1.15 + 7 * t;
      const th = th0 + turns * 2 * PI * t;
      return [V.x + R * cos(th), -46 * exp(-((R / 62) ** 2)), V.z + R * sin(th)];
    });
    line([...wave, ...arm.slice(1)], j === 2 ? 0.95 : 0.6, { gold: side > 0, w: j === 2 ? 1.5 : 0.9 });
  }
}

// 束：小さな渦の集まり
small.forEach(([ax, az], i) => small.slice(i + 1).forEach(([bx, bz]) => {
  if (hypot(ax - bx, az - bz) < 190) line([[B.x + ax, 0, B.z + az], [B.x + bx, 0, B.z + bz]], 0.16, { w: 0.7 });
}));
small.forEach(([ax, az], i) => {
  const R = i ? 36 : 46;
  for (const side of [-1, 1]) for (const off of [-0.35, 0.35]) {
    line(range(48, t => {
      const q = R * (1 - t) + 2 * t, th = (side < 0 ? PI : 0) + off + i * 0.7 + 1.1 * 2 * PI * t;
      return [B.x + ax + q * cos(th), 0, B.z + az + q * sin(th)];
    }), 0.8, { gold: side > 0, w: 0.9 });
  }
});

// 語の札：線に重ならない所に置く
const label = (p, ja, en, anchor = 'middle') => {
  const [x, y] = to(p);
  return `    <text x="${r(x)}" y="${r(y)}" text-anchor="${anchor}">${ja}<tspan font-size="14" fill-opacity="0.6" dx="6">${en}</tspan></text>`;
};
const labels = [
  label([400, 0, -418], '場', 'Field'),
  label([-400, 0, 482], '波', 'Wave'),
  label([0, 0, -532], '縁', 'Edge'),
  label([0, 0, 482], '渦', 'Vortex'),
  label([B.x - 215, 0, B.z + 8], '束', 'Bundle'),
];

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
  <!-- 創造の現状分析フレームワークの静止画。pd/scripts/build-creation-framework-still.mjs が作る。手で直さない。 -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
${paths.join('\n')}
  </g>
  <g font-family="'Noto Sans JP', 'Hiragino Sans', sans-serif" font-size="22" fill="${ink}" fill-opacity="0.8">
${labels.join('\n')}
  </g>
</svg>
`;
const out = new URL('assets/img/creation-framework-still.svg', root);
writeFileSync(out, svg);
console.log('wrote pd/assets/img/creation-framework-still.svg', paths.length, 'paths');

// PNG：Google Chrome の headless で、同じ SVG を 2 倍で写す（無ければ SVG だけ）。
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (existsSync(chrome)) {
  const dir = mkdtempSync(join(tmpdir(), 'creation-still-'));
  const html = join(dir, 'p.html');
  writeFileSync(html, `<!doctype html><meta charset="utf-8"><style>html,body{margin:0}img{display:block;width:${W}px;height:${H}px}</style><img src="${out.href}">`);
  const png = new URL('assets/img/creation-framework-still.png', root).pathname;
  const res = spawnSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
    `--window-size=${W},${H}`, `--user-data-dir=${join(dir, 'prof')}`, `--screenshot=${png}`, 'file://' + html], { stdio: 'ignore', timeout: 60000 });
  console.log(res.status === 0 ? 'wrote pd/assets/img/creation-framework-still.png' : 'PNG を作れなかった（SVG だけ）');
}
