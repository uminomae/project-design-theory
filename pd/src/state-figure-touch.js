/**
 * 二段の図。上に、左下の現状から右上の目標へ向かう心の状態、下に、相手との接点（やりとり）を、起きた順でそろえて並べる（2027-01-01・#304）。
 * 開発の区分：② 道具（接点の書き方だけ、③ つなぎ先の記法に倣う。docs/state-transition-map.md）。
 * 値の検査・状態の名前・表は state-figure.js のものをそのまま使い、五つの値は増やさない。
 * 接点の書き方は CJML v3.0（© SINTEF・CC BY-SA 4.0）に倣う。調べの記録は pd/knowledge/research/cjml-state/ にある。
 * 時間でなく順番でそろえる。一つの状態がいくつもの接点にまたがるので、丸の下に、場面の幅の線を引く。
 */
import { FROM, PLAN, CREDIT, INK, MID, WHITE, LINE, PANEL, FONT, esc, text, stroke, wrap, widthOf, altOf, must, quoted, touchesOf, tablePart, gapPart } from './state-figure.js';

const LEFT = 104, RIGHT = 130, COL = 74, MIN = 166, R = 25, RED = '#b91c1c', GAP = 3;
export const isOff = t => ['adhoc', 'missing', 'failing'].includes(t.予定);   // 予定から外れた段に置くもの。画面と書き出しで同じ（cjml-state/README.md の表）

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

