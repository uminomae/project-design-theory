/**
 * 心の状態遷移の図（As-Is/To-Be の形）を、場面ごとの値から描く。どんな物語でも描けるよう、丸と字の置き場所はここで決める。
 *
 * 見た目の手本は「メロスの心の状態遷移」（pd/scripts/build-state-core-svg.py が描く、置き場所を手で決めた図）。
 * 開発の区分：② 道具。値と状態の名前の意味は ① 見方（pd/reader/state-loop.html）が正本で、ここでは変えない（docs/state-transition-map.md）。
 * 五つのプロパティは増減させない。状態の名前は judge が出し、受け取った値には書かせない。
 * 受け取る形と、Claude に渡す文は pd/knowledge/research/state-figure/ にある。
 *
 *   check(読み)      → 直してほしい所の一覧（空なら描ける）
 *   draw(読み)       → 広い版の SVG（1280×720。値の文が長いときだけ下へ伸びる）
 *   drawNarrow(読み) → 狭い版の SVG（幅 430。五つの値も図の中に入る）
 *
 * 場面に「接点」（相手とのやりとりの並び・無くてもよい）があるときの広い版は、二段の図 drawTouch（state-figure-touch.js）が描く。狭い版はここで描く。
 */
export const PROPS = ['恐れ', '囚われ', '耐性', '圧', '支え'];
export const LEVELS = {
  囚われ: ['ゆるい', '中くらい', '強い', '読めない'],
  耐性: ['足りている', 'ぎりぎり', '尽きる', '読めない'],
  圧: ['小さい', '迫る', '続くが、収まる', '超える', '読めない'],
};
/** 受容の深さ。五つの値とは別の添え書きで、無くてもよい。状態の名前にも、矢印の判定にも使わない。行きつ戻りつするので、二つを「・」でつないでよい（2027-01-02） */
export const ACCEPT = ['否認', '現実逃避', '仕方なく認める', '感情が動いている', '腹に落ちている', '読めない'];
export const MAX_SCENES = 6;
/** 接点：だれが始めたか（縁の色）と、相手の予定に照らしてどうだったか（CJML v3.0 の compliance の四つと、読めない）。五つの値は増やさない */
export const FROM = { 相手: '#0f766e', 本人: '#c2570c', ほか: '#6d4aa3' };
export const PLAN = { planned: '予定どおり', adhoc: '予定に無かった', missing: '起きなかった', failing: '成り立たなかった', unread: '予定かは読めない' };
/** 接点は、頼むときは 16 個まで。超えて届いても、30 個までは描いて知らせる（2027-01-01） */
export const MAX_TOUCH = 16, MOST_TOUCH = 30;
export const CREDIT = '接点の書き方は、CJML v3.0（© SINTEF、CC BY-SA 4.0、cjml.no）に倣い、記号を字に替え、心の状態を足した。この図も CC BY-SA 4.0 とする';
export const UNREAD = '読めない';
export const NO_NAME = '名前が無い';
export const TEMP_NAME = 'いつも通り（仮）';
/** 圧が耐性を超えたのに、囚われが強いとは読めない所の、仮の名前（2027-01-02）。図では、名前の無い所と同じ破線の丸にする */
export const LOW_NAME = '持ちこたえられない（仮）';

export const INK = '#0f172a', MID = '#334155', NAVY = '#2e3a6e', RUST = '#a04a2a', WHITE = '#ffffff';
export const PALE = '#eef2f7', PANEL = '#f8fafc', LINE = '#c3ccd8', WARM = '#fbf1ec';
export const FONT = 'Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif';

/** 囚われと、圧（耐性・支えと比べた大きさ）だけから、状態の名前を出す。build-state-core-svg.py の judge と同じ決まり */
export function judge(hold, press) {
  if (hold === '強い') return '守っている';
  if (hold === UNREAD || press === UNREAD) return UNREAD;
  return { 小さい: 'いつも通り', 迫る: '揺れている', '続くが、収まる': '抱えている', 超える: LOW_NAME }[press] ?? NO_NAME;
}

const isText = v => typeof v === 'string' && v.trim() !== '';
const isPair = v => Array.isArray(v) && v.length > 0 && v.length <= 2 && isText(v[0]) && v.every(s => typeof s === 'string');
/** 守り方もつらさの持ち方も見えず、圧が小さいので「中くらい」と仮に置いた場面。根拠の頭に「仮」と書いて渡される。ほかの判定の根拠には使わない（2027-01-01） */
export const isTemp = s => s?.囚われ?.[0] === '中くらい' && /^仮/.test(s.囚われ[1] ?? '');
export const nameOf = s => isTemp(s) ? TEMP_NAME : judge(s.囚われ[0], s.圧[0]);
export const touchesOf = d => d.場面.flatMap(s => s.接点 ?? []);
export const hasTouch = d => touchesOf(d).length > 0;
const okAccept = v => isPair(v) && v[0].split('・').length <= 2 && v[0].split('・').every(w => ACCEPT.includes(w));
export const hasAccept = d => d.場面.some(s => s.受容);
const blank = s => s?.恐れ === UNREAD && s.支え === UNREAD && ['囚われ', '耐性', '圧'].every(p => s[p]?.[0] === UNREAD);

