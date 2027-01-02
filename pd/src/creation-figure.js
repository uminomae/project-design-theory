/**
 * 創造の現状分析の値（場・波・縁・渦・束の入れ子）を検査し、SVG を描く。
 *
 * 受け取る形と、Claude に渡す文は pd/knowledge/research/creation-figure/ にある。
 * 値は、大きい範囲から小さい範囲へ並べた「入れ子」。どの範囲も、同じ五つの段を持つ。
 * 横は五つの段で、左から右へ時間も進む。縦は、揺れているもの（だれ）ごとの行。同じものは、段が進んでも同じ高さと同じ色にいる。
 * 狭い画面では、段を上から下へ並べる。
 *
 *   check(読み)              → 直してほしい所の一覧（空なら描ける）
 *   missingQuotes(読み, 文章) → 文章に見つからない引用
 *   draw(読み)・drawNarrow(読み) → SVG の文字列。受け取った字は、全部エスケープする
 */
import { esc, FONT, text, widthOf, wrap } from './state-figure.js';

export const STAGES = ['場', '波', '縁', '渦', '束'];
export const SEEN = ['見える', '一部', '読めない'];
export const PLACES = ['外2', '外1', '中', '内1', '内2'];   // 大きい範囲から小さい範囲へ
export const MIN_EVENTS = 2, MAX_EVENTS = 7, MAX_LANES = 4;
const SIDED = { 波: 1, 縁: 2 };   // 揺れているものごとに書く段と、要る数

const isText = v => typeof v === 'string' && v.trim() !== '';
const isBlank = v => v == null || (typeof v === 'string' && v.trim() === '');
const isObject = v => v != null && typeof v === 'object' && !Array.isArray(v);
const quotesOf = s => (s?.側 ? s.側.map(a => a.引用) : [s?.引用]).filter(isText);