/** 場面ごとの幅と、接点・言葉の横の位置を決める。丸と矢印が入るよう、接点の少ない場面も幅を空ける */
function place(d) {
  const raw = d.場面.map(s => Math.max(MIN, COL * (s.接点?.length ?? 0))), sum = raw.reduce((a, b) => a + b, 0);
  const k = Math.max(1, (1280 - LEFT - RIGHT) / sum), W = Math.round(LEFT + sum * k + RIGHT), scenes = [], points = [], words = [];
  let left = LEFT;
  d.場面.forEach((s, i) => {
    const w = raw[i] * k, list = s.接点 ?? [], cell = w / Math.max(1, list.length);
    list.forEach((t, j) => {
      points.push({ t, x: left + cell * (j + .5), w: cell });
      if (!t.言葉?.trim()) return;
      let wide = 1;                                  // 言葉の無い隣の列まで、広げて書く
      while (wide < 3 && j + wide < list.length && !list[j + wide].言葉?.trim()) wide++;
      words.push({ s: quoted(t.言葉), x: left + cell * (j + wide / 2), w: cell * wide });
    });
    scenes.push({ left, w, x: left + w / 2, has: list.length > 0 });
    left += w;
  });
  return { W, scenes, points, words };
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
  const d = must(input), { W, scenes, points, words } = place(d), o = [];
  const row = (y, rows, step, opt) => rows.forEach((s, i) => o.push(text(opt.x, y + step * i, s, { halo: false, ...opt })));
  const deep = list => Math.max(0, ...list.map(q => q.rows.length));
  for (const p of points) p.rows = even(p.t.名, Math.min(p.w - 6, 150), 15);
  for (const w of words) w.rows = even(w.s, Math.min(w.w - 6, 240), 15);
  const on = points.filter(p => !isOff(p.t)), off = points.filter(p => isOff(p.t));

  // 上の段。左下の現状から右上の目標へ向かう図を、場面の幅に合わせて置く
  const gap = gapPart(d, { W, goalX: W - 75, xs: scenes.map(s => s.x) });
  o.push(...gap.body);

  // 下の段。接点を、場面の丸の下にそろえる
  const top = gap.bottom + 14, planY = top + (on.length ? 14 + 19 * deep(on) + 20 + R + 8 : 10), sepY = planY + (on.length ? 46 : 0), offY = off.length ? sepY + 46 : planY;
  const under = off.length ? offY + 50 + 20 + 19 * (deep(off) - 1) : planY + R + 6, wordY = under + 36, endY = wordY + 20 * Math.max(0, deep(words) - 1) + 12;
  for (const s of scenes) o.push(`<rect x="${(s.left + GAP).toFixed(0)}" y="${top}" width="${(s.w - GAP * 2).toFixed(0)}" height="${(endY - top).toFixed(0)}" rx="10" fill="${PANEL}"/>`,
    stroke(`M${(s.left + GAP + 8).toFixed(0)},${top} H${(s.left + s.w - GAP - 8).toFixed(0)}`, INK, 3));
  const side = (y, small, big) => { row(y - 20, [small], 0, { x: 20, size: 15, fill: MID, anchor: 'start' }); row(y, [big], 0, { x: 20, size: 18, bold: true, anchor: 'start' }); };
  side(planY + 8, 'やりとり', '接点');
  if (words.length) side(wordY + 14, '本人の', '言葉');

  // 予定どおりの接点は線の上、外れた接点は破線の下
  const yOf = p => isOff(p.t) ? offY : planY;
  points.forEach((p, i) => { const q = points[i + 1]; if (q) o.push(stroke(`M${p.x.toFixed(0)},${yOf(p)} L${q.x.toFixed(0)},${yOf(q)}`, MID, 2)); });
  if (on.length && off.length) {
    o.push(stroke(`M20,${sepY} H${W - RIGHT}`, MID, 1.5, '9 6'));
    row(sepY + 20, ['予定から', '外れた'], 18, { x: 20, size: 15, fill: MID, anchor: 'start' });
  }
  points.forEach((p, i) => {
    const { x } = p, y = yOf(p), k = p.rows.length;
    o.push(mark(x, y, p.t));
    if (isOff(p.t)) { row(y + 46, [i + 1], 0, { x, size: 14, fill: MID }); row(y + 65, p.rows, 19, { x, size: 15 }); }
    else { row(y - 36 - 19 * (k - 1), p.rows, 19, { x, size: 15 }); row(y - 37 - 19 * k, [i + 1], 0, { x, size: 14, fill: MID }); }
  });
  for (const w of words) row(wordY, w.rows, 20, { x: w.x, size: 15, fill: MID });

  const table = tablePart(d, Math.ceil(endY + 10), W, true);

  // 凡例。図に出てくるものだけ
  const used = touchesOf(d), foot = Math.ceil(table.bottom) + 16, items = [];
  for (const [k, c] of Object.entries(FROM)) if (used.some(t => t.から === k)) items.push([`${k === '相手' ? d.相手 : k === '本人' ? d.人 : 'ほかの者'}から始めた`, x => `<circle cx="${x + 12}" cy="${foot + 28}" r="10" fill="${WHITE}" stroke="${c}" stroke-width="5"/>`]);
  if (used.some(t => t.形 === '動作')) items.push(['言葉のやりとりでない動作', x => `<rect x="${x + 1}" y="${foot + 18}" width="22" height="20" rx="5" fill="${WHITE}" stroke="${MID}" stroke-width="3"/>`]);
  if (used.some(t => t.予定 === 'failing')) items.push([PLAN.failing, x => stroke(`M${x + 2},${foot + 18} l20,20 m0,-20 l-20,20`, RED, 4)]);
  if (used.some(t => t.予定 === 'missing')) items.push([PLAN.missing, x => `<circle cx="${x + 12}" cy="${foot + 28}" r="10" fill="${WHITE}" stroke="${MID}" stroke-width="3" stroke-dasharray="5 4"/>`]);
  if (used.some(t => t.予定 === 'unread')) items.push([PLAN.unread, x => text(x + 12, foot + 34, '？', { size: 18, fill: MID, bold: true, halo: false })]);
  let x = 36;
  const key = items.map(([s, draw]) => { const out = draw(x) + text(x + 32, foot + 34, s, { size: 15, anchor: 'start', halo: false }); x += 58 + widthOf(s, 15); return out; });
  const credit = wrap(CREDIT, W - 72, 14), box = 52 + 20 * credit.length + 8;
  o.push(table.svg, `<rect x="16" y="${foot}" width="${W - 32}" height="${box}" rx="10" fill="${PANEL}" stroke="${LINE}"/>`, ...key);
  row(foot + 62, credit, 20, { x: 36, size: 14, fill: MID, anchor: 'start' });
  const H = foot + box + 16;
  const alt = altOf(d).replace('左下が現状、右上が目標・成果。', '左下が現状、右上が目標・成果。下の段が接点。');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="${FONT}" role="img" aria-label="${esc(alt)}"><rect width="${W}" height="${H}" fill="${WHITE}"/>${gap.defs}${o.join('\n')}</svg>`;
}