function checkValues(at, v, out) {
  for (const p of PROPS) {
    if (!(p in LEVELS)) { if (!isText(v?.[p])) out.push(`${at}：${p}が無い`); continue; }
    if (!isPair(v?.[p])) out.push(`${at}：${p}が無い`);
    else if (!LEVELS[p].includes(v[p][0])) out.push(`${at}：${p}の「${v[p][0]}」は、決めた言葉に無い`);
  }
}

function checkTouches(d, scenes, out) {
  let n = 0;
  scenes.forEach((s, i) => {
    if (s?.接点 == null) return;
    if (!Array.isArray(s.接点)) return out.push(`場面 ${i + 1}：接点の形が違う`);
    n += s.接点.length;
    s.接点.forEach((t, k) => {
      const at = `場面 ${i + 1} の接点 ${k + 1}`;
      if (!isText(t?.名)) out.push(`${at}：名が無い`);
      if (!Object.hasOwn(FROM, t?.から)) out.push(`${at}：からは「相手」「本人」「ほか」のどれか`);
      if (!isText(t?.形)) out.push(`${at}：形が無い`);
      if (!Object.hasOwn(PLAN, t?.予定)) out.push(`${at}：予定は ${Object.keys(PLAN).join('・')} のどれか`);
      if (t?.言葉 != null && typeof t.言葉 !== 'string') out.push(`${at}：言葉の形が違う`);
    });
  });
  if (n > MOST_TOUCH) out.push(`接点が ${n} 個ある。くり返しをまとめて、合わせて ${MAX_TOUCH} 個までで描く`);
  if (n && !isText(d.相手)) out.push('接点があるのに、相手が無い');
}

/**
 * 決まりから外れているが、読みを作らずに直せる所を直し、直したことを読める文で返す（2027-01-01）。
 * 仮の置きまちがいは「読めない」に、根拠になる囚われが無い「変わっている」は Falling に。値は足さない。
 */
export function tidy(input) {
  const d = structuredClone(input), notes = [];
  const scenes = Array.isArray(d?.場面) ? d.場面 : [], moves = Array.isArray(d?.矢印) ? d.矢印 : [];
  const names = [];
  scenes.forEach((s, i) => {
    if (!isTemp(s) || s.圧?.[0] === '小さい') return;
    s.囚われ = [UNREAD, ''];
    names.push(i + 1);
  });
  if (names.length) notes.push(`場面 ${names.join('・')} の囚われは、仮の置き方が決まりと違うので「読めない」にしました。`);
  const off = scenes.flatMap((s, i) => s?.受容 != null && !okAccept(s.受容) ? [(delete s.受容, i + 1)] : []);
  if (off.length) notes.push(`場面 ${off.join('・')} の受容の深さは、決めた言葉と違うので外しました。`);
  const falls = [];
  moves.forEach((m, i) => {
    if (m?.動き !== '変わっている') return;
    if (![scenes[i], m.値].some(s => isTemp(s) || s?.囚われ?.[0] === UNREAD)) return;
    m.動き = 'Falling';
    delete m.値;
    falls.push(i + 1);
  });
  if (falls.length) notes.push(`矢印 ${falls.join('・')} は、比べる囚われが読めないので「変わっている」を外しました。`);
  const n = touchCount(scenes);
  if (n > MAX_TOUCH && n <= MOST_TOUCH) notes.push(`接点が ${n} 個あり、図が横に長くなっています。`);
  return { d, notes };
}
const touchCount = scenes => scenes.reduce((n, s) => n + (Array.isArray(s?.接点) ? s.接点.length : 0), 0);

/** 図に描けない所を、読める文で返す。空なら描ける */
export function check(d) {
  const out = [];
  if (!d || typeof d !== 'object' || Array.isArray(d)) return ['値の形が違う'];
  for (const k of ['人', '幅']) if (!isText(d[k])) out.push(`${k}が無い`);
  const scenes = Array.isArray(d.場面) ? d.場面 : [], moves = Array.isArray(d.矢印) ? d.矢印 : [];
  const most = MAX_SCENES + (blank(scenes.at(-1)) ? 1 : 0);   // 終わりの、全部が読めない場面は、数に入れない
  if (scenes.length < 2 || scenes.length > most) out.push(`場面が ${scenes.length} 個ある。2〜${MAX_SCENES} 個で描く（終わりの、全部が読めない場面は数えない）`);
  if (moves.length !== scenes.length - 1) out.push(`矢印が ${moves.length} 本ある。場面の間の数（${Math.max(0, scenes.length - 1)}）と合わない`);
  scenes.forEach((s, i) => {
    if (!isText(s?.名)) out.push(`場面 ${i + 1}：名が無い`);
    checkValues(`場面 ${i + 1}`, s, out);
    if (s?.受容 != null && !okAccept(s.受容)) out.push(`場面 ${i + 1}：受容は ${ACCEPT.join('・')} のどれか`);
    if (isTemp(s) && s.圧?.[0] !== '小さい') out.push(`場面 ${i + 1}：囚われを仮に置けるのは、圧が小さい場面だけ。ほかは「読めない」`);
  });
  checkTouches(d, scenes, out);
  moves.forEach((m, i) => {
    const at = `矢印 ${i + 1}`;
    if (m?.能動 != null && !isPair(m.能動)) out.push(`${at}：能動の形が違う`);
    if (!isPair(m?.なる)) out.push(`${at}：なることが無い`);
    if (!['Falling', '変わっている'].includes(m?.動き)) out.push(`${at}：動きは「Falling」か「変わっている」`);
    if (m?.動き !== '変わっている') return;
    checkValues(at, m.値, out);
    // 比べるのは、すぐ前の場面と、矢印の瞬間。次の場面は、読めるときだけ、強まり直していないかを見る
    const w = LEVELS.囚われ, [a, now, b] = [scenes[i], m.値, scenes[i + 1]].map(s => w.indexOf(s?.囚われ?.[0])), no = w.indexOf(UNREAD);
    if (a < 0 || now < 0) return;   // 決めた言葉に無いときは、上の検査が言う
    if (a === no || now === no) out.push(`${at}：前の場面か、その瞬間の囚われが読めないので、変わっているとは言えない`);
    else if (isTemp(scenes[i]) || isTemp(m.値)) out.push(`${at}：仮に置いた囚われを、変わっていることの根拠にしている。Falling にするか、根拠を書く`);
    else if (now >= a) out.push(`${at}：変わっているのに、囚われがゆるんでいない（${w[a]}→${w[now]}）`);
    else if (b !== no && !isTemp(scenes[i + 1]) && b > now) out.push(`${at}：変わっているのに、次の場面で囚われが強まっている（${w[now]}→${w[b]}）`);
  });
  const g = d.目標;
  if (!isText(g?.はじめ)) out.push('目標が無い');
  if (g?.あと != null) {
    if (!isText(g.あと)) out.push('変わったあとの目標の形が違う');
    if (!Number.isInteger(g.変わる場面) || g.変わる場面 < 1 || g.変わる場面 > scenes.length) out.push('目標が、どの場面から変わったかが無い');
  }
  return out;
}

