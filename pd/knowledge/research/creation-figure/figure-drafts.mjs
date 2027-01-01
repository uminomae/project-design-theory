/**
 * 創造の現状分析の図の案（#306）。同じ値から三通りを描き、判断のページで選んでもらうための下書き。
 * 使い方：node figure-drafts.mjs 値.json 出力の頭   → 出力の頭-a.svg・-b.svg・-c.svg
 *   a 海の一枚：五つの語を、一つの海の眺めに置く
 *   b 時の帯：どの段が、どの出来事に見えたかを並べる
 *   c 入れ子の輪：範囲の内側と外側、次の場を輪で見せる
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { esc, wrap, text, FONT } from '../../../src/state-figure.js';
import { STAGES, check } from '../../../src/creation-figure.js';

const INK = '#0f172a', MID = '#475569', LINE = '#c3ccd8', SEA = '#1d5f8a', DEEP = '#2e3a6e', FOAM = '#dbeaf3', WARM = '#a04a2a', PAPER = '#ffffff', PALE = '#f6f8fb';
const t = (x, y, s, o = {}) => text(x, y, s, { anchor: 'start', halo: false, ...o });
function para(x, y, s, max, size, o = {}) {
  const rows = wrap(s, max, size), step = Math.round(size * 1.42);
  return { svg: rows.map((r, i) => t(x, y + step * i, r, { size, ...o })).join(''), y: y + step * rows.length, rows: rows.length };
}
const page = (h, title, body, w = 1280) => `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${Math.ceil(h)}" font-family="${FONT}" role="img" aria-label="${esc(title)}"><defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="16" markerHeight="16" markerUnits="userSpaceOnUse" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="${WARM}"/></marker></defs><rect width="${w}" height="${Math.ceil(h)}" fill="${PAPER}"/>${body.join('\n')}</svg>`;
const titleOf = d => `${d.生まれるもの.includes('「') ? d.生まれるもの : `「${d.生まれるもの}」`}は、どう生まれてきたか`;
const head = d => [t(28, 42, titleOf(d), { size: 25, bold: true }), t(28, 70, `見た範囲　${d.範囲.時間}　／　${d.範囲.空間}`, { size: 15.5, fill: MID }), t(1252, 42, '当てはめは Claude の読み', { size: 14, fill: MID, anchor: 'end' })];
const pair = (k, s) => s.二つ.join(k === '縁' ? ' ⇄ ' : '＋');
const faint = s => s.読み !== '見える';
const note = s => s.読み === '読めない' ? `読めない：${s.見えない所}` : s.読み === '一部' ? `見えない所：${s.見えない所}` : '';

/** 下の段：収まらない所・別の範囲・気づきと次の問い */
function foot(d, top) {
  const o = [], W = 1224, w = (W - 40) / 3, boxes = [
    ['どの段にも収まらない所', d.収まらない所.map(q => q.中身), '無し', LINE],
    ['別の範囲で見えるもの', d.別の範囲.map(q => `${q.範囲}：${q.見えるもの}`), '無し', LINE],
    ['気づき　→　次の問い', [d.気づき, ...d.次の問い.map(q => `→ ${q}`)], '', WARM]];
  let end = top;
  const parts = boxes.map(([name, rows, none], i) => {
    const x = 28 + i * (w + 20); let y = top + 54; const p = [t(x + 16, top + 28, name, { size: 15.5, bold: true, fill: i === 2 ? WARM : INK })];
    for (const r of rows.length ? rows : [none]) { const q = para(x + 16, y, r, w - 32, 14.5, { fill: r.startsWith('→') ? WARM : INK }); p.push(q.svg); y = q.y + 6; }
    end = Math.max(end, y); return p.join('');
  });
  boxes.forEach(([, , , c], i) => o.push(`<rect x="${28 + i * (w + 20)}" y="${top}" width="${w}" height="${end - top + 2}" rx="8" fill="${PALE}" stroke="${c}" stroke-width="1.5"/>`));
  return { svg: [...o, ...parts], y: end + 24 };
}