/** 一つの範囲を見る。outer は、一つ大きい範囲 */
function checkRange(r, outer, quotes) {
  const out = [], events = Array.isArray(r.出来事) ? r.出来事 : [], who = Array.isArray(r.だれ) ? r.だれ : [];
  const need = (v, name) => { if (!isText(v)) out.push(`${name}が無い`); };
  need(r.生まれるもの, '生まれるもの');
  need(r.範囲?.時間, '時間の範囲');
  need(r.範囲?.空間, '空間の範囲');
  if (events.length < MIN_EVENTS || events.length > MAX_EVENTS) out.push(`出来事が ${events.length} 個ある。${MIN_EVENTS}〜${MAX_EVENTS} 個で書く`);
  events.forEach((e, i) => need(e, `出来事 ${i + 1}`));
  if (!Array.isArray(r.だれ) || who.length > MAX_LANES || !who.every(isText)) out.push(`「だれ」は、揺れているものの名を ${MAX_LANES} つまで`);
  for (const k of STAGES) {
    const s = r.段?.[k], sided = SIDED[k];
    if (!isObject(s)) { out.push(`${k}が無い`); continue; }
    if (!SEEN.includes(s.読み)) { out.push(`${k}：読みは「${SEEN.join('」「')}」のどれか`); continue; }
    if (s.読み !== '見える') need(s.見えない所, `${k}：見えない所`);
    // 束は、似た渦が周囲でもいくつも起きていれば「見える」。影響し合いが読めないことは、見えない所に残す
    else if (k !== '束' && !isBlank(s.見えない所)) out.push(`${k}：見えない所があるのに「見える」になっている`);
    if (s.読み === '読めない') {
      if (!isBlank(s.中身) || !isBlank(s.引用) || s.側?.length || s.出来事?.length) out.push(`${k}：「読めない」なのに、中身が書いてある`);
      continue;
    }
    // 0 は、並べた出来事の前から。場だけが使う
    if (!Array.isArray(s.出来事) || !s.出来事.length || !s.出来事.every(n => Number.isInteger(n) && n >= (k === '場' ? 0 : 1) && n <= events.length)) out.push(`${k}：出来事の番号が、並べた出来事に無い`);
    if (!sided) {
      for (const f of [...(k === '場' ? ['名'] : []), '中身', ...(quotes ? ['引用'] : [])]) need(s[f], `${k}：${f}`);
      if (k === '束') for (const f of ['名', '次の場']) if (!isBlank(s[f]) && !isText(s[f])) out.push(`束：${f}の形が違う`);
      continue;
    }
    const side = Array.isArray(s.側) && s.側.every(isObject) ? s.側 : [];
    if (side.length < (s.読み === '見える' ? sided : 1)) out.push(`${k}：「側」は ${sided} つ以上要る`);
    if (new Set(side.map(a => a.だれ)).size < side.length) out.push(`${k}：同じものが二度書いてある`);
    for (const a of side) {
      if (!Number.isInteger(a.だれ) || a.だれ < 1 || a.だれ > who.length) out.push(`${k}：「だれ」の番号が、並べた名に無い`);
      need(a.中身, `${k}：中身`);
      if (quotes) need(a.引用, `${k}：引用`);
    }
  }
  // 渦は、その前に波と縁があるものだけを数える。どちらよりも強くは読まない
  const rank = k => SEEN.indexOf(r.段?.[k]?.読み);
  for (const k of ['波', '縁']) if (rank(k) >= 0 && rank('渦') >= 0 && rank('渦') < rank(k)) out.push(`渦：${k}が「${r.段[k].読み}」なのに、渦が「${r.段.渦.読み}」になっている`);
  // 段は重なってよいが、始まりの順は逆にならない
  const starts = STAGES.map(k => [k, Math.min(...[r.段?.[k]?.出来事].flat().filter(Number.isInteger))]).filter(([, n]) => Number.isFinite(n));
  starts.forEach(([k, n], i) => { if (i && n < starts[i - 1][1]) out.push(`${k}が、${starts[i - 1][0]}より先に始まっている。範囲が混ざっていないか、読みが定義に合うかを見直す`); });
  if (!isBlank(r.収まらない所) && !isText(r.収まらない所)) out.push('収まらない所の形が違う');
  if (!outer) { if (r.外での姿 != null) out.push('いちばん大きい範囲に「外での姿」がある'); }
  else if (!STAGES.includes(r.外での姿)) out.push('「外での姿」の段が無い');
  else if (outer.段?.[r.外での姿]?.読み === '読めない') out.push(`外での姿：一つ大きい範囲の「${r.外での姿}」は読めない`);
  return out;
}

/** 図に描けない所を、読める文で返す。空なら描ける。quotes を false にすると、引用の有無だけは見ない（引用を載せないギャラリー） */
export function check(d, { quotes = true } = {}) {
  if (!isObject(d)) return ['値の形が違う'];
  const all = d.入れ子, out = [];
  if (!Array.isArray(all) || !all.length || !all.every(isObject)) return ['入れ子が無い'];
  const at = all.map(r => PLACES.indexOf(r.位置));
  if (!at.includes(2) || at.some((n, i) => n < 0 || (i && n !== at[i - 1] + 1))) return ['入れ子は「中」を入れて、大きい範囲から順に、間を空けずに並べる'];
  all.forEach((r, i) => out.push(...checkRange(r, all[i - 1], quotes).map(s => `${r.位置}の範囲：${s}`)));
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
  const all = d.入れ子.flatMap(r => STAGES.flatMap(k => quotesOf(r.段[k])));
  return [...new Set(all.filter(q => !q.split(/…+/).every(t => body.includes(strip(t)))))];
}

