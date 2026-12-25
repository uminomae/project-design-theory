// pjdhiro の仮説の図「二つのスイッチと、プルチックの感情の輪」を描く。
// 使い方：node pd/scripts/build-plutchik-two-switches.mjs
//   → pd/assets/img/plutchik-two-switches-hypothesis.jpg（2048×2048。Google Chrome の headless で写し、sips で JPEG にする）
//
// 何を描くか：
//   ・プルチックの八つの基本の感情を円に並べ、隣り合う二つの混ざりを間に置く（訳語は Plutchik 2001 とウィキペディア日本語版の図。
//     anticipation は本文に合わせて予期、disappointment は原典に合わせて失望、acceptance は原典の基本の感情の名に合わせて受容）。
//   ・二つのスイッチの軸は、混ざりの向かい合う組を通す（2026-12-13）：攻撃性と畏敬を通る赤い軸が生存の信号（闘争と逃避）、
//     愛と自責感を通る緑の軸が信頼の信号（信頼と嫌悪）。混ざりのほかの二組（楽観主義と失望・忍従と軽蔑）は点線。
//   ・悪と弱（心が防衛したいもの）、ゆるし（感謝と謝罪）、救い、体の内側から湧く信号（内受容感覚）＝スイッチ、は前の図のまま。
// 使う所：心の現状分析手法・信頼とは・Love駆動開発（英語版）。図を変えたら、三つのページの図の代わりの文と、軸を言う本文もそろえる。
import { writeFileSync, existsSync, mkdtempSync } from 'node:fs';
import { spawnSync } from 'node:child_process';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const root = new URL('..', import.meta.url);
const W = 1024, H = 1024;
const C = { x: 512, y: 455 }, R = 228;
const RED = '#CF4434', GREEN = '#2E8B4A', GRAY = '#555', OLIVE = '#7A6A3A';
const r = (v) => Math.round(v * 10) / 10;
const at = (deg, rad = R) => ({ x: C.x + rad * Math.cos(deg * Math.PI / 180), y: C.y - rad * Math.sin(deg * Math.PI / 180) });

// 基本の八つ（角度は上が 90°）
const basics = [
  ['喜び', 90, '#FFE15A', '#222'], ['受容', 45, '#8CDB78', '#222'], ['恐れ', 0, '#2E8B3A', '#fff'],
  ['驚き', -45, '#4A90D9', '#fff'], ['悲しみ', -90, '#2B3AA6', '#fff'], ['嫌悪', -135, '#B54FC9', '#fff'],
  ['怒り', 180, '#D3382E', '#fff'], ['予期', 135, '#F0913A', '#222'],
];
// 混ざり（隣り合う二つの間）。axis：その語を通る軸の色
const dyads = [
  ['愛', 67.5, GREEN], ['忍従', 22.5], ['畏敬', -22.5, RED], ['失望', -67.5],
  ['自責感', -112.5, GREEN], ['軽蔑', -157.5], ['攻撃性', 157.5, RED], ['楽観主義', 112.5],
];

const line = (a, b, attrs) => `<line x1="${r(a.x)}" y1="${r(a.y)}" x2="${r(b.x)}" y2="${r(b.y)}" ${attrs}/>`;
const halo = 'paint-order="stroke" stroke="#FDFCF8" stroke-width="5" stroke-linejoin="round"';
const out = [];

// 円の帯
out.push(`<circle cx="${C.x}" cy="${C.y}" r="${R}" fill="none" stroke="#D9D9D3" stroke-width="15"/>`);
// 点線：混ざりのほかの二組
for (const deg of [112.5, 22.5]) out.push(line(at(deg, R + 22), at(deg + 180, R + 22), 'stroke="#999" stroke-width="1.4" stroke-dasharray="6 6"'));
// 生存の信号の軸（攻撃性 157.5° と 畏敬 -22.5° を通る）
const sA = at(157.5, 420), sB = at(-22.5, 420);
out.push(line(C, sA, `stroke="${RED}" stroke-width="3.2" marker-end="url(#ar)"`));
out.push(line(C, sB, `stroke="${RED}" stroke-width="3.2" marker-end="url(#ar)"`));
// 信頼の信号の軸（愛 67.5° と 自責感 -112.5° を通る）
const tA = at(67.5, 340), tB = at(-112.5, 340);
out.push(line(C, tA, `stroke="${GREEN}" stroke-width="3.2" marker-end="url(#ag)"`));
out.push(line(C, tB, `stroke="${GREEN}" stroke-width="3.2" marker-end="url(#ag)"`));

