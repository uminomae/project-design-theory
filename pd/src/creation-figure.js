/**
 * 創造の現状分析の値（場・波・縁・渦・束の入れ子）を検査し、SVG を描く。
 *
 * 受け取る形と、Claude に渡す文は pd/knowledge/research/creation-figure/ にある。
 * 値は、大きい範囲から小さい範囲へ並べた「入れ子」。どの範囲も、同じ五つの段を持つ。
 * 五つの語は、いつもこの順に見せるが、順に進むとは決めない。どの出来事に見えたかは、値の「出来事」が持つ。
 *
 *   check(読み)              → 直してほしい所の一覧（空なら描ける）
 *   missingQuotes(読み, 文章) → 文章に見つからない引用
 *   draw(読み)・drawNarrow(読み) → SVG の文字列。受け取った字は、全部エスケープする
 */
import { esc, FONT, text, widthOf, wrap } from './state-figure.js';

export const STAGES = ['場', '波', '縁', '渦', '束'];
export const SEEN = ['見える', '一部', '読めない'];
export const ORDERS = ['起きた順', '文章の順'];
export const PLACES = ['外2', '外1', '中', '内1', '内2'];   // 大きい範囲から小さい範囲へ
export const MIN_EVENTS = 2, MAX_EVENTS = 7;

const isText = v => typeof v === 'string' && v.trim() !== '';
const isBlank = v => v == null || (typeof v === 'string' && v.trim() === '');
const isObject = v => v != null && typeof v === 'object' && !Array.isArray(v);

/** 一つの範囲を見る。outer は、一つ大きい範囲 */
function checkRange(r, outer) {
  const out = [], events = Array.isArray(r.出来事) ? r.出来事 : [];
  const need = (v, name) => { if (!isText(v)) out.push(`${name}が無い`); };
  const numbers = (v, at, low = 1) => {
    if (!Array.isArray(v) || !v.every(n => Number.isInteger(n) && n >= low && n <= events.length)) out.push(`${at}：出来事の番号が、並べた出来事に無い`);
    else if (!v.length) out.push(`${at}：出来事の番号が無い`);
  };
  need(r.生まれるもの, '生まれるもの');
  need(r.範囲?.時間, '時間の範囲');
  need(r.範囲?.空間, '空間の範囲');
  if (!ORDERS.includes(r.並び)) out.push(`並びは「${ORDERS.join('」か「')}」`);
  if (events.length < MIN_EVENTS || events.length > MAX_EVENTS) out.push(`出来事が ${events.length} 個ある。${MIN_EVENTS}〜${MAX_EVENTS} 個で描く`);
  events.forEach((e, i) => { need(e?.名, `出来事 ${i + 1}：名`); need(e?.引用, `出来事 ${i + 1}：引用`); });
  for (const k of STAGES) {
    const s = r.段?.[k];
    if (!isObject(s)) { out.push(`${k}が無い`); continue; }
    if (!SEEN.includes(s.読み)) { out.push(`${k}：読みは「${SEEN.join('」「')}」のどれか`); continue; }
    if (s.読み !== '見える') need(s.見えない所, `${k}：見えない所`);
    else if (!isBlank(s.見えない所)) out.push(`${k}：見えない所があるのに「見える」になっている`);
    if (s.二つ != null && !(Array.isArray(s.二つ) && s.二つ.every(isText))) { out.push(`${k}：「二つ」の形が違う`); continue; }
    if (s.読み === '読めない') {
      if (!isBlank(s.中身) || s.引用?.length || s.出来事?.length) out.push(`${k}：「読めない」なのに、中身が書いてある`);
      continue;
    }
    need(s.中身, `${k}：中身`);
    need(s.わけ, `${k}：わけ`);
    if (!Array.isArray(s.引用) || !s.引用.length || !s.引用.every(isText)) out.push(`${k}：引用が無い`);
    numbers(s.出来事, k, k === '場' ? 0 : 1);   // 0 は、並べた出来事の前から
    // 縁と渦は、二つが言えないと定義に足りない。渦は、見分けられるものを四つまで並べる
    const max = { 縁: 2, 渦: 4 }[k], n = s.二つ?.length ?? 0;
    if (max && (n > max || (s.読み === '見える' && n < 2))) out.push(`${k}：「二つ」の数が合わない`);
    if (k === '束' && s.次の場 != null && !isText(s.次の場)) out.push('束：次の場の形が違う');
  }
  // 渦は、同じ範囲の縁から立ち上がるものだけを数える。縁より強くは読まない
  const rank = k => SEEN.indexOf(r.段?.[k]?.読み);
  if (rank('縁') >= 0 && rank('渦') >= 0 && rank('渦') < rank('縁')) out.push(`渦：縁が「${r.段.縁.読み}」なのに、渦が「${r.段.渦.読み}」になっている`);
  for (const k of ['終わり方', '収まらない所']) if (!isBlank(r[k]) && !isText(r[k])) out.push(`${k}の形が違う`);
  if (!outer) { if (r.外での姿 != null) out.push('いちばん大きい範囲に「外での姿」がある'); return out; }
  const link = r.外での姿, s = outer.段?.[link?.段];
  if (!isObject(link) || !STAGES.includes(link.段)) out.push('「外での姿」の段が無い');
  else {
    need(link.わけ, '外での姿：わけ');
    if (!Array.isArray(link.出来事) || !link.出来事.length || !link.出来事.every(n => Array.isArray(s?.出来事) && s.出来事.includes(n))) out.push(`外での姿：一つ大きい範囲の「${link.段}」に、その出来事が入っていない`);
  }
  return out;
}

