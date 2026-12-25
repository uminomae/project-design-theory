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
// 形は src/ui/hero-stage-words-figure.mjs に置き、HOME で回す図（src/ui/hero-stage-words-preview.js・three.js）と同じものを使う。
//   → 回す図に渡す段階の値も、ここで pd/src/ui/hero-stage-words-data.mjs に書く。
import { readFileSync, writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { createFigure, W, H } from '../src/ui/hero-stage-words-figure.mjs';

const root = new URL('..', import.meta.url);
const words = JSON.parse(readFileSync(new URL('knowledge/research/mind-state-words/mind-state-words.json', root)));
const circle = JSON.parse(readFileSync(new URL('reader/self-stage-circle.json', root)));

// 自他と認知の円の stages は 1（出発点）から 6 の十。表の九つは 2 から 6 に、順に当たる。
// 図の字は短い名だけにし、表の名に添えた括弧は落とす。
const stages = words.stages.map((s, i) => ({ ...s, ja: s.ja.replace(/（.*）$/, ''), ...pick(circle.stages[i + 1]) }));
function pick(c) { return { phi: c.phi, psi: c.psi }; }
if (stages.length !== 9 || circle.stages.length !== 10) throw new Error('段階の数が九・十でない');
writeFileSync(new URL('src/ui/hero-stage-words-data.mjs', root), `// 段階の名と、自己の帯の両端（度）。pd/scripts/build-stage-words-still.mjs が作る。手で直さない。
export const STAGES = [
${stages.map(s => `    { ja: '${s.ja}', phi: ${s.phi}, psi: ${s.psi} },`).join('\n')}
];
`);

const { lines: L, labels: T, to } = createFigure(stages);
const r = n => Math.round(n * 10) / 10;
const ink = '#0f172a', gold = '#8a7040';
const paths = L.map(l => {
  const d = l.pts.map((p, i) => { const [x, y] = to(p); return (i ? 'L' : 'M') + r(x) + ' ' + r(y); }).join(' ');
  return `    <path d="${d}" stroke="${l.gold ? gold : ink}" stroke-opacity="${r(l.a * 100) / 100}" stroke-width="${l.w}"${l.dash ? ' stroke-dasharray="4 3"' : ''}/>`;
});
const labels = T.map(l => {
  const [x, y] = to(l.pos);
  return `    <text x="${r(x)}" y="${r(y)}"${l.end ? ' text-anchor="end"' : ''}${l.a === 0.75 ? '' : ` fill-opacity="${l.a}"`}>${l.text}</text>`;
});
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
  <!-- 段階を主題にした図の静止画の案。pd/scripts/build-stage-words-still.mjs が作る。手で直さない。 -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
${paths.join('\n')}
  </g>
  <g font-family="'Noto Sans JP', 'Hiragino Sans', sans-serif" font-size="13" fill="${ink}" fill-opacity="0.75">
${labels.join('\n')}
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