// 中心の重なり
out.push(`<circle cx="${C.x}" cy="${C.y}" r="24" fill="none" stroke="${OLIVE}" stroke-width="1.3" stroke-dasharray="3 3"/>`);

// 悪と弱
out.push(`<text x="512" y="326" text-anchor="middle" font-size="13" fill="${GRAY}" ${halo}>悪さと弱さ：心が防衛したいもの</text>`);
out.push(`<text x="440" y="398" text-anchor="middle" font-size="62" font-weight="700" fill="${RED}" fill-opacity="0.2">悪</text>`);
out.push(`<text x="590" y="398" text-anchor="middle" font-size="62" font-weight="700" fill="${GREEN}" fill-opacity="0.2">弱</text>`);
out.push(`<text x="512" y="502" text-anchor="middle" font-size="13.5" fill="${OLIVE}" ${halo}>二つは同時に働き、</text>`);
out.push(`<text x="512" y="521" text-anchor="middle" font-size="13.5" fill="${OLIVE}" ${halo}>入り込み合い、取り違えられる</text>`);

// 混ざりの語
for (const [w, deg, col] of dyads) {
  const p = at(deg);
  out.push(col
    ? `<text x="${r(p.x)}" y="${r(p.y + 6)}" text-anchor="middle" font-size="16" font-weight="700" fill="${col}" ${halo.replace('5', '7')}>${w}</text>`
    : `<text x="${r(p.x)}" y="${r(p.y + 5)}" text-anchor="middle" font-size="13" fill="${GRAY}" ${halo}>${w}</text>`);
}
// 基本の八つ
for (const [w, deg, fill, ink, sub] of basics) {
  const p = at(deg);
  out.push(`<circle cx="${r(p.x)}" cy="${r(p.y)}" r="37" fill="${fill}" stroke="#333" stroke-width="1.5"/>`);
  out.push(`<text x="${r(p.x)}" y="${r(p.y + (sub ? 0 : 6))}" text-anchor="middle" font-size="16" font-weight="700" fill="${ink}">${w}</text>`);
  if (sub) out.push(`<text x="${r(p.x)}" y="${r(p.y + 17)}" text-anchor="middle" font-size="10" fill="${ink}">${sub}</text>`);
}

// 軸の端の名前
out.push(`<text x="${r(sA.x - 14)}" y="${r(sA.y - 10)}" text-anchor="middle" font-size="18" font-weight="700" fill="${RED}">闘争</text>`);
out.push(`<text x="${r(sB.x + 6)}" y="${r(sB.y + 34)}" text-anchor="middle" font-size="18" font-weight="700" fill="${RED}">逃避</text>`);
out.push(`<text x="${r(tA.x + 14)}" y="${r(tA.y - 8)}" text-anchor="start" font-size="18" font-weight="700" fill="${GREEN}">信頼（好意）</text>`);
out.push(`<text x="${r(tB.x - 10)}" y="${r(tB.y + 30)}" text-anchor="middle" font-size="18" font-weight="700" fill="${GREEN}">嫌悪</text>`);

// 二つの信号の名前
out.push(`<text x="60" y="160" font-size="18" font-weight="700" fill="${RED}">生存の信号</text>`);
out.push(`<text x="60" y="184" font-size="13.5" fill="${RED}">闘争と逃避</text>`);
out.push(`<text x="985" y="712" text-anchor="end" font-size="18" font-weight="700" fill="${GREEN}">信頼の信号</text>`);
out.push(`<text x="985" y="736" text-anchor="end" font-size="13.5" fill="${GREEN}">信頼と嫌悪のような</text>`);
out.push(`<text x="985" y="756" text-anchor="end" font-size="13.5" fill="${GREEN}">快・不快の精神的な信号</text>`);