/* ---------- 字 ---------- */
export const esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
const em = c => /[\u0020-\u007e\uff61-\uff9f]/.test(c) ? 0.58 : 1;
export const widthOf = (s, size) => [...s].reduce((n, c) => n + em(c), 0) * size;
const HEAD_NG = /[、。，．」』）】!?！？・ーぁぃぅぇぉっゃゅょァィゥェォッャュョ…]/, TAIL_NG = /[「『（【]/;

const segmenter = typeof Intl !== 'undefined' && Intl.Segmenter ? new Intl.Segmenter('ja', { granularity: 'word' }) : null;
const words = s => segmenter ? [...segmenter.segment(s)].map(q => q.segment) : [...s];

/** 幅に収まるよう折る。読点・句点の後ろ、語の切れ目の順に選び、行の頭に「、」や「」」を置かない */
export function wrap(text, max, size) {
  const lines = [];
  let rest = [...String(text).trim()];
  while (widthOf(rest.join(''), size) > max) {
    let n = 0, w = 0;
    while (n < rest.length && w + em(rest[n]) * size <= max) w += em(rest[n++]) * size;
    n = Math.max(1, n);
    let k = n;
    const ends = new Set(); let e = 0;
    for (const w of words(rest.join(''))) ends.add(e += [...w].length);
    const ok = q => !HEAD_NG.test(rest[q] ?? '') && !TAIL_NG.test(rest[q - 1]);
    while (k > 1 && !(ok(k) && ends.has(k))) k--;
    if (k < n * .6) { k = n; while (k > 1 && !ok(k)) k--; }     // 長い一語は、途中で折る
    const soft = rest.slice(0, k).findLastIndex(c => /[、。」]/.test(c)) + 1;
    if (soft >= n * 0.55 && !HEAD_NG.test(rest[soft] ?? '')) k = soft;
    lines.push(rest.slice(0, k).join(''));
    rest = rest.slice(k);
  }
  return rest.length ? [...lines, rest.join('')] : lines;
}

/** 丸の中に入る行に、語の切れ目で分ける。三行に入らないときは、長さをそろえて分ける */
function ballRows(s, max) {
  if (s === 'いつも通り') return ['いつも', '通り'];
  if (s === TEMP_NAME) return ['いつも', '通り', '（仮）'];
  if (s === NO_NAME) return ['名前が', '無い'];
  if (s === LOW_NAME) return ['持ちこたえ', 'られない', '（仮）'];
  if (s === UNREAD) return ['？'];
  if (/^.{2,3}ている$/.test(s)) return [s.slice(0, -2), s.slice(-2)];
  const packed = [''];
  for (const w of words(s)) {
    if (packed.at(-1) && [...packed.at(-1) + w].length > max) packed.push('');
    packed[packed.length - 1] += w;
  }
  if (packed.length <= 3 && packed.every(q => [...q].length <= max + 1)) return packed;
  const c = [...s], n = Math.min(3, Math.ceil(c.length / max)), k = Math.ceil(c.length / n), rows = [];
  for (let i = 0; i < c.length; i += k) rows.push(c.slice(i, i + k).join(''));
  return rows;
}