/* ---------- 図 ---------- */
const INK = '#0f172a', MID = '#475569', LINE = '#c3ccd8', DEEP = '#2e3a6e', WARM = '#a04a2a', OFF = '#64748b', FAINT = '#94a3b8', PAPER = '#ffffff', PALE = '#f1f5f9', FOAM = '#e4eff6';
/** 行の色。濃い字と線の色・枠の中の色 */
const LANES = [['#1d5f8a', '#e4eff6'], ['#a04a2a', '#f8ece6'], ['#0f766e', '#e3f2f0'], ['#6d4aa3', '#efeaf7']];
const PLACE_NAME = { 外2: 'もっと大きい範囲', 外1: '大きい範囲', 中: 'はじめに見た範囲', 内1: '小さい範囲', 内2: 'もっと小さい範囲' };
const WIDE = { w: 1280, left: 28, right: 1252, x: [28, 238, 514, 790, 1060], cw: [190, 256, 256, 250, 192], head: 25, cols: 3 };
const NARROW = { w: 430, left: 14, right: 416, x: 58, cw: 358, head: 19, cols: 1 };
const GAP = 10, PAD = 14;

const t = (x, y, s, o = {}) => text(x, y, s, { anchor: 'start', halo: false, ...o });
/** 折り返して置き、次の行の y を返す */
function para(x, y, s, max, size, o = {}) {
  const rows = wrap(s, max, size), step = Math.round(size * 1.42);
  return { svg: rows.map((r, i) => t(x, y + step * i, r, { size, ...o })).join(''), y: y + step * rows.length };
}
const line = (d, c, w = 3, dash = '') => `<path d="${d}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"${dash && ` stroke-dasharray="${dash}"`}/>`;
/** 枠。実線は見える、破線は一部、点線は読めない */
const box = (x, y, w, h, fill, stroke, seen = '見える') => `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx="10" fill="${fill}" stroke="${stroke}" stroke-width="2"${{ 一部: ' stroke-dasharray="9 6"', 読めない: ' stroke-dasharray="3 7"' }[seen] ?? ''}/>`;
const along = (from, to, step, f) => { let s = ''; for (let a = from; a <= to + step / 99; a += step) { const [x, y] = f(a); s += `${s ? 'L' : 'M'}${x.toFixed(1)},${y.toFixed(1)}`; } return s; };
const spiral = (cx, cy, r, turns, flat = 1, back = 1) => along(0, turns * Math.PI * 2, 0.15, a => { const q = back * r * a / (turns * Math.PI * 2); return [cx + q * Math.cos(a), cy + q * flat * Math.sin(a)]; });
/** 段の印。左上の点と、色を受け取る */
const ICON = {
  場: (x, y, c) => line(`M${x},${y + 4} h46`, c, 3),
  波: (x, y, c) => line(along(0, 50, 1.5, a => [x + a, y + 8 - 7 * Math.sin(a / 50 * Math.PI * 4)]), c, 2.5),
  渦: (x, y, c) => line(spiral(x + 24, y + 20, 22, 2.6), c, 2.8),
  束: (x, y, c, off) => [0, 7, 14].map(d => line(`M${x},${y + 2 + d} h46`, c, 2.5, off ? '1 7' : '')).join(''),
};
const ICON_H = { 場: 18, 渦: 50, 束: 28 };
// 束だけは「次の場」を持つ。束と読めないときの「見えない所」には、どうなったら束と言えるかが入る
const noteOf = s => ('次の場' in s && s.読み !== '見える' ? `こうなれば束：${s.見えない所}` : s.読み === '読めない' ? `読めない：${s.見えない所}` : isBlank(s.見えない所) ? '' : `見えない所：${s.見えない所}`);
export const titleOf = d => { const n = d.入れ子.find(r => r.位置 === '中').生まれるもの; return `${n.includes('「') ? n : `「${n}」`}は、どう生まれてきたか`; };