// 救い、ゆるし
out.push(`<text x="860" y="285" text-anchor="middle" font-size="64" font-weight="700" fill="${GREEN}" fill-opacity="0.18">救</text>`);
out.push(`<text x="860" y="316" text-anchor="middle" font-size="13" fill="${GREEN}" fill-opacity="0.75">救い</text>`);
out.push(`<text x="140" y="640" text-anchor="middle" font-size="58" font-weight="700" fill="${RED}" fill-opacity="0.18">赦・謝</text>`);
out.push(`<text x="140" y="672" text-anchor="middle" font-size="13" fill="${RED}" fill-opacity="0.8">ゆるし（感謝と謝罪）</text>`);
out.push(`<text x="140" y="692" text-anchor="middle" font-size="12" fill="${GRAY}">防衛でなく、健全な感情処理として</text>`);

// 体の内側から湧く信号
out.push(`<rect x="75" y="868" width="874" height="86" rx="9" fill="#F3EEE3" stroke="#E0D7C4"/>`);
out.push(`<text x="512" y="900" text-anchor="middle" font-size="17" font-weight="700" fill="#6B5A35">体の内側から湧く信号（内受容感覚） ＝ スイッチ</text>`);
out.push(`<text x="512" y="934" text-anchor="middle" font-size="13.5" fill="#6B5A35">快いか不快か、落ち着いているか高ぶっているか、の大まかな感じとして、言葉になる前に届く</text>`);
for (const [x, y2] of [[250, 806], [512, 738], [700, 806]]) out.push(line({ x, y: 864 }, { x, y: y2 }, 'stroke="#8A8A80" stroke-width="1.4" marker-end="url(#au)"'));
out.push(`<text x="716" y="836" font-size="13.5" fill="${GRAY}">感情の言葉は、あとから当たる名前</text>`);

// 出典
out.push(`<text x="990" y="984" text-anchor="end" font-size="10.5" fill="#888">円の配置と言葉：Plutchik (2001)／訳語：ウィキペディア日本語版の図による（anticipation は本文に合わせて予期、disappointment と acceptance は原典に合わせて失望・受容）</text>`);
out.push(`<text x="990" y="1004" text-anchor="end" font-size="10.5" fill="#888">悪さと弱さ・ゆるし（感謝と謝罪）と救い：pjdhiro が新田信也の精神分析統合理論から受け取った見方</text>`);

const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" font-family="'Hiragino Sans','Hiragino Kaku Gothic ProN',sans-serif">
<defs>
  <marker id="ar" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="${RED}"/></marker>
  <marker id="ag" viewBox="0 0 10 10" refX="2" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="${GREEN}"/></marker>
  <marker id="au" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="12" markerHeight="12" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,1 L10,5 L0,9 z" fill="#8A8A80"/></marker>
</defs>
<rect width="${W}" height="${H}" fill="#FDFCF8"/>
<text x="512" y="44" text-anchor="middle" font-size="30" font-weight="800" fill="#222">仮説：二つのスイッチと、プルチックの感情の輪</text>
<text x="512" y="76" text-anchor="middle" font-size="15" fill="#777">意識の信号（生存と信頼）と感情の言葉を重ねてみる、pjdhiro の試みの一つ</text>
${out.join('\n')}
</svg>`;

const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome';
if (!existsSync(chrome)) { console.error('Google Chrome が無い'); process.exit(1); }
const dir = mkdtempSync(join(tmpdir(), 'plutchik-'));
const html = join(dir, 'p.html');
writeFileSync(html, `<!doctype html><meta charset="utf-8"><style>html,body{margin:0}svg{display:block}</style>${svg}`);
const png = join(dir, 'p.png');
const res = spawnSync(chrome, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--force-device-scale-factor=2',
  `--window-size=${W},${H}`, `--user-data-dir=${join(dir, 'prof')}`, `--screenshot=${png}`, 'file://' + html], { stdio: 'ignore' });
if (res.status !== 0 || !existsSync(png)) { console.error('写せなかった'); process.exit(1); }
const jpg = new URL('assets/img/plutchik-two-switches-hypothesis.jpg', root).pathname;
const s = spawnSync('sips', ['-s', 'format', 'jpeg', '-s', 'formatOptions', '90', png, '--out', jpg], { stdio: 'ignore' });
console.log(s.status === 0 ? 'wrote pd/assets/img/plutchik-two-switches-hypothesis.jpg' : 'JPEG にできなかった');