export function text(x, y, s, { size = 16, fill = INK, bold = false, anchor = 'middle', halo = true } = {}) {
  const b = bold ? ' font-weight="700"' : '';
  const h = halo ? ` stroke="${WHITE}" stroke-width="5" stroke-linejoin="round" paint-order="stroke"` : '';
  return `<text x="${x.toFixed(0)}" y="${y.toFixed(0)}" font-size="${size}" fill="${fill}" text-anchor="${anchor}"${b}${h}>${esc(s)}</text>`;
}
export const stroke = (d, color, w, dash, marker) =>
  `<path d="${d}" fill="none" stroke="${color}" stroke-width="${w}"${dash ? ` stroke-dasharray="${dash}"` : ''}${marker ? ` marker-end="url(#${marker})"` : ''}/>`;

function ball(x, y, rows, { r = 42, color = INK, fill = PALE, dash = '', size = 17 } = {}) {
  const fit = Math.min(size, Math.floor((r * 1.75) / Math.max(...rows.map(s => widthOf(s, 1)))));
  const step = fit + 4;
  return `<circle cx="${x.toFixed(0)}" cy="${y.toFixed(0)}" r="${r}" fill="${fill}" stroke="${color}" stroke-width="3.5"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`
    + rows.map((s, i) => text(x, y + fit * .35 - (step / 2) * (rows.length - 1) + step * i, s, { size: fit, fill: color, bold: true, halo: false })).join('');
}
function stateBall(x, y, name, r) {
  const open = name === UNREAD || name === NO_NAME || name === LOW_NAME;
  return ball(x, y, ballRows(name, 3), open ? { r, color: MID, fill: WHITE, dash: '6 5' } : { r });
}
/** 表に書く値。見分けた言葉を先に、本文の様子を後ろに置く */
export function cell(v, p) {
  if (!(p in LEVELS)) return v[p];
  return pairText(v[p]);
}
export function pairText([level, note = '']) {
  return !note || note === level ? level : note.startsWith(level) ? note : `${level}。${note}`;
}

/* ---------- 重なりを見て、字の置き場所を選ぶ ---------- */
const hit = (a, b, m = 8) => Math.max(0, Math.min(a[2], b[2]) - Math.max(a[0], b[0]) + m) * Math.max(0, Math.min(a[3], b[3]) - Math.max(a[1], b[1]) + m);
function boxOf(x, y, rows, anchor) {
  const w = Math.max(...rows.map(r => widthOf(r.s, r.size)));
  const left = anchor === 'end' ? x - w : anchor === 'middle' ? x - w / 2 : x;
  return [left, y - rows[0].size, left + w, y + (rows.length - 1) * 21 + 4];
}
const labelRows = (kind, [main, sub]) => [
  { s: kind, size: 15 }, ...wrap(main, 170, 18).map(s => ({ s, size: 18, bold: true })), ...(sub ? wrap(sub, 170, 15).map(s => ({ s, size: 15 })) : []),
];

function place(rows, spots, solid, thin, area) {
  let best = null;
  for (const [i, [x, y, anchor]] of spots.entries()) {
    const box = boxOf(x, y, rows, anchor);
    const out = Math.max(0, area[0] - box[0]) + Math.max(0, box[2] - area[2]) + Math.max(0, area[1] - box[1]) + Math.max(0, box[3] - area[3]);
    const cost = solid.reduce((n, b) => n + hit(box, b), 0) + thin.reduce((n, b) => n + hit(box, b, 0), 0) + out * 40;
    if (!best || cost * 100 + i < best.score) best = { x, y, anchor, box, rows, cost, score: cost * 100 + i };
  }
  return best;
}

/** 線の通り道を、小さな箱の並びにする */
const along = (f, w) => Array.from({ length: 25 }, (_, i) => f(i / 24)).map(([x, y]) => [x - w, y - w, x + w, y + w]);

const GOAL_FIRST = 226, GOAL_TOP = 82, R = 42;

/** 場面の丸の横の位置。ふつうは等しい間。接点のある図は、場面の幅に合わせた位置を渡す */
const evenly = n => ({ W: 1280, goalX: 1205, xs: Array.from({ length: n }, (_, i) => 116 + (1085 - 116) / (n - 1) * i) });