/** 図の上の帯。凪いだ海が揺れ、ぶつかり、渦になり、束になる。決まった絵で、値は表さない */
function sea(y, L) {
  const [a, z] = [L.x[1] - 20, L.x[3] - 14], cx = L.x[3] + L.cw[3] / 2, end = L.x[4] - 12, high = x => 28 * Math.min(1, (x - a) / (z - a) * 1.3);
  const swing = g => along(a, z, 4, x => [x, y - g * high(x) * Math.abs(Math.sin((x - a) / (z - a) * Math.PI * 4))]);
  return [`<rect x="${L.left}" y="${y - 34}" width="${L.right - L.left}" height="68" rx="10" fill="${FOAM}"/>`, line(`M${L.left + 12},${y} H${a}`, DEEP, 3.5), line(swing(1), LANES[0][0], 3.5), line(swing(-1), LANES[1][0], 3.5),
    line(`M${z},${y} H${cx - 62}`, DEEP, 3.5), line(spiral(cx, y, 62, 3, 0.46, -1), DEEP, 3.5), line(`M${cx + 70},${y} H${end}`, DEEP, 3.5),
    ...[-18, 0, 18].map(d => line(`M${end},${y} C${end + 32},${y} ${end + 28},${y + d} ${end + 60},${y + d} H${L.right - 12}`, DEEP, 3.5))].join('');
}

/** 場・渦・束の枠の中身。上の端を受け取って描き、下の端を返す */
function inside(k, r, x, w, big) {
  const s = r.段[k], off = s.読み === '読めない', dark = k === '渦' && s.読み === '見える', name = k === '渦' ? r.生まれるもの : s.名, size = k === '渦' ? (big ? 23 : 19) : 17;
  const rows = [[off && k !== '渦' ? '' : name, size, { bold: true, fill: dark ? PAPER : DEEP }], [s.中身, 15.5, { fill: dark ? PAPER : INK }], [off ? '' : s.次の場 && `次の場：${s.次の場}`, 14, { bold: true, fill: DEEP }], [noteOf(s), 14, { fill: off ? OFF : WARM }], [s.終わり方 && off ? `終わり方：${s.終わり方}` : '', 14, { fill: INK }]];
  return top => {
    const out = [ICON[k](x, top, off ? FAINT : dark ? '#9db4e6' : DEEP, off)]; let y = top + ICON_H[k];
    for (const [v, z, o] of rows) if (!isBlank(v)) { const q = para(x, y + z, v, w, z, o); out.push(q.svg); y = q.y - z + 5; }
    return { svg: out.join(''), y };
  };
}
const look = (k, s) => (k === '渦' && s.読み === '見える' ? [DEEP, DEEP] : k === '場' && s.読み === '見える' ? [PALE, LINE] : [PAPER, s.読み === '読めない' ? FAINT : k === '場' ? FAINT : DEEP]);

/** 波・縁の、一つの行に入る枠 */
function lane(k, name, a, c, x, y, w, h, up = 0, down = 0) {
  return [box(x, y - up, w, h + up + down, c[1], c[0]), t(x + PAD, y + 27, name, { size: 16.5, bold: true, fill: c[0] }), para(x + PAD, y + 51, a.中身, w - PAD * 2 - (k === '縁' ? 20 : 0), 15.5).svg, k === '波' ? ICON.波(x + w - 64, y + 12, c[0]) : ''].join('');
}
const laneH = (k, a, w) => 51 + Math.round(15.5 * 1.42) * wrap(a.中身, w - PAD * 2 - (k === '縁' ? 20 : 0), 15.5).length - 6;
/** 縁の印。隣り合う二者は向かい合う矢印、離れた二者と三者からは、全員を一本で結ぶ */
function meeting(side, tops, x, w, near) {
  const c = i => LANES[side[i].だれ - 1][0];
  if (side.length < 2) return '';
  if (side.length === 2 && near) { const cx = x + w - 32, cy = tops[1] - GAP / 2; return `<circle cx="${cx}" cy="${cy}" r="17" fill="${PAPER}" stroke="${DEEP}" stroke-width="2"/>${line(`M${cx - 6},${cy - 9} l6,6 l6,-6`, c(0), 2.5)}${line(`M${cx - 6},${cy + 9} l6,-6 l6,6`, c(1), 2.5)}`; }
  const cx = x + w - 22;
  return line(`M${cx},${tops[0] + 21} V${tops.at(-1) + 21}`, DEEP, 2.5) + side.map((_, i) => `<circle cx="${cx}" cy="${tops[i] + 21}" r="8" fill="${c(i)}" stroke="${PAPER}" stroke-width="2.5"/>`).join('');
}
/** 波にも縁にも出てこない名を外し、番号を詰める */
function tidy(r) {
  const used = [...new Set(Object.keys(SIDED).flatMap(k => (r.段[k].側 ?? []).map(a => a.だれ)))].sort((a, b) => a - b);
  const part = s => ({ ...s, 側: (s.側 ?? []).map(a => ({ ...a, だれ: used.indexOf(a.だれ) + 1 })) });
  return { ...r, だれ: used.map(n => r.だれ[n - 1]), 段: { ...r.段, 波: part(r.段.波), 縁: part(r.段.縁) } };
}
const sidesOf = (r, k) => [...(r.段[k].側 ?? [])].sort((a, b) => a.だれ - b.だれ);

