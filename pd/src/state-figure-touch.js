/**
 * 二段の図。上に相手との接点（やりとり）、下に心の状態を、起きた順でそろえて並べる（2027-01-01・#304）。
 * 値の検査・状態の名前・表は state-figure.js のものをそのまま使い、五つの値は増やさない。
 * 接点の書き方は CJML v3.0（© SINTEF・CC BY-SA 4.0）に倣う。調べの記録は pd/knowledge/research/cjml-state/ にある。
 * 時間でなく順番でそろえる。状態は、いくつもの接点にまたがる帯になる。
 */
import { FROM, PLAN, CREDIT, INK, MID, NAVY, RUST, WHITE, PALE, LINE, PANEL, FONT, UNREAD, NO_NAME, esc, text, stroke, wrap, widthOf, nameOf, titleOf, altOf, must, quoted, touchesOf, tablePart } from './state-figure.js';

const LEFT = 116, COL = 84, R = 25, RED = '#b91c1c', GAP = 3;
const LEAD = '左から右へ、起きた順。幅は時間の長さを表さない。当てはめは Claude の読みで、診断ではない';
const isOff = t => t.予定 === 'adhoc' || t.予定 === 'failing';

/** 行の数を増やさずに、行の長さをそろえて折る。終わりの行に一字だけ残さない */
function even(s, max, size) {
  let best = wrap(s, max, size);
  const rag = rows => Math.max(...rows.map(q => widthOf(q, size))) - Math.min(...rows.map(q => widthOf(q, size)));
  for (let w = max - size / 2, n = best.length; n > 1 && w > max * .5; w -= size / 2) {
    const rows = wrap(s, w, size);
    if (rows.length > n) break;
    if (rag(rows) < rag(best)) best = rows;
  }
  return best;
}

/** 接点を一列ずつ置く。接点の無い場面にも、一列を空ける */
function place(d) {
  const spans = [], points = [], words = [];
  let n = 0;
  d.場面.forEach(s => {
    const list = s.接点 ?? [], from = n;
    list.forEach((t, k) => {
      points.push({ t, col: n + k });
      if (!t.言葉?.trim()) return;
      let wide = 1;                                  // 言葉の無い隣の列まで、広げて書く
      while (wide < 3 && k + wide < list.length && !list[k + wide].言葉?.trim()) wide++;
      words.push({ s: quoted(t.言葉), col: n + k, wide });
    });
    if (!list.length && s.添え?.trim().startsWith('「')) words.push({ s: s.添え, col: n, wide: 1 });
    n += Math.max(1, list.length);
    spans.push([from, n]);
  });
  return { spans, points, words, n };
}

function mark(x, y, t) {
  const c = FROM[t.から], dash = t.予定 === 'missing' ? ' stroke-dasharray="7 5"' : '', size = Math.min(16, Math.floor(42 / widthOf(t.形, 1)));
  const shape = t.形 === '動作'
    ? `<rect x="${(x - R).toFixed(0)}" y="${y - 23}" width="50" height="46" rx="10" fill="${WHITE}" stroke="${c}" stroke-width="5"${dash}/>`
    : `<circle cx="${x.toFixed(0)}" cy="${y}" r="${R}" fill="${WHITE}" stroke="${c}" stroke-width="5"${dash}/>`;
  const cross = t.予定 === 'failing' ? stroke(`M${(x - 27).toFixed(0)},${y - 27} l54,54 m0,-54 l-54,54`, RED, 4) : '';
  return shape + cross + text(x, y + size * .36, t.形, { size, fill: c, bold: true })
    + (t.予定 === 'unread' ? text(x + R + 5, y - R + 8, '？', { size: 16, fill: MID, bold: true }) : '');
}