/** 図に描けない所を、読める文で返す。空なら描ける */
export function check(d) {
  if (!isObject(d)) return ['値の形が違う'];
  const all = d.入れ子, out = [];
  if (!Array.isArray(all) || !all.length || !all.every(isObject)) return ['入れ子が無い'];
  const at = all.map(r => PLACES.indexOf(r.位置));
  if (!at.includes(2) || at.some((n, i) => n < 0 || (i && n !== at[i - 1] + 1))) return ['入れ子は「中」を入れて、大きい範囲から順に、間を空けずに並べる'];
  all.forEach((r, i) => out.push(...checkRange(r, all[i - 1]).map(s => `${r.位置}の範囲：${s}`)));
  for (const k of ['小さい側', '大きい側']) if (!isText(d.止めた所?.[k])) out.push(`止めた所：${k}が無い`);
  const more = d.ほかの入れ子 ?? [];
  if (!Array.isArray(more) || more.length > 2 || !more.every(q => isText(q?.範囲) && isText(q?.見えるもの))) out.push('「ほかの入れ子」は、範囲と見えるものの組を二つまで');
  if (!isText(d.気づき)) out.push('気づきが無い');
  if (!Array.isArray(d.次の問い) || !d.次の問い.length || d.次の問い.length > 2 || !d.次の問い.every(isText)) out.push('次の問いは、一つか二つ');
  return out;
}

// 比べる前に、空白とふりがな（《…》・かなだけの括弧）を外す
const plain = s => s.replace(/《[^》]*》|[（(][ぁ-ゖァ-ヺー\s]+[）)]|[｜|\s]/g, '');
const strip = s => plain(s).replace(/^「|」$/g, '').replace(/。$/, '');

/** 引用のうち、読んだ文章に無いもの。Claude が言い換えた引用を見つける */
export function missingQuotes(d, source) {
  const body = plain(source);
  const all = d.入れ子.flatMap(r => [...r.出来事.map(e => e.引用), ...STAGES.flatMap(k => r.段[k].引用 ?? [])]);
  return [...new Set(all.filter(q => !q.split(/…+/).every(t => body.includes(strip(t)))))];
}

/* ---------- 図 ---------- */
const INK = '#0f172a', MID = '#475569', LINE = '#c3ccd8', GRID = '#e6ebf1', SEA = '#1d5f8a', FOAM = '#dbeaf3', DEEP = '#2e3a6e', WARM = '#a04a2a', OFF = '#64748b', PAPER = '#ffffff', PALE = '#f1f5f9';
const PLACE_NAME = { 外2: 'もっと大きい範囲', 外1: '大きい範囲', 中: 'はじめに見た範囲', 内1: '小さい範囲', 内2: 'もっと小さい範囲' };
const WIDE = { w: 1280, left: 28, right: 1252, grid: 500, label: 96, note: 380, fs: 14.5, head: 25, stage: 28, cols: 3, low: 66 };
const NARROW = { w: 430, left: 14, right: 416, grid: 58, label: 58, note: 356, fs: 14, head: 19, stage: 25, cols: 1, low: 42 };