/** 一つの範囲を描く。open は、一つ大きい範囲で開いた段の左右と下の端 */
function range(r, top, L, open, next) {
  const out = [], n = r.だれ.length, name = PLACE_NAME[r.位置], [X, CW] = [L.x, L.cw];
  let y = top + 34;
  const fan = open ? `<path d="M${open.a},${open.y} L${L.left},${y - 4} H${L.right} L${open.b},${open.y} Z" fill="${DEEP}" fill-opacity=".10"/>` : '';
  out.push(t(L.left, top + 20, name, { size: 15, bold: true, fill: DEEP }), t(L.left + widthOf(name, 15) + 16, top + 20, `${r.範囲.時間}　／　${r.範囲.空間}`, { size: 14, fill: MID }));
  const side = { 波: sidesOf(r, '波'), 縁: sidesOf(r, '縁') }, of = (k, i) => side[k].find(a => a.だれ === i + 1);
  // 場・渦・束の背が高いときは、行のほうを伸ばして合わせる
  const lone = { 場: inside('場', r, X[0] + PAD, CW[0] - PAD * 2), 渦: inside('渦', r, X[3] + PAD, CW[3] - PAD * 2, r.位置 === '中'), 束: inside('束', r, X[4] + PAD, CW[4] - PAD * 2) };
  const tall = k => lone[k](0).y + 22, least = Math.max(104, ...Object.keys(lone).map(tall));
  const hs = r.だれ.map((_, i) => Math.max(84, ...[['波', 1], ['縁', 2]].map(([k, c]) => (of(k, i) ? laneH(k, of(k, i), CW[c]) : 0))));
  const sum = hs.reduce((a, b) => a + b, 0) + GAP * (n - 1);
  if (n && sum < least) hs.forEach((_, i) => { hs[i] += (least - sum) / n; });
  const tops = []; let bottom = y;
  for (const h of hs) { tops.push(bottom); bottom += h + GAP; }
  bottom = n ? bottom - GAP : y + least;
  const mid = (y + bottom) / 2, off = k => r.段[k].読み === '読めない';
  // 線：場から分かれ、縁で出会い、渦に集まる
  r.だれ.forEach((_, i) => {
    const c = LANES[i][0], m = tops[i] + hs[i] / 2, part = mid + (i - (n - 1) / 2) * 8, bend = (x1, a, x2, b) => `M${x1},${a} C${(x1 + x2) / 2},${a} ${(x1 + x2) / 2},${b} ${x2},${b}`;
    if (of('波', i)) out.push(line(bend(X[0] + CW[0], part, X[1], m), c, 3.5), off('縁') ? '' : line(`M${X[1] + CW[1]},${m} H${X[2]}`, c, 3.5));
    else if (!off('波')) out.push(line(`M${X[1]},${m} H${X[2]}`, c, 2, '2 7'));
    if (of('縁', i)) out.push(off('渦') ? '' : line(bend(X[2] + CW[2], m, X[3], part), c, 3.5));
    else if (!off('縁')) out.push(line(`M${X[2]},${m} H${X[2] + CW[2]}`, c, 2, '2 7'));
  });
  if (!off('渦')) out.push(line(`M${X[3] + CW[3]},${mid} H${X[4]}`, DEEP, off('束') ? 2 : 3.5, off('束') ? '2 7' : ''));
  const ends = {};
  for (const [k, c] of [['場', 0], ['渦', 3], ['束', 4]]) {
    const h = k === '渦' ? bottom - y : Math.max(96, tall(k)), y0 = k === '渦' ? y : mid - h / 2;
    out.push(box(X[c], y0, CW[c], h, ...look(k, r.段[k]), r.段[k].読み), lone[k](y0 + (h - tall(k)) / 2 + 12).svg); ends[k] = y0 + h;
  }
  let low = bottom;
  for (const [k, c] of [['波', 1], ['縁', 2]]) {
    const s = r.段[k]; ends[k] = bottom;
    if (off(k)) { out.push(box(X[c], y, CW[c], bottom - y, PAPER, FAINT, s.読み), para(X[c] + PAD, mid - 4, noteOf(s), CW[c] - PAD * 2, 14, { fill: OFF }).svg); continue; }
    for (const a of side[k]) { const i = a.だれ - 1, touch = k === '縁' ? GAP / 2 - 1 : 0; out.push(lane(k, r.だれ[i], a, LANES[i], X[c], tops[i], CW[c], hs[i], of(k, i - 1) ? touch : 0, of(k, i + 1) ? touch : 0)); }
    if (k === '縁') out.push(meeting(side.縁, side.縁.map(a => tops[a.だれ - 1]), X[c], CW[c], side.縁.at(-1).だれ - side.縁[0].だれ === 1));
    if (s.読み === '一部') { const q = para(X[c] + 4, bottom + 22, noteOf(s), CW[c] - 8, 14, { fill: WARM }); out.push(q.svg); low = Math.max(low, q.y - 14); }
  }
  if (!isBlank(r.収まらない所)) { low += 24; out.push(t(L.left, low, `どの段にも収まらない所：${r.収まらない所}`, { size: 14, fill: MID })); low += 4; }
  const c = next ? STAGES.indexOf(next.外での姿) : -1, link = next && { a: X[c], b: X[c] + CW[c], y: ends[next.外での姿] };
  return { svg: out.join('\n'), y: low, link, fan };
}