/* ---------- a 海の一枚 ---------- */
function swirl(x, y, r, turns, color, w, dash = '') {
  const p = []; for (let i = 0; i <= 60 * turns; i++) { const a = i / 60 * 2 * Math.PI, q = r * i / (60 * turns); p.push(`${(x + q * Math.cos(a)).toFixed(1)},${(y + q * .62 * Math.sin(a)).toFixed(1)}`); }
  return `<polyline points="${p.join(' ')}" fill="none" stroke="${color}" stroke-width="${w}"${dash ? ` stroke-dasharray="${dash}"` : ''} stroke-linecap="round"/>`;
}
const LOOK = s => s.読み === '読めない' ? { c: '#94a3b8', w: 2, dash: '3 7' } : s.読み === '一部' ? { c: SEA, w: 3, dash: '12 6' } : { c: SEA, w: 4.5, dash: '' };
function drawA(d) {
  const o = head(d), cw = 244.8, X = i => 28 + cw * i, cx = i => X(i) + cw / 2, top = 96, sea = 210;
  o.push(`<rect x="28" y="${top}" width="1224" height="230" rx="10" fill="${FOAM}"/>`);
  const line = (pts, k) => `<path d="${pts}" fill="none" stroke="${LOOK(d.段[k]).c}" stroke-width="${LOOK(d.段[k]).w}" stroke-dasharray="${LOOK(d.段[k]).dash}" stroke-linecap="round"/>`;
  for (const dy of [-26, 0, 26]) o.push(line(`M${X(0) + 20},${sea + dy} H${X(1) - 14}`, '場'));
  [[18, -30], [30, 6], [18, 42]].forEach(([a, dy]) => o.push(line(`M${X(1) + 8},${sea + dy} ${[0, 1, 2, 3].map(i => `q28,${i % 2 ? a : -a} 56,0`).join(' ')}`, '波')));
  const e = cx(2); for (const s of [-1, 1]) [-34, 0, 34].forEach(dy => o.push(line(`M${e + s * 108},${sea + dy} Q${e + s * 50},${sea + dy - 26 * s} ${e + s * 12},${sea + dy}`, '縁')));
  o.push(line(`M${e},${sea - 62} V${sea + 62}`, '縁'));
  const v = LOOK(d.段.渦); o.push(swirl(cx(3), sea, 92, 3, v.c, v.w, v.dash));
  const b = LOOK(d.段.束); for (const [dx, dy, r] of [[-56, -24, 44], [44, -30, 38], [-6, 36, 46]]) o.push(swirl(cx(4) + dx, sea + dy, r, 2, b.c, b.w * .8, b.dash));
  let max = 0; const cards = STAGES.map((k, i) => {
    const s = d.段[k], x = X(i) + 10, m = cw - 20, p = [t(x, 364, k, { size: 30, bold: true, fill: faint(s) ? MID : DEEP })]; let y = 364;
    p.push(t(x + 42, 362, s.読み === '見える' ? '' : s.読み, { size: 14, fill: WARM }));
    if (s.出来事.length) p.push(t(x + m, 362, `出来事 ${s.出来事.map(q => q || '前から').join('・')}`, { size: 13, fill: MID, anchor: 'end' }));
    y += 30;
    if (s.二つ?.length >= 2 && s.読み !== '読めない') { const q = para(x, y, pair(k, s), m, 15, { bold: true, fill: SEA }); p.push(q.svg); y = q.y + 4; }
    if (s.中身) { const q = para(x, y, s.中身, m, 15); p.push(q.svg); y = q.y + 6; }
    if (s.次の場) { const q = para(x, y, `次の場：${s.次の場}`, m, 14, { fill: SEA, bold: true }); p.push(q.svg); y = q.y + 6; }
    if (faint(s)) { const q = para(x, y, note(s), m, 13.5, { fill: WARM }); p.push(q.svg); y = q.y; }
    max = Math.max(max, y); return p.join('');
  });
  const ev = para(28, max + 22, `出来事（${d.並び}）　${d.出来事.map((q, i) => `${i + 1} ${q.名}`).join('　')}`, 1224, 14, { fill: MID });
  const f = foot(d, ev.y + 4); return page(f.y, titleOf(d), [...o, ...cards, ev.svg, ...f.svg]);
}