export function drawTouch(input) {
  const d = must(input), { spans, points, words, n } = place(d);
  const W = Math.max(1280, LEFT + COL * n + 16), S = (W - LEFT - 16) / n, X = c => LEFT + S * (c + .5), edge = c => LEFT + S * c, o = [];
  const row = (y, rows, step, opt) => rows.forEach((s, i) => o.push(text(opt.x, y + step * i, s, { halo: false, ...opt })));
  const deep = list => Math.max(0, ...list.map(q => q.rows.length));
  for (const p of points) p.rows = even(p.t.名, Math.min(S - 6, 150), 15);
  for (const w of words) w.rows = even(w.s, Math.min(S * w.wide - 6, 240), 15);
  const on = points.filter(p => !isOff(p.t)), off = points.filter(p => isOff(p.t));

  const goal = d.目標.あと != null ? `目標：${d.目標.はじめ} → ${d.目標.あと}（「${d.場面[d.目標.変わる場面 - 1].名}」から${d.目標.変わり方 ? `。${d.目標.変わり方}` : ''}）` : `目標：${d.目標.はじめ}`;
  row(36, [titleOf(d)], 0, { x: 20, size: 23, bold: true, anchor: 'start' });
  row(62, [LEAD], 0, { x: 20, size: 15, fill: MID, anchor: 'start' });
  row(90, [goal], 0, { x: 20, size: 16, bold: true, anchor: 'start' });

  // 上から順に、段の高さを決める
  const planY = on.length ? 112 + 19 * deep(on) + 20 + R + 8 : 130, sepY = planY + (on.length ? 46 : 0), offY = off.length ? sepY + 46 : planY;
  const under = off.length ? offY + 50 + 20 + 19 * (deep(off) - 1) : planY + R + 6, wordY = under + 36;
  const bandY = wordY + 20 * Math.max(1, deep(words)) + 8, nameY = bandY + 68 + 22;
  const bands = d.場面.map((s, i) => {
    const [a, b] = spans[i], x = edge(a) + GAP, w = S * (b - a) - GAP * 2, name = nameOf(s);
    return { x, w, name, open: name === UNREAD || name === NO_NAME, rows: even(s.名, w - 4, 15) };
  });
  const moveY = nameY + 19 * deep(bands) + 14;
  const moves = d.矢印.map((m, i) => {
    const x = edge(spans[i + 1][0]), near = [x - edge(spans[i][0]), edge(spans[i + 1][1]) - x];   // 隣の境目まで
    const lim = Math.min(...near) - 6;
    return { x, change: m.動き === '変わっている', did: even(m.能動 ? m.能動[0] : '無し', lim, 15), became: even(m.なる[0], lim, 15) };
  });
  const becameY = moveY + 19 * Math.max(...moves.map(m => m.did.length)) + 10, endY = becameY + 19 * Math.max(...moves.map(m => m.became.length + (m.change ? 1 : 0)));

  const side = (y, small, big, fill = INK) => { if (small) row(y - 20, [small], 0, { x: 20, size: 15, fill: MID, anchor: 'start' }); row(y, [big], 0, { x: 20, size: 18, bold: true, fill, anchor: 'start' }); };
  moves.forEach(m => o.push(stroke(`M${m.x.toFixed(0)},104 V${bandY + 72}`, '#94a3b8', 1.5, '3 5')));
  side(planY + 8, 'やりとり', '接点');
  if (words.length) side(wordY + 14, '本人の', '言葉');
  side(bandY + 42, '心の', '状態');
  row(nameY, ['場面'], 0, { x: 20, size: 15, fill: MID, anchor: 'start' });
  row(moveY, ['したこと'], 0, { x: 20, size: 15, fill: NAVY, bold: true, anchor: 'start' });
  row(becameY, ['なったこと'], 0, { x: 20, size: 15, fill: RUST, bold: true, anchor: 'start' });

  // 上の段。予定どおりの接点は線の上、外れた接点は破線の下
  const yOf = p => isOff(p.t) ? offY : planY;
  points.forEach((p, i) => { const q = points[i + 1]; if (q) o.push(stroke(`M${X(p.col).toFixed(0)},${yOf(p)} L${X(q.col).toFixed(0)},${yOf(q)}`, MID, 2)); });
  if (on.length && off.length) {
    o.push(stroke(`M${LEFT - 96},${sepY} H${W - 16}`, MID, 1.5, '9 6'));
    row(sepY + 20, ['予定から', '外れた'], 18, { x: 20, size: 15, fill: MID, anchor: 'start' });
  }
  points.forEach((p, i) => {
    const x = X(p.col), y = yOf(p), k = p.rows.length;
    o.push(mark(x, y, p.t));
    if (isOff(p.t)) { row(y + 46, [i + 1], 0, { x, size: 14, fill: MID }); row(y + 65, p.rows, 19, { x, size: 15 }); }
    else { row(y - 36 - 19 * (k - 1), p.rows, 19, { x, size: 15 }); row(y - 37 - 19 * k, [i + 1], 0, { x, size: 14, fill: MID }); }
  });
  for (const w of words) row(wordY, w.rows, 20, { x: edge(w.col) + S * w.wide / 2, size: 15, fill: MID });

  // 下の段
  for (const b of bands) {
    o.push(`<rect x="${b.x.toFixed(0)}" y="${bandY}" width="${b.w.toFixed(0)}" height="68" rx="16" fill="${b.open ? WHITE : PALE}" stroke="${b.open ? MID : INK}" stroke-width="3"${b.open ? ' stroke-dasharray="7 5"' : ''}/>`);
    const full = b.name === UNREAD ? '？（読めない）' : b.name, size = 18;
    const rows = widthOf(full, size) <= b.w - 12 ? [full] : b.name === UNREAD ? ['？'] : b.name === 'いつも通り' ? ['いつも', '通り'] : b.name === NO_NAME ? ['名前が', '無い'] : [b.name.slice(0, -2), b.name.slice(-2)];
    row(bandY + 41 - 11 * (rows.length - 1), rows, 22, { x: b.x + b.w / 2, size, bold: true });
    row(nameY, b.rows, 19, { x: b.x + b.w / 2, size: 15, fill: MID });
  }
  for (const m of moves) {
    const q = m.change ? 11 : 7;
    o.push(`<path d="M${(m.x - q).toFixed(0)},${bandY + 34 - q - 1} l${q * 2},${q + 1} l${-q * 2},${q + 1} z" fill="${RUST}"/>`);
    row(moveY, m.did, 19, { x: m.x, size: 15, fill: NAVY, bold: true });
    row(becameY, [...m.became, ...(m.change ? ['（変わっている）'] : [])], 19, { x: m.x, size: 15, fill: RUST, bold: true });
  }

  const table = tablePart(d, Math.ceil(endY + 10), W, true);

  // 凡例。図に出てくるものだけ
  const used = touchesOf(d), top = Math.ceil(table.bottom) + 16, items = [];
  for (const [k, c] of Object.entries(FROM)) if (used.some(t => t.から === k)) items.push([`${k === '相手' ? d.相手 : k === '本人' ? d.人 : 'ほかの者'}から始めた`, x => `<circle cx="${x + 12}" cy="${top + 28}" r="10" fill="${WHITE}" stroke="${c}" stroke-width="5"/>`]);
  if (used.some(t => t.形 === '動作')) items.push(['言葉のやりとりでない動作', x => `<rect x="${x + 1}" y="${top + 18}" width="22" height="20" rx="5" fill="${WHITE}" stroke="${MID}" stroke-width="3"/>`]);
  if (used.some(t => t.予定 === 'failing')) items.push([PLAN.failing, x => stroke(`M${x + 2},${top + 18} l20,20 m0,-20 l-20,20`, RED, 4)]);
  if (used.some(t => t.予定 === 'missing')) items.push([PLAN.missing, x => `<circle cx="${x + 12}" cy="${top + 28}" r="10" fill="${WHITE}" stroke="${MID}" stroke-width="3" stroke-dasharray="5 4"/>`]);
  if (used.some(t => t.予定 === 'unread')) items.push([PLAN.unread, x => text(x + 12, top + 34, '？', { size: 18, fill: MID, bold: true, halo: false })]);
  let x = 36;
  const key = items.map(([s, draw]) => { const out = draw(x) + text(x + 32, top + 34, s, { size: 15, anchor: 'start', halo: false }); x += 58 + widthOf(s, 15); return out; });
  const credit = wrap(CREDIT, W - 72, 14), box = 52 + 20 * credit.length + 8;
  o.push(table.svg, `<rect x="16" y="${top}" width="${W - 32}" height="${box}" rx="10" fill="${PANEL}" stroke="${LINE}"/>`, ...key);
  row(top + 62, credit, 20, { x: 36, size: 14, fill: MID, anchor: 'start' });
  const H = top + box + 16;
  const alt = altOf(d).replace('左下が現状、右上が目標・成果。', '上の段が接点、下の段が心の状態。');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="${FONT}" role="img" aria-label="${esc(alt)}"><rect width="${W}" height="${H}" fill="${WHITE}"/>${o.join('\n')}</svg>`;
}