const t = (x, y, s, o = {}) => text(x, y, s, { anchor: 'start', halo: false, ...o });
/** 折り返して置き、次の行の y を返す */
function para(x, y, s, max, size, o = {}) {
  const rows = wrap(s, max, size), step = Math.round(size * 1.42);
  return { svg: rows.map((r, i) => t(x, y + step * i, r, { size, ...o })).join(''), y: y + step * rows.length };
}
/** 続いている番号を、ひとつの帯にまとめる */
function runs(list) {
  const out = [];
  for (const n of [...new Set(list)].sort((a, b) => a - b)) { const l = out.at(-1); if (l && l[1] === n - 1) l[1] = n; else out.push([n, n]); }
  return out;
}
const noteOf = s => (s.読み === '読めない' ? `読めない：${s.見えない所}` : s.読み === '一部' ? `見えない所：${s.見えない所}` : '');
export const titleOf = d => { const n = d.入れ子.find(r => r.位置 === '中').生まれるもの; return `${n.includes('「') ? n : `「${n}」`}は、どう生まれてきたか`; };

/** 一つの範囲を描く。link は、一つ大きい範囲から降りてくる帯の左右と下の端 */
function range(r, top, L, link, inner) {
  const back = [], out = [], narrow = L === NARROW, n = r.出来事.length, main = r.位置 === '中';
  const before = r.段.場.出来事.includes(0) ? 1 : 0, cw = (L.right - L.grid) / (n + before), at = i => L.grid + cw * (i - 1 + before);
  let y = top;
  // 一つ大きい範囲の、どこを開いたものか
  if (link) {
    const q = para(L.grid + 12, y + 30, `大きい範囲では「${r.外での姿.段}」に見える：${r.外での姿.わけ}`, L.right - L.grid - 24, 13.5, { fill: WARM });
    back.push(`<path d="M${link.a},${link.y} L${L.grid},${q.y + 2} H${L.right} L${link.b},${link.y} Z" fill="${WARM}" fill-opacity=".09"/>`);
    out.push(q.svg); y = q.y + 2;
  }
  const cap = narrow ? [para(L.left + 12, y + 46, r.生まれるもの, L.right - L.left - 24, 17, { bold: true, fill: main ? PAPER : INK })] : [], scope = `${r.範囲.時間}　／　${r.範囲.空間}`;
  const capH = narrow ? (() => { const q = para(L.left + 12, cap[0].y + 2, scope, L.right - L.left - 24, 13, { fill: main ? PAPER : MID }); cap.push(q); return q.y - y - 6; })() : 44;
  out.push(`<rect x="${L.left}" y="${y}" width="${L.right - L.left}" height="${capH}" rx="8" fill="${main ? DEEP : PALE}"/>`, t(L.left + 12, y + (narrow ? 22 : 28), PLACE_NAME[r.位置], { size: 13.5, fill: main ? PAPER : MID }));
  if (narrow) out.push(...cap.map(q => q.svg));
  else out.push(t(L.left + 148, y + 29, r.生まれるもの, { size: 18, bold: true, fill: main ? PAPER : INK }), t(L.right - 12, y + 28, scope, { size: 14, fill: main ? PAPER : MID, anchor: 'end' }));
  y += capH;
  // 出来事。狭い画面では、番号だけを列の頭に置く
  const order = r.並び === '起きた順' ? '起きた順 →' : '文章に出てくる順 →';
  if (narrow) {
    let x = L.left + 12, yy = y + 24;
    r.出来事.forEach((e, i) => { const s = `${i + 1} ${e.名}`, wd = widthOf(s, 13); if (i && x + wd > L.right - 12) { x = L.left + 12; yy += 19; } out.push(t(x, yy, s, { size: 13, fill: MID })); x += wd + 14; });
    y = yy + 25;
    if (before) out.push(t(at(0) + cw / 2, y + 12, '前から', { size: 12, fill: MID, anchor: 'middle' }));
    r.出来事.forEach((_, i) => out.push(t(at(i + 1) + cw / 2, y + 12, String(i + 1), { size: 13, bold: true, anchor: 'middle' })));
    y += 20;
  } else {
    out.push(t(L.label, y + 28, order, { size: 13.5, fill: MID }));
    if (before) out.push(t(at(0) + 8, y + 28, '前から', { size: 13.5, fill: MID }));
    const hs = r.出来事.map((e, i) => para(at(i + 1) + 8, y + 28, `${i + 1} ${e.名}`, cw - 14, 13.5, { bold: true }));
    out.push(...hs.map(q => q.svg)); y = Math.max(...hs.map(q => q.y)) - 4;
  }
  const gridTop = y, link2 = inner?.外での姿, strip = link2 && [at(Math.min(...link2.出来事)), at(Math.max(...link2.出来事)) + cw];
  let from = y;
  for (const k of STAGES) {
    const s = r.段[k], start = y, off = s.読み === '読めない', part = s.読み === '一部', words = [];
    const pair = (s.二つ?.length ?? 0) >= 2 && !off ? s.二つ.join(k === '縁' ? ' ⇄ ' : '＋') : '';
    let q = { y: y + (narrow ? 62 : 24) };
    for (const [v, size, o] of [[pair, L.fs, { bold: true, fill: SEA }], [s.中身, L.fs, {}], [s.次の場 && !off ? `次の場：${s.次の場}` : '', 13.5, { bold: true, fill: SEA }], [noteOf(s), 13.5, { fill: off ? OFF : WARM }]]) if (!isBlank(v)) { q = para(L.label, q.y, v, L.note, size, o); words.push(q.svg); }
    const h = Math.max(L.low, q.y - start + (narrow ? 0 : 2)), by = start + 9, bh = narrow ? 30 : h - 18, mid = by + bh / 2 + 5;
    out.push(`<path d="M${L.left},${start} H${L.right}" stroke="${LINE}"/>`, t(L.left + 8, start + (narrow ? 34 : 38), k, { size: L.stage, bold: true, fill: off ? '#94a3b8' : DEEP }), ...words);
    if (off) out.push(`<rect x="${L.grid + 4}" y="${by}" width="${L.right - L.grid - 8}" height="${bh}" rx="8" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 7"/>`, t((L.grid + L.right) / 2, mid, '読めない', { size: 14, fill: OFF, anchor: 'middle' }));
    else for (const [a, b] of runs(s.出来事)) {
      const x = at(a) + 4, bw = cw * (b - a + 1) - 8;
      out.push(`<rect x="${x}" y="${by}" width="${bw}" height="${bh}" rx="8" fill="${part ? FOAM : SEA}" stroke="${SEA}" stroke-width="2"${part ? ' stroke-dasharray="9 5"' : ''}/>`);
      if (bw > 38) out.push(t(x + bw / 2, mid, s.読み, { size: bw > 50 ? 13.5 : 12, bold: true, fill: part ? INK : PAPER, anchor: 'middle' }));
    }
    if (link2?.段 === k) { from = start; for (const [a, b] of runs(link2.出来事)) out.push(`<rect x="${at(a) + 1}" y="${by - 4}" width="${cw * (b - a + 1) - 2}" height="${bh + 8}" rx="11" fill="none" stroke="${WARM}" stroke-width="3"/>`); }
    y = start + h;
  }
  const lines = []; for (let i = 0; i <= n + before; i++) lines.push(`<path d="M${L.grid + cw * i},${gridTop} V${y}" stroke="${GRID}"/>`);
  if (strip) back.push(`<rect x="${strip[0]}" y="${from + 12}" width="${strip[1] - strip[0]}" height="${y - from - 12}" fill="${WARM}" fill-opacity=".09"/>`);
  out.push(`<path d="M${L.left},${y} H${L.right}" stroke="${LINE}"/>`);
  let end = y;
  const rest = [[r.終わり方, '終わり方'], [r.収まらない所, 'どの段にも収まらない所']].filter(([v]) => !isBlank(v));
  // 下へ開く帯と字が重ならないよう、左の欄に置く
  if (rest.length) { let q = { y: y + 24 }; for (const [v, name] of rest) { q = para(narrow ? L.left + 12 : L.label, q.y, `${name}：${v}`, narrow ? L.right - L.left - 24 : L.note, 13.5, { fill: INK }); out.push(q.svg); } end = q.y - 8; }
  return { svg: [...lines, ...back, ...out].join('\n'), y: end, link: strip && { a: strip[0], b: strip[1], y } };
}