function layout(d, drop, { W, goalX: GOAL_X, xs }) {
  const n = d.場面.length, ballY = 400 + drop, moved = d.目標.あと != null;
  const at = i => [xs[i], ballY], gap = i => xs[i + 1] - xs[i];   // i 番めの丸から、次の丸まで
  const goalOf = i => [GOAL_X, moved && i + 1 < d.目標.変わる場面 ? GOAL_FIRST : GOAL_TOP];
  const solid = [[46, 94, 606, 266], [GOAL_X - R - 4, GOAL_TOP - R - 4, W, GOAL_TOP + R + 4]], thin = [[24, GOAL_TOP - 4, 34, ballY]], labels = [], lines = [];
  solid.push(boxOf(GOAL_X - R - 12, GOAL_TOP - 12, [{ s: '目標・成果（To-Be）', size: 19 }], 'end'), boxOf(42, 292, [{ s: '現状と目標の差', size: 18 }, { s: '', size: 15 }], 'start'));
  if (moved) {
    solid.push([GOAL_X - 38, GOAL_FIRST - 38, GOAL_X + 38, GOAL_FIRST + 60], [GOAL_X - 6, GOAL_TOP + R, GOAL_X + 6, GOAL_FIRST - 34]);
    const rows = labelRows('Falling', ['目標が変わる', d.目標.変わり方 || '']);
    const l = { x: GOAL_X - 16, y: 144, anchor: 'end', rows, box: boxOf(GOAL_X - 16, 144, rows, 'end'), color: RUST, cost: 0 };
    labels.push(l); solid.push(l.box);
  }
  const names = d.場面.map((s, i) => {
    const w = Math.min(Math.min(i ? gap(i - 1) : Infinity, i < n - 1 ? gap(i) : Infinity) - 14, 210), [x, y] = at(i);
    const edge = i === 0 ? 2 * (x - 26) : i === n - 1 ? 2 * (W - 18 - x) : w;
    const rows = [...(i === 0 ? [{ s: '現状（As-Is）', size: 16, color: INK }] : []),
      ...wrap(s.名, Math.min(w, edge), 16).map(q => ({ s: q, size: 16, color: INK, bold: true })), ...(s.添え ? wrap(s.添え, Math.min(w, edge), 15).map(q => ({ s: q, size: 15, color: MID })) : [])];
    solid.push([x - R - 3, y - R - 3, x + R + 3, y + R + 3], boxOf(x, y + R + 21, rows, 'middle'));
    return { x, y: y + R + 21, rows };
  });
  // はじめに線を全部置き、そのあとで字の場所を探す
  d.矢印.forEach((m, i) => {
    const [x, y] = at(i), [gx, gy] = goalOf(i), dist = Math.hypot(gx - x, gy - y), ux = (gx - x) / dist, uy = (gy - y) / dist;
    const len = Math.min(gap(i) * .54, 200, dist - 130), acts = m.能動 != null;
    const tip = acts ? [x + ux * len, y + uy * len] : [x + R * .72, y - R * .72];
    const [nx, ny] = at(i + 1), end = [nx - R * .72 - 3, ny - R * .72 - 3], change = m.動き === '変わっている';
    const mid = [(tip[0] + end[0]) / 2 + (acts ? 30 : 0), Math.min(tip[1], end[1]) - (acts ? 26 : 34)];
    if (acts) lines.push({ d: `M${(x + ux * R).toFixed(0)},${(y + uy * R).toFixed(0)} L${tip[0].toFixed(0)},${tip[1].toFixed(0)}`, color: NAVY, w: m.静か ? 3 : 8, dash: m.静か ? '3 6' : '' });
    lines.push({ d: `M${(tip[0] + (acts ? 4 : 0)).toFixed(0)},${tip[1].toFixed(0)} Q${mid[0].toFixed(0)},${mid[1].toFixed(0)} ${end[0].toFixed(0)},${end[1].toFixed(0)}`, color: RUST, w: change ? 8 : 5, dash: change ? '14 7' : '10 6' });
    if (acts) thin.push(...along(t => [x + ux * (R + (len - R) * t), y + uy * (R + (len - R) * t)], 6));
    thin.push(...along(t => [0, 1].map(k => (1 - t) ** 2 * tip[k] + 2 * t * (1 - t) * mid[k] + t * t * end[k]), 5));
    m._ = { tip, mid, end, change, acts, x, y };
  });
  const area = [36, 66, W - 10, 490 + drop];
  const ups = [0, 12, 24, 36, 48, 60, 72, 84, 96, 108, 120];
  d.矢印.forEach((m, i) => {
    const { tip, change, acts, x, end } = m._;
    if (acts) {
      const rows = labelRows('能動', m.能動), h = (rows.length - 1) * 21;
      const spots = ups.flatMap(u => [[tip[0] - 8, tip[1] - 16 - h - u, 'end'], [tip[0] + 14, tip[1] - 16 - h - u, 'end'], [x - 20, tip[1] - 16 - h - u, 'start']])
        .concat([[x + R + 10, tip[1] + 40, 'start'], [x + R + 10, tip[1] + 60, 'start']]);
      const l = { ...place(rows, spots, solid, thin, area), color: NAVY }; labels.push(l); solid.push(l.box);
    }
    const rows = labelRows(change ? '変わっている' : 'Falling', m.なる), h = (rows.length - 1) * 21, top = Math.min(tip[1], end[1]) - (acts ? 24 : 32);
    const spots = ups.flatMap(u => [[tip[0] + 14, top - h - u, 'start'], [tip[0] - 6, top - h - u, 'start'], [end[0] + 30, top - h - u, 'middle'], [end[0] - 20, top - h - u, 'start']]);
    const l = { ...place(rows, spots, solid, thin, area), color: RUST }; labels.push(l); solid.push(l.box);
    delete m._;
  });
  return { at, names, lines, labels, cost: labels.reduce((s, l) => s + l.cost, 0), ballY, moved, drop, W, GOAL_X };
}

/** 重ならない置き方が見つかるまで、丸の段を少しずつ下げる。落ち着かなければ、いちばん重なりの少ないもの */
function bestLayout(d, geo = evenly(d.場面.length)) {
  let best = null;
  for (let drop = 0; drop <= 200; drop += 20) {
    const l = layout(d, drop, geo);
    if (!best || l.cost < best.cost) best = l;
    if (best.cost === 0) break;
  }
  return best;
}

