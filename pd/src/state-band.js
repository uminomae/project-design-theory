/**
 * 五つの値の帯の図。場面を横に、恐れ・囚われ・耐性・圧・支えを縦に並べ、値を 0〜10 の幅で見せる（2027-01-02・#304）。
 * 受け取るのは「心の状態遷移を描く」の読みに、欄「五つの幅」を足したもの。場面ごとに、値の名 → 三回の読みの [始め, 終わり]（読めない回は null）と、根拠を持つ。
 * 図は値だけを見せる。状態の名前は、幅の真ん中から付けた近い目印で、線引きをまたぐと替わる。
 *
 *   checkBand(読み)        → 直してほしい所の一覧（空なら描ける）
 *   drawBand(読み, 幅)     → SVG。mini は、字を省いた小さな図
 *   nearName(読み, 番目)   → 三回の名前を、多い順に「か」でつないだもの
 */
import { esc, FONT, INK, LINE, MID, NAVY, NO_NAME, PROPS, text, UNREAD, widthOf, wrap } from './state-figure.js';

const BAND = '#b9c3e6', READS = 3;
const isRange = a => Array.isArray(a) && a.length === 2 && a.every(Number.isInteger) && a[0] >= 0 && a[0] <= a[1] && a[1] <= 10;
const mid = a => a && (a[0] + a[1]) / 2;

export function checkBand(d) {
  const out = [], rows = d.五つの幅;
  if (!Array.isArray(rows) || rows.length !== d.場面.length) return ['「五つの幅」の数が、場面の数と合わない'];
  rows.forEach((s, i) => PROPS.forEach(p => {
    const v = s[p];
    if (!Array.isArray(v) || v.length !== READS || !v.every(a => a === null || isRange(a))) out.push(`場面 ${i + 1} の「${p}」は、0〜10 の幅か null を ${READS} つ`);
  }));
  return out;
}

/** 三回の平均の幅。二回以上が読めなければ null */
export function meanOf(reads) {
  const ok = reads.filter(Boolean);
  return ok.length < 2 ? null : [0, 1].map(j => ok.reduce((n, a) => n + a[j], 0) / ok.length);
}

/** 一回分の幅から付ける、近い名前。線引きは knowledge/research/state-figure/GALLERY-REREAD.md に、読ませる前に書いたもの */
function nameOnce(s, k) {
  const [hold, bear, press] = ['囚われ', '耐性', '圧'].map(p => mid(s[p][k]));
  if (hold === null || bear === null || press === null) return UNREAD;
  if (hold >= 7) return '守っている';
  if (press <= 2.5) return 'いつも通り';
  return press - bear >= 3 ? NO_NAME : press - bear >= -1 ? '揺れている' : '抱えている';
}
export function nearName(d, i) {
  const n = new Map();
  for (let k = 0; k < READS; k++) { const s = nameOnce(d.五つの幅[i], k); n.set(s, (n.get(s) ?? 0) + 1); }
  return [...n].sort((a, b) => b[1] - a[1]).map(([s]) => s).join('か');
}

export const say = m => m ? m.map(v => String(Math.round(v * 10) / 10)).join('〜') : UNREAD;

export function drawBand(d, W = 960, { mini = false } = {}) {
  const N = d.場面.length, L = mini ? 0 : 58, H = mini ? 92 : 76, GAP = mini ? 18 : 18, size = 14, step = 19;
  const cw = (W - L) / N, x = n => L + cw * (n + .5), rows = s => wrap(s, cw - 8, size);
  const heads = mini ? [] : d.場面.map(s => rows(s.名)), nears = mini ? [] : d.場面.map((_, i) => rows(nearName(d, i)));
  const most = a => Math.max(0, ...a.map(r => r.length));
  const top = mini ? GAP : 30 + most(heads) * step, end = top + PROPS.length * (H + GAP), half = Math.min(14, cw * .22);
  let o = '';
  heads.forEach((h, n) => {
    o += text(x(n), 15, String(n + 1), { size, fill: MID, halo: false }) + h.map((l, j) => text(x(n), 34 + j * step, l, { size, bold: true, halo: false })).join('');
  });
  PROPS.forEach((p, r) => {
    const base = top + r * (H + GAP) + H, y = v => base - v * H / 10;
    if (!mini) o += text(0, y(5) + 5, p, { size, bold: true, anchor: 'start', halo: false });
    for (const v of mini ? [0] : [0, 5, 10]) o += `<line x1="${L}" x2="${W}" y1="${y(v)}" y2="${y(v)}" stroke="${LINE}"${v === 5 ? ' stroke-dasharray="2 5"' : ''}/>`;
    const means = d.五つの幅.map(s => meanOf(s[p]));
    let run = [];
    const flush = () => {
      const up = run.flatMap(([n, m]) => [[x(n) - half, y(Math.max(m[1], m[0] + .4))], [x(n) + half, y(Math.max(m[1], m[0] + .4))]]);
      const down = run.flatMap(([n, m]) => [[x(n) - half, y(m[0])], [x(n) + half, y(m[0])]]).reverse();
      if (run.length) o += `<path d="M${[...up, ...down].map(q => q.map(v => v.toFixed(1)).join(' ')).join('L')}Z" fill="${mini ? NAVY : BAND}"/>`;
      run = [];
    };
    means.forEach((m, n) => m ? run.push([n, m]) : flush());
    flush();
    if (mini) return;
    means.forEach((m, n) => {
      if (!m) { o += text(x(n), y(5) + 5, UNREAD, { size: Math.min(size, Math.floor((cw - 4) / widthOf(UNREAD, 1))), fill: MID }); return; }
      d.五つの幅[n][p].forEach((a, k) => {
        if (a) o += `<line x1="${x(n) + (k - 1) * 6}" x2="${x(n) + (k - 1) * 6}" y1="${y(a[0])}" y2="${y(a[1])}" stroke="${NAVY}" stroke-width="2" stroke-linecap="round"/>`;
      });
    });
  });
  const tall = mini ? end : end + 34 + most(nears) * step;
  if (!mini) o += text(0, end + 12, '近い名前（値から付けた目印）', { size, fill: MID, anchor: 'start', halo: false })
    + nears.map((a, n) => a.map((l, j) => text(x(n), end + 36 + j * step, l, { size, halo: false })).join('')).join('');
  const alt = `${d.人}の五つの値。` + d.場面.map((s, i) => `${i + 1} ${s.名}：` + PROPS.map(p => `${p} ${say(meanOf(d.五つの幅[i][p]))}`).join('、')).join('。');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${Math.ceil(tall)}" role="img" aria-label="${esc(alt)}" font-family="${FONT}" fill="${INK}">${o}</svg>`;
}