/** 終わりの箱：止めた所・ほかの入れ子・気づきと次の問い */
function foot(d, top, L) {
  const W = L.right - L.left, w = (W - 20 * (L.cols - 1)) / L.cols, boxes = [
    ['入れ子を止めた所', [`大きい側：${d.止めた所.大きい側}`, `小さい側：${d.止めた所.小さい側}`], false],
    ['ほかの入れ子', (d.ほかの入れ子 ?? []).map(q => `${q.範囲}：${q.見えるもの}`), false],
    ['気づき　→　次の問い', [d.気づき, ...d.次の問い.map(q => `→ ${q}`)], true]].filter(([, rows]) => rows.length);
  const bw = L.cols === 1 ? w : (W - 20 * (boxes.length - 1)) / boxes.length, out = [];
  const made = boxes.map(([name, rows, hot]) => (x, y0) => {
    const p = [t(x + 14, y0 + 26, name, { size: 15, bold: true, fill: hot ? WARM : INK })]; let y = y0 + 50;
    for (const r of rows) { const q = para(x + 14, y, r, bw - 28, 14, { fill: r.startsWith('→ ') ? WARM : INK }); p.push(q.svg); y = q.y + 5; }
    return { svg: p.join(''), h: y - y0 - 4, hot };
  });
  const box = (x, y, h, hot) => `<rect x="${x}" y="${y}" width="${bw}" height="${h}" rx="8" fill="${PAPER}" stroke="${hot ? WARM : LINE}" stroke-width="1.5"/>`;
  let y = top;
  if (L.cols === 1) for (const f of made) { const q = f(L.left, y); out.push(box(L.left, y, q.h, q.hot), q.svg); y += q.h + 12; }
  else { const all = made.map((f, i) => f(L.left + i * (bw + 20), y)), h = Math.max(...all.map(q => q.h)); all.forEach((q, i) => out.push(box(L.left + i * (bw + 20), y, h, q.hot), q.svg)); y += h + 12; }
  return { svg: out.join('\n'), y };
}