/* ---------- 下の表 ---------- */
function columns(d) {
  const cols = [];
  d.場面.forEach((s, i) => {
    if (!blank(s)) cols.push({ head: nameOf(s) === UNREAD ? '？（読めない）' : nameOf(s), sub: s.名, v: s });
    if (d.矢印[i]?.動き === '変わっている') cols.push({ head: '→ 変わっている', sub: '', v: d.矢印[i].値, move: true });
  });
  return cols;
}
/** W は図の幅。named のときは、状態の名の下に場面の名も書く */
export function tablePart(d, top, W = 1280, named = false) {
  const cols = columns(d), left = 78, right = W - 18, w = (right - left) / cols.length, x = i => left + w * i, out = [], size = 14, pad = 12;
  const rows = [{ h: named ? 44 : 24, cells: cols.map((c, i) => ({ x: x(i), lines: named && c.sub ? [c.head, c.sub] : [c.head], bold: true, fill: c.move ? RUST : INK })) }];
  for (const p of PROPS) {
    const vals = cols.map(c => cell(c.v, p)), cells = [];
    for (let i = 0; i < vals.length;) {                       // 同じ値が続く所は、一つにまとめる（恐れだけ）
      let j = i + 1;
      while (p === '恐れ' && j < vals.length && vals[j] === vals[i]) j++;
      const same = p === '恐れ' && i === 0 && j === vals.length && j > 1;
      cells.push({ x: x(i), lines: wrap(vals[i] + (same ? '（ずっと、同じ）' : ''), w * (j - i) - pad, size), fill: MID });
      i = j;
    }
    rows.push({ p, h: Math.max(p === '恐れ' ? 24 : 38, 17 * Math.max(...cells.map(c => c.lines.length)) + 8), cells });
  }
  if (hasAccept(d)) {                                          // 五つの値の下に、受容の深さを添える
    const cells = cols.map((c, i) => ({ x: x(i), lines: c.v.受容 ? wrap(pairText(c.v.受容), w - pad, size) : [], fill: MID }));
    rows.push({ p: '受容', extra: true, h: Math.max(38, 17 * Math.max(...cells.map(c => c.lines.length)) + 8), cells });
  }
  const height = rows.reduce((n, r) => n + r.h, 0);
  out.push(`<rect x="16" y="${top}" width="${W - 32}" height="${height}" rx="10" fill="${PANEL}" stroke="${LINE}" stroke-width="1.5"/>`);
  cols.forEach((c, i) => c.move && out.push(`<rect x="${(x(i) - 8).toFixed(0)}" y="${top}" width="${w.toFixed(0)}" height="${height}" fill="${WARM}"/>`));
  let y = top;
  rows.forEach((r, k) => {
    if (k) out.push(`<path d="M16,${y} H${W - 16}" stroke="${r.extra ? MID : LINE}"${r.extra ? ' stroke-dasharray="6 5"' : ''}/>`);
    const base = n => y + r.h / 2 + 5 - 8.5 * (n - 1);
    if (r.p) out.push(text(26, base(1), r.p, { size, bold: true, anchor: 'start', halo: false }));
    for (const c of r.cells) c.lines.forEach((s, i) => out.push(text(c.x, base(c.lines.length) + 17 * i, s, { size, fill: c.fill, bold: c.bold, anchor: 'start', halo: false })));
    y += r.h;
  });
  return { svg: out.join('\n'), bottom: y };
}

const markers = (id, set) => `<defs>${Object.entries(set).map(([k, [c, q]]) =>
  `<marker id="${id}${k}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="${q}" markerHeight="${q}" markerUnits="userSpaceOnUse" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="${c}"/></marker>`).join('')}</defs>`;
export const titleOf = d => `${d.人}の心の状態遷移（${d.幅}の単位）`;
const LEAD = '右上の目標へ動くあいだに、状態が変わっていく。当てはめは Claude の読みで、診断ではない';
export function altOf(d) {
  const goal = d.目標.あと != null ? `目標は「${d.目標.はじめ}」から「${d.目標.あと}」へ変わる。` : `目標は「${d.目標.はじめ}」。`;
  return `${titleOf(d)}。左下が現状、右上が目標・成果。${d.場面.map(s => `${s.名}は${nameOf(s)}`).join('、')}。${goal}${hasTouch(d) ? `${d.相手}との接点は ${touchesOf(d).length} 個。` : ''}`;
}
export const must = d => { const bad = check(d); if (bad.length) throw new Error(bad.join('／')); return structuredClone(d); };
let serial = 0;

export function draw(input) {
  const d = must(input), g = gapPart(d);
  const table = tablePart(d, Math.max(506 + g.drop, g.bottom + 8)), H = Math.max(720, Math.ceil(table.bottom) + 16);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 ${H}" font-family="${FONT}" role="img" aria-label="${esc(altOf(d))}"><rect width="1280" height="${H}" fill="${WHITE}"/>${g.defs}${[table.svg, ...g.body].join('\n')}</svg>`;
}