/** 狭い画面の一つの範囲。段を上から下へ並べる */
function rangeNarrow(r, top, L) {
  const main = r.位置 === '中', W = L.right - L.left, cap = `${PLACE_NAME[r.位置]}${r.外での姿 ? `：一つ大きい範囲の「${r.外での姿}」を開いた所` : ''}`;
  const q = para(L.left + 12, top + 24, cap, W - 24, 15, { bold: true, fill: main ? PAPER : DEEP }), p = para(L.left + 12, q.y + 1, `${r.範囲.時間}　／　${r.範囲.空間}`, W - 24, 13, { fill: main ? PAPER : MID });
  const out = [`<rect x="${L.left}" y="${top}" width="${W}" height="${p.y - top - 4}" rx="8" fill="${main ? DEEP : PALE}"/>`, q.svg, p.svg];
  let y = p.y + 10;
  const first = y, text14 = (s, o) => { const z = para(L.x + 4, y + 16, s, L.cw - 8, 14, o); out.push(z.svg); y = z.y - 8; };
  for (const k of STAGES) {
    const s = r.段[k], start = y;
    if (k in ICON_H) { const f = inside(k, r, L.x + PAD, L.cw - PAD * 2, main), h = f(0).y + 22; out.push(box(L.x, y, L.cw, h, ...look(k, s), s.読み), f(y + 12).svg); y += h; }
    else if (s.読み === '読めない') { const z = para(L.x + PAD, y + 30, noteOf(s), L.cw - PAD * 2, 14, { fill: OFF }); out.push(box(L.x, y, L.cw, z.y - y, PAPER, FAINT, s.読み), z.svg); y = z.y; }
    else {
      const side = sidesOf(r, k), tops = [], touch = k === '縁' ? GAP / 2 - 1 : 0;
      side.forEach((a, i) => { const h = laneH(k, a, L.cw); tops.push(y); out.push(lane(k, r.だれ[a.だれ - 1], a, LANES[a.だれ - 1], L.x, y, L.cw, h, i ? touch : 0, i < side.length - 1 ? touch : 0)); y += h + GAP; });
      y -= GAP;
      if (k === '縁') out.push(meeting(side, tops, L.x, L.cw, true));
      if (s.読み === '一部') text14(noteOf(s), { fill: WARM });
    }
    out.push(t(L.left + 4, start + 32, k, { size: 25, bold: true, fill: s.読み === '読めない' ? FAINT : DEEP }));
    if (k !== '束') out.push(line(`M${L.left + 17},${start + 42} V${y + 10}`, LINE, 2.5));
    y += 16;
  }
  y -= 12;
  if (!isBlank(r.収まらない所)) { const z = para(L.left + 4, y + 20, `どの段にも収まらない所：${r.収まらない所}`, W - 8, 14, { fill: MID }); out.push(z.svg); y = z.y - 12; }
  return { svg: out.join('\n'), y };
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
  const frame = (x, y, h, hot) => `<rect x="${x}" y="${y}" width="${bw}" height="${h}" rx="8" fill="${PAPER}" stroke="${hot ? WARM : LINE}" stroke-width="1.5"/>`;
  let y = top;
  if (L.cols === 1) for (const f of made) { const q = f(L.left, y); out.push(frame(L.left, y, q.h, q.hot), q.svg); y += q.h + 12; }
  else { const all = made.map((f, i) => f(L.left + i * (bw + 20), y)), h = Math.max(...all.map(q => q.h)); all.forEach((q, i) => out.push(frame(L.left + i * (bw + 20), y, h, q.hot), q.svg)); y += h + 12; }
  return { svg: out.join('\n'), y };
}