/* ---------- b 時の帯 ---------- */
function drawB(d) {
  const o = head(d), n = d.出来事.length, gx = 500, before = d.段.場.出来事.includes(0), gw = 752, w = gw / (n + before), at = i => gx + w * (i - 1 + before); let y = 104;
  o.push(t(gx, y, d.並び === '起きた順' ? '出来事　起きた順 →' : '出来事　文章に出てくる順（起きた順は読めない）', { size: 14, fill: MID }));
  const hs = d.出来事.map((e, i) => para(at(i + 1) + 8, y + 26, `${i + 1} ${e.名}`, w - 14, 14, { bold: true })); o.push(...hs.map(q => q.svg)); if (before) o.push(t(at(0) + 8, y + 26, '前から', { size: 14, fill: MID }));
  y = Math.max(...hs.map(q => q.y)) + 2; const gridTop = y;
  const rows = [];
  for (const k of STAGES) {
    const s = d.段[k], p = [], from = y; let q = { y: y + 26 };
    if (s.二つ?.length >= 2 && s.読み !== '読めない') { q = para(96, q.y, pair(k, s), 380, 15, { bold: true, fill: SEA }); p.push(q.svg); }
    if (s.中身) { q = para(96, q.y, s.中身, 380, 15); p.push(q.svg); }
    if (s.次の場) { q = para(96, q.y, `次の場：${s.次の場}`, 380, 14, { fill: SEA, bold: true }); p.push(q.svg); }
    if (faint(s)) { q = para(96, q.y, note(s), 380, 13.5, { fill: WARM }); p.push(q.svg); }
    const h = Math.max(78, q.y - from + 4); p.push(t(36, from + 40, k, { size: 32, bold: true, fill: s.読み === '読めない' ? '#94a3b8' : DEEP }));
    const runs = []; for (const e of [...s.出来事].sort((a, b) => a - b)) { const l = runs.at(-1); if (l && l[1] === e - 1) l[1] = e; else runs.push([e, e]); }
    if (s.読み === '読めない') p.push(`<rect x="${gx + 4}" y="${from + 12}" width="${gw - 8}" height="${h - 24}" rx="10" fill="none" stroke="#94a3b8" stroke-width="2" stroke-dasharray="3 7"/>`, t(gx + gw / 2, from + h / 2 + 5, '読めない', { size: 15, fill: MID, anchor: 'middle' }));
    runs.forEach(([a, b]) => {
      const x = at(a) + 5, bw = w * (b - a + 1) - 10, part = s.読み === '一部';
      p.push(`<rect x="${x}" y="${from + 12}" width="${bw}" height="${h - 24}" rx="10" fill="${part ? FOAM : SEA}" stroke="${SEA}" stroke-width="2.5"${part ? ' stroke-dasharray="10 5"' : ''}/>`);
      p.push(t(x + bw / 2, from + h / 2 + 5, s.読み, { size: 14, fill: part ? INK : '#ffffff', bold: true, anchor: 'middle' }));
    });
    rows.push(`<path d="M28,${from} H1252" stroke="${LINE}"/>`, ...p); y = from + h;
  }
  const g = []; for (let i = 0; i <= n + before; i++) g.push(`<path d="M${gx + w * i},${gridTop} V${y}" stroke="#e6ebf1"/>`);
  const f = foot(d, y + 18); return page(f.y, titleOf(d), [...o, ...g, ...rows, `<path d="M28,${y} H1252" stroke="${LINE}"/>`, ...f.svg]);
}