/** 左下の現状から、右上の目標へ向かう図の部分。接点のある図（state-figure-touch.js）も、これを上の段に使う */
export function gapPart(d, geo) {
  const l = bestLayout(d, geo), { GOAL_X } = l, id = `sf${++serial}`, P = { i: `${id}i`, n: `${id}n`, r: `${id}r` };
  const bottom = Math.ceil(Math.max(...l.names.map(q => q.y + 19 * (q.rows.length - 1) + 8)));
  const o = [];
  // 左上の凡例
  o.push(`<rect x="46" y="94" width="560" height="172" rx="10" fill="${PANEL}" stroke="${LINE}" stroke-width="1.5"/>`);
  [['能動', NAVY, '目標へ向けて、環境に働きかける', y => stroke(`M66,${y + 5} L122,${y - 7}`, NAVY, 8, '', P.n)],
    ['Falling', RUST, '選ばずに、気づくとなっている', y => stroke(`M66,${y - 6} Q104,${y - 14} 118,${y + 9}`, RUST, 5, '10 6', P.r)],
    ['変わっている', RUST, 'Falling のうち、囚われがゆるむ動き', y => stroke(`M66,${y - 6} Q104,${y - 14} 118,${y + 9}`, RUST, 8, '14 7', P.r)],
    ['状態', INK, '五つのプロパティの組み合わせに付けた名前', y => `<circle cx="94" cy="${y}" r="14" fill="${PALE}" stroke="${INK}" stroke-width="3.5"/>`],
  ].forEach(([k, c, e, mark], i) => {
    const y = 120 + i * 39;
    o.push(mark(y), text(138, y + 6, k, { size: 17, fill: c, bold: true, anchor: 'start', halo: false }), text(262, y + 6, e, { size: 15.5, anchor: 'start', halo: false }));
  });
  // 現状と目標の差、目標の動き
  o.push(`<path d="M28,${GOAL_TOP} H${GOAL_X - R}" stroke="${MID}" stroke-width="1.2" stroke-dasharray="2 6"/>`,
    `<path d="M28,${l.ballY} V${GOAL_TOP + 3}" stroke="${MID}" stroke-width="2.5" marker-start="url(#${P.i})" marker-end="url(#${P.i})"/>`);
  if (l.moved) o.push(stroke(`M${GOAL_X},${GOAL_FIRST - 36} V${GOAL_TOP + R + 3}`, RUST, 5, '10 6', P.r));
  for (const q of l.lines) o.push(stroke(q.d, q.color, q.w, q.dash, q.color === NAVY ? P.n : P.r));
  d.場面.forEach((s, i) => o.push(stateBall(...l.at(i), nameOf(s), R)));
  if (l.moved) o.push(ball(GOAL_X, GOAL_FIRST, ballRows(d.目標.はじめ, 4), { r: 34, color: MID, fill: WHITE, dash: '6 5', size: 15 }), text(GOAL_X, GOAL_FIRST + 53, 'はじめの目標', { size: 15, fill: MID }));
  o.push(ball(GOAL_X, GOAL_TOP, ballRows(l.moved ? d.目標.あと : d.目標.はじめ, 4), { fill: WHITE }));
  for (const q of l.names) q.rows.forEach((r, i) => o.push(text(q.x, q.y + 19 * i, r.s, { size: r.size, fill: r.color, bold: r.size > 15 })));
  for (const q of l.labels) q.rows.forEach((r, i) => o.push(text(q.x, q.y + 21 * i, r.s, { size: r.size, fill: q.color, bold: r.bold, anchor: q.anchor })));
  o.push(text(GOAL_X - R - 12, GOAL_TOP - 12, '目標・成果（To-Be）', { size: 19, bold: true, anchor: 'end' }),
    text(42, 292, 'ギャップ', { size: 18, fill: MID, bold: true, anchor: 'start' }), text(42, 313, '現状と目標の差', { size: 15, fill: MID, anchor: 'start' }),
    text(28, 34, titleOf(d), { size: 23, bold: true, anchor: 'start' }), text(28, 58, LEAD, { size: 15, fill: MID, anchor: 'start' }));
  return { body: o, bottom, drop: l.drop, ballY: l.ballY, defs: markers(id, { i: [MID, 16], n: [NAVY, 23], r: [RUST, 21] }) };
}