function render(d, L) {
  const title = titleOf(d), narrow = L === NARROW, out = [], h = para(L.left, narrow ? 32 : 42, title, narrow ? L.right - L.left : 920, L.head, { bold: true });
  out.push(h.svg);
  const say = '当てはめは Claude の読みで、正解ではありません';
  if (narrow) out.push(t(L.left, h.y - 2, say, { size: 12.5, fill: MID })); else out.push(t(L.right, 42, say, { size: 13.5, fill: MID, anchor: 'end' }));
  let y = h.y + (narrow ? 12 : -6), link = null;
  d.入れ子.forEach((r, i) => {
    const q = range(r, link ? Math.max(y, link.y + 6) : y, L, link, d.入れ子[i + 1]);
    out.push(q.svg); link = q.link ?? null; y = q.y;
  });
  const f = foot(d, y + 20, L);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${L.w} ${Math.ceil(f.y + 6)}" font-family="${FONT}" role="img" aria-label="${esc(title)}。${esc(d.入れ子.map(r => `${PLACE_NAME[r.位置]}「${r.生まれるもの}」`).join('、'))}"><rect width="${L.w}" height="${Math.ceil(f.y + 6)}" fill="${PAPER}"/>${out.join('\n')}${f.svg}</svg>`;
}
/** 広い画面の図。check を通した値だけを渡す */
export const draw = d => render(d, WIDE);
/** 狭い画面の図。列の頭は番号だけにし、言葉は帯の下に置く */
export const drawNarrow = d => render(d, NARROW);