/* ---------- c 入れ子の輪 ---------- */
function drawC(d) {
  const o = head(d), S = d.段, cx = 640, cy = 400, look = k => `stroke="${LOOK(S[k]).c}" stroke-width="${LOOK(S[k]).w}" stroke-dasharray="${LOOK(S[k]).dash}"`;
  o.push(`<circle cx="${cx}" cy="${cy}" r="292" fill="${PAPER}" ${look('束')}/>`, `<circle cx="${cx}" cy="${cy}" r="232" fill="${FOAM}" ${look('場')}/>`);
  const ring = []; for (let i = 0; i <= 360; i++) { const a = i * Math.PI / 180, r = 186 + 9 * Math.sin(a * 14); ring.push(`${(cx + r * Math.cos(a)).toFixed(1)},${(cy + r * Math.sin(a)).toFixed(1)}`); }
  o.push(`<polyline points="${ring.join(' ')}" fill="none" ${look('波')}/>`, `<circle cx="${cx - 56}" cy="${cy}" r="98" fill="#ffffff" fill-opacity=".55" ${look('縁')}/>`, `<circle cx="${cx + 56}" cy="${cy}" r="98" fill="#ffffff" fill-opacity=".55" ${look('縁')}/>`, swirl(cx, cy, 40, 2.5, LOOK(S.渦).c, LOOK(S.渦).w, LOOK(S.渦).dash));
  if (S.縁.二つ?.length >= 2 && S.縁.読み !== '読めない') [[-104, 0], [104, 1]].forEach(([dx, i]) => wrap(S.縁.二つ[i], 84, 14).forEach((r, j, all) => o.push(t(cx + dx, cy + 5 - 9 * (all.length - 1) + 18 * j, r, { size: 14, bold: true, anchor: 'middle' }))));
  const spots = { 場: [28, 130, cx - 206, cy - 106], 波: [28, 330, cx - 186, cy + 16], 縁: [28, 530, cx - 92, cy + 90], 渦: [976, 180, cx + 34, cy - 20], 束: [976, 430, cx + 290, cy + 30] };
  let low = 720;
  for (const [k, [x, y, px, py]] of Object.entries(spots)) {
    const s = S[k], left = x < 500, p = [t(x, y, k, { size: 30, bold: true, fill: faint(s) ? MID : DEEP }), t(x + 42, y - 2, s.読み === '見える' ? '' : s.読み, { size: 14, fill: WARM })]; let q = { y: y + 26 };
    for (const [v, c, b] of [[k === '渦' && s.二つ?.length >= 2 && s.読み !== '読めない' ? pair(k, s) : '', SEA, true], [s.中身, INK, false], [s.次の場 ? `次の場：${s.次の場}` : '', SEA, true], [note(s), WARM, false]]) if (v) { q = para(x, q.y, v, 270, 14.5, { fill: c, bold: b }); p.push(q.svg); }
    o.push(`<path d="M${left ? x + (faint(s) ? 112 : 84) : x - 8},${y - 10} ${left ? "H306 " : ""}L${px},${py}" fill="none" stroke="${LINE}" stroke-width="1.5"/>`, `<circle cx="${px}" cy="${py}" r="4" fill="${MID}"/>`, ...p); low = Math.max(low, q.y);
  }
  const ev = para(28, low + 8, `出来事（${d.並び}）　${d.出来事.map((q, i) => `${i + 1} ${q.名}`).join('　')}`, 1224, 14, { fill: MID });
  const f = foot(d, ev.y + 4); return page(f.y, titleOf(d), [...o, ev.svg, ...f.svg]);
}

const [src, to] = process.argv.slice(2), d = JSON.parse(readFileSync(src, 'utf8')), bad = check(d);
if (bad.length) { console.error(bad.join('\n')); process.exit(1); }
for (const [k, f] of Object.entries({ a: drawA, b: drawB, c: drawC })) writeFileSync(`${to}-${k}.svg`, f(d));