function render(d, L) {
  const title = titleOf(d), narrow = L === NARROW, out = [], h = para(L.left, narrow ? 32 : 42, title, narrow ? L.right - L.left : 920, L.head, { bold: true });
  out.push(h.svg);
  const say = '当てはめは Claude の読みで、正解ではありません';
  let y;
  if (narrow) { out.push(t(L.left, h.y - 2, say, { size: 12.5, fill: MID })); y = h.y + 12; }
  else {
    out.push(t(L.right, 42, say, { size: 13.5, fill: MID, anchor: 'end' }), ...STAGES.map((k, i) => t(L.x[i] + 4, h.y + 18, k, { size: 30, bold: true, fill: DEEP })), sea(h.y + 66, L));
    y = h.y + 114;
  }
  let open = null;
  const under = out.push('') - 1;   // 開いた段から広がる面は、全部の箱と字の後ろに置く
  d.入れ子.map(tidy).forEach((r, i) => {
    const q = narrow ? rangeNarrow(r, y, L) : range(r, y, L, open, d.入れ子[i + 1]);
    out.push(q.svg); out[under] += q.fan ?? ''; open = q.link; y = q.y + (narrow ? 24 : 26);
  });
  const f = foot(d, y, L), H = Math.ceil(f.y + 6);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${L.w} ${H}" font-family="${FONT}" role="img" aria-label="${esc(title)}。${esc(d.入れ子.map(r => `${PLACE_NAME[r.位置]}「${r.生まれるもの}」`).join('、'))}"><rect width="${L.w}" height="${H}" fill="${PAPER}"/>${out.join('\n')}${f.svg}</svg>`;
}
/** 広い画面の図。check を通した値だけを渡す */
export const draw = d => render(d, WIDE);
/** 狭い画面の図。段を上から下へ並べる */
export const drawNarrow = d => render(d, NARROW);