/** 狭い版。上から下へ並べ、五つの値を場面ごとに添える */
export function drawNarrow(input) {
  const d = must(input), id = `sn${++serial}`, X = 62, TX = 122, W = 430, wide = W - TX - 12, o = [];
  const put = (y, s, opt) => { const rows = wrap(s, opt.max ?? wide, opt.size); rows.forEach((q, i) => o.push(text(opt.x ?? TX, y + (opt.size + 5) * i, q, { anchor: 'start', halo: false, ...opt }))); return y + (opt.size + 5) * rows.length; };
  let y = put(28, titleOf(d), { x: 12, max: W - 24, size: 18, bold: true });
  y = put(y, '上から下へ、目標に向かう。当てはめは Claude の読みで、診断ではない', { x: 12, max: W - 24, size: 14, fill: MID }) + 34;
  const values = (v, from, prev) => {
    for (const p of PROPS) {
      if (p === '恐れ' && prev && prev.恐れ === v.恐れ) continue;
      o.push(text(TX, from, p, { size: 14, bold: true, anchor: 'start', halo: false }));
      from = put(from, cell(v, p), { x: TX + 52, max: wide - 52, size: 14, fill: MID });
    }
    if (v.受容) {
      o.push(text(TX, from, '受容', { size: 14, bold: true, anchor: 'start', halo: false }));
      from = put(from, pairText(v.受容), { x: TX + 52, max: wide - 52, size: 14, fill: MID });
    }
    return from;
  };
  // 接点。丸の色がだれから始めたか、添えた字が予定との合い方
  const touches = (list, from) => {
    o.push(text(TX, from, `${d.相手}とのやりとり`, { size: 14, bold: true, anchor: 'start', halo: false }));
    from += 20;
    for (const t of list) {
      const c = FROM[t.から], off = t.予定 !== 'planned';
      o.push(t.形 === '動作' ? `<rect x="${TX + 1}" y="${from - 11}" width="12" height="12" rx="3" fill="${WHITE}" stroke="${c}" stroke-width="3.5"/>` : `<circle cx="${TX + 7}" cy="${from - 5}" r="6" fill="${WHITE}" stroke="${c}" stroke-width="3.5"/>`);
      from = put(from, `${t.名}（${t.から === '相手' ? d.相手 : t.から === '本人' ? d.人 : 'ほかの者'}から・${t.形}）`, { x: TX + 22, max: wide - 22, size: 14 });
      if (off) from = put(from, PLAN[t.予定], { x: TX + 22, max: wide - 22, size: 14, fill: t.予定 === 'failing' ? '#b91c1c' : MID, bold: true });
      if (t.言葉) from = put(from, `${d.人}：${quoted(t.言葉)}`, { x: TX + 22, max: wide - 22, size: 14, fill: MID });
      from += 4;
    }
    return from;
  };
  d.場面.forEach((s, i) => {
    const top = y, name = nameOf(s), m = d.矢印[i];
    o.push(stateBall(X, top + 14, name, 38));
    if (i === 0) o.push(text(TX, top - 12, '現状（As-Is）', { size: 14, fill: MID, anchor: 'start', halo: false }));
    y = put(top + 10, s.名, { size: 16, bold: true });
    if (s.添え) y = put(y, s.添え, { size: 14, fill: MID });
    if (!blank(s)) y = values(s, y + 4, d.場面[i - 1]);
    if (s.接点?.length) y = touches(s.接点, y + 10);
    if (!m) { y = Math.max(y, top + 70) + 16; return; }
    let a = Math.max(top + 58, 0), b = y + 14;
    if (m.能動 != null) {
      const from = b; b = put(put(b + 12, '能動', { size: 13, fill: NAVY }), m.能動[0], { size: 16, fill: NAVY, bold: true });
      if (m.能動[1]) b = put(b, m.能動[1], { size: 14, fill: NAVY });
      o.push(stroke(`M${X},${a} V${b - 4}`, NAVY, m.静か ? 2.5 : 6, m.静か ? '3 5' : '', `${id}n`)); a = Math.max(from, b);
    }
    const change = m.動き === '変わっている';
    b = put(put(b + 14, change ? '変わっている' : 'Falling', { size: 13, fill: RUST }), m.なる[0], { size: 16, fill: RUST, bold: true });
    if (m.なる[1]) b = put(b, m.なる[1], { size: 14, fill: RUST });
    if (change) b = values(m.値, b + 4, s);
    y = b + 40;
    o.push(stroke(`M${X},${a + 4} V${y - 30}`, RUST, change ? 6 : 4, '9 5', `${id}r`));
  });
  const g = d.目標, box = y; o.push(''); const slot = o.length - 1;
  y = put(y + 28, '目標・成果（To-Be）', { x: 28, max: W - 56, size: 15, bold: true });
  y = put(y + 4, (g.あと != null ? 'はじめ：' : '') + g.はじめ, { x: 28, max: W - 56, size: 14.5, fill: MID });
  if (g.あと != null) y = put(y + 2, `途中から：${g.あと}`, { x: 28, max: W - 56, size: 14.5, fill: MID });
  o[slot] = `<rect x="12" y="${box.toFixed(0)}" width="406" height="${(y - box).toFixed(0)}" rx="10" fill="${WHITE}" stroke="${INK}" stroke-width="2.5"/>`;
  if (hasTouch(d)) y = put(y + 26, CREDIT, { x: 12, max: W - 24, size: 13, fill: MID });
  const H = Math.ceil(y + 14);
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="${FONT}" role="img" aria-label="${esc(altOf(d))}"><rect width="${W}" height="${H}" fill="${WHITE}"/>${markers(id, { n: [NAVY, 17], r: [RUST, 17] })}${o.join('\n')}</svg>`;
}

/** 本人の言葉は、かぎ括弧を付けて見せる */
export const quoted = s => s.trim().startsWith('「') ? s.trim() : `「${s.trim()}」`;

// 比べる前に、空白とふりがな（《…》・かなだけの括弧）を外す
const plain = s => s.replace(/《[^》]*》|[（(][ぁ-ゖァ-ヺー\s]+[）)]|[｜|\s]/g, '');
/** 値に引いた「…」のうち、読んだ文章に無いもの。Claude が言い換えた引用を見つける */
export function missingQuotes(d, source) {
  const body = plain(source), found = new Set();
  const visit = v => {
    if (typeof v === 'string') for (const [, q] of v.matchAll(/「([^「」]+)」/g)) { if (!q.split(/…+/).every(t => body.includes(plain(t).replace(/。$/, '')))) found.add(q); }
    else if (v && typeof v === 'object') Object.values(v).forEach(visit);
  };
  visit([d.場面, d.矢印, touchesOf(d).filter(t => t.言葉).map(t => quoted(t.言葉))]);
  return [...found];
}

/** 試験のために、字の重なりの大きさを返す（0 なら重なっていない） */
export const overlap = input => bestLayout(must(input)).cost;
