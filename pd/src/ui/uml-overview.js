// uml-overview.js — 「UML 全体図 - 目次」（reader/uml-overview.html）の図を描く（2026-12-27）。ほかのページの小窓（openDialog）も、同じ図を使う。
// 並べ方は ../content/uml-overview.json（手で直す）。クラスと関連の線は page-relations.json（UML の印から自動で作る）。
// views の一つが「並べ替える」ボタン一つになる。並べ方の計算は uml-overview-layout.js、三次元と点の形は uml-overview-parts.js の部品を使う。
import { KINDS, KIND, load, el, svg, button, pageLink, shape, drawBall } from './uml-overview-parts.js';
import { arrange, rows, settle, BOX } from './uml-overview-layout.js';

const LINES = [['関連', 'rel', '関連（ページの UML の印）'], ['要る', 'need', '要る（試し。矢の先が、要るもの）'], ['助け', 'help', '助け（試し。矢の先が、助けるもの）']];
const LINE = Object.fromEntries(LINES.map(([kind, key]) => [kind, key]));

/** 平面の図：重ねた所で、スペースを押したままスクロールすると、指している所を中心に大きさが変わる。
   スペースだけを押して離したときは、選んでいるボタンや箱を、いつものとおり押したことにする */
function spaceZoom(box, root, changed) {
  let held = false, used = false;
  const down = (e) => {
    if (e.key !== ' ' || e.target.closest?.('input, textarea')) return;
    e.preventDefault(); // ページが下へ送られないように
    e.stopPropagation();
    if (!held) used = false;
    held = true;
  };
  const up = (e) => {
    if (e.key !== ' ' || !held) return;
    e.preventDefault();
    e.stopPropagation();
    held = false;
    if (!used) e.target.closest?.('button, summary, [role="button"]')?.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true }));
  };
  const blur = () => { held = false; };
  const leave = () => {
    held = false;
    removeEventListener('keydown', down, true);
    removeEventListener('keyup', up, true);
    removeEventListener('blur', blur);
  };
  box.addEventListener('pointerenter', () => {
    addEventListener('keydown', down, true);
    addEventListener('keyup', up, true);
    addEventListener('blur', blur);
  });
  box.addEventListener('pointerleave', leave);
  box.addEventListener('wheel', (e) => {
    if (!held) return;
    e.preventDefault();
    used = true;
    const r = root.getBoundingClientRect(), side = Math.min(r.width, r.height), fit = Math.min(box.clientWidth, box.clientHeight);
    const fx = (e.clientX - r.left - (r.width - side) / 2) / side, fy = (e.clientY - r.top - (r.height - side) / 2) / side;
    const step = (e.deltaY || e.deltaX) * [1, 16, 400][e.deltaMode]; // Shift などで横に送られる環境もある
    const next = Math.min(Math.max(fit * 6, 3000), side * Math.exp(-Math.max(-100, Math.min(100, step)) * 0.004));
    const on = next > fit;
    changed(on);
    root.style.width = root.style.height = on ? `${next}px` : '';
    if (!on) return;
    const n = root.getBoundingClientRect();
    box.scrollLeft += n.left + fx * next - e.clientX;
    box.scrollTop += n.top + fy * next - e.clientY;
  }, { passive: false });
  return leave;
}

function drawFlat(view, a, at, pick, zoomed) {
  const h = a.half;
  const root = svg('svg', { viewBox: `${-h} ${-h} ${2 * h} ${2 * h}`, role: 'group', 'aria-label': `UML全体図。${view.button.replace(/並べ替える$/, '並べた')}平面の図` });
  const defs = svg('defs', {});
  LINES.slice(1).forEach(([, key]) => defs.append(svg('marker', { id: `uo-tip-${key}`, viewBox: '0 0 10 10', refX: 9, refY: 5, markerWidth: 13, markerHeight: 13, markerUnits: 'userSpaceOnUse', orient: 'auto' }, svg('path', { class: `uo-tip-${key}`, d: 'M0 0L10 5L0 10z' }))));
  root.append(defs);
  a.rings.forEach((r) => root.append(svg('circle', { class: 'pr-ring', r })));
  view.layers.map((l, i) => i).reverse().forEach((i) => root.append(svg('circle', { class: 'uo-disc', r: a.rims[i], fill: view.layers[i].color || '#eef2f7' })));

  const lines = a.links.filter((l) => l.path).map((l) => {
    const p = svg('path', { class: `uo-line uo-line--${LINE[l.kind]}${l.tree === false ? ' is-far' : ''}`, d: l.path });
    if (l.kind !== '関連') p.setAttribute('marker-end', `url(#uo-tip-${LINE[l.kind]})`);
    if (l.when) p.setAttribute('stroke-dasharray', '9 6');
    root.append(p);
    return [l, p];
  });

  const nodes = {};
  const node = (name, ...inside) => {
    const g = svg('g', { class: 'pr-node', tabindex: 0, role: 'button', 'aria-label': name }, svg('title', {}, name), ...inside);
    g.addEventListener('click', () => pick(name));
    g.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); pick(name); } });
    root.append(g);
    nodes[name] = g;
    return g;
  };
  Object.entries(a.at).forEach(([name, [x, y]]) => {
    const words = rows(name, 5.8), size = Math.min(19, 106 / Math.max(...words.map((s) => [...s].reduce((n, c) => n + (/[ -~]/.test(c) ? 0.58 : 1), 0))));
    const strong = view.layers[a.layerOf[name]].strong;
    const g = node(name, svg('rect', { class: `uo-box${strong ? ' is-strong' : ''}`, x: x - BOX.w / 2, y: y - BOX.h / 2, width: BOX.w, height: BOX.h, rx: 8 }), shape(KIND[at[name].type], x - BOX.w / 2 + 10, y - BOX.h / 2 + 10, 5));
    words.forEach((s, i) => g.append(svg('text', { x, y: y + size * 0.36 + (size + 3) * (i - (words.length - 1) / 2), 'font-size': size, 'text-anchor': 'middle' }, s)));
  });
  Object.entries(a.outer).forEach(([name, o]) => {
    const turn = o.angle * 180 / Math.PI, back = Math.cos(o.angle) < 0, side = back ? -1 : 1;
    const g = node(name, svg('rect', { x: back ? -o.radius - 235 : o.radius - 14, y: -20, width: 249, height: 40, fill: 'transparent' }), shape(KIND[at[name].type], side * o.radius, 0, 7), svg('circle', { class: 'pr-over', cx: side * o.radius, cy: 0, r: 13 }));
    g.setAttribute('transform', `rotate(${(turn + (back ? 180 : 0)).toFixed(2)})`);
    o.rows.forEach((s, i) => g.append(svg('text', { x: side * (o.radius + 13), y: 6 + 19 * (i - (o.rows.length - 1) / 2), 'font-size': 19, 'text-anchor': back ? 'end' : 'start' }, s)));
  });

  view.layers.forEach((l, i) => { if (a.radii[i]) root.append(svg('text', { class: 'uo-layer', x: 0, y: 17 - a.rims[i], 'text-anchor': 'middle' }, l.name)); });
  (view.hubs || []).forEach((c) => { const [x, y] = a.at[c.class]; root.append(svg('text', { class: 'uo-layer', x, y: y + BOX.h / 2 + 24, 'text-anchor': 'middle' }, c.side)); });
  const box = el('div', 'pr-flat uo-flat', root);
  const leave = spaceZoom(box, root, (on) => { box.classList.toggle('is-big', on); zoomed(on); });
  const center = (g) => {
    const r = g.getBoundingClientRect(), b = box.getBoundingClientRect();
    box.scrollLeft += (r.left + r.right - b.left - b.right) / 2;
    box.scrollTop += (r.top + r.bottom - b.top - b.bottom) / 2;
  };
  return {
    box,
    leave,
    select(name, near) {
      box.classList.toggle('is-on', !!name);
      Object.entries(nodes).forEach(([k, g]) => { g.classList.toggle('is-hit', !!name && (k === name || near.has(k))); g.classList.toggle('is-me', k === name); });
      lines.forEach(([l, p]) => p.classList.toggle('is-hit', !!name && (l.a === name || l.b === name)));
      if (nodes[name] && box.classList.contains('is-big')) center(nodes[name]);
    },
    size(on, name) {
      box.classList.toggle('is-big', on);
      root.style.width = root.style.height = '';
      if (on) center(nodes[name] || root.querySelector('.uo-disc:last-of-type'));
    },
  };
}

let turning = !matchMedia('(prefers-reduced-motion: reduce)').matches; // 三次元の図を、自動で回すか。並べ方を替えても引き継ぐ

/** 一つの並べ方の、図と説明の一組 */
function build(given, base, first, start) {
  const view = settle(given, base), auto = !!view.auto, core = view.hubs ? '二つの入口' : 'まんなか';
  const a = arrange(view, base);
  const at = Object.fromEntries(base.nodes.map((n) => [n.name, n]));
  const notes = Object.fromEntries(view.layers.flatMap((l) => l.classes.map((c) => [c.class, c])));
  const wait = Object.fromEntries((view.undecided || []).map((x) => [x.class, x.why]));
  const near = {};
  a.links.forEach((l) => { (near[l.a] ||= new Set()).add(l.b); (near[l.b] ||= new Set()).add(l.a); });
  const group = (n) => [n, ...Object.keys(a.inside).filter((k) => a.inside[k] === n)];
  const says = (n, m) => base.links.filter((l) => (group(n).includes(l.a) && group(m).includes(l.b)) || (group(m).includes(l.a) && group(n).includes(l.b))).flatMap((l) => l.says);

  const root = el('div', 'uo-view');
  const info = el('div', 'pr-info');
  info.setAttribute('aria-live', 'polite');
  const count = el('p', 'pr-small');
  let chosen = '';
  const select = el('select', '', new Option('（全部を見る）', ''), ...base.nodes.map((n) => new Option(n.name, n.name)));
  select.addEventListener('change', () => pick(select.value));
  const clear = button('', '選択を外す', () => { pick(''); select.focus(); });
  const go = (name) => button('pr-go', name, () => { pick(name); info.querySelector('.pr-info__title').focus(); });

  const flat = drawFlat(view, a, at, pick, (on) => big.setAttribute('aria-pressed', on));
  const middle = view.layers[0].classes.length === 1 ? view.layers[0].classes[0].class : '';
  const ball = drawBall({ center: middle, core, ball: { shells: a.shells }, links: a.links, nodes: base.nodes.filter((n) => a.ball[n.name]).map((n) => ({ name: n.name, type: n.type, ball: a.ball[n.name] })) }, pick, (t) => { count.textContent = t; });

  function pick(name) {
    name = a.inside[name] || name;
    chosen = at[name] ? name : '';
    select.value = chosen;
    clear.disabled = !chosen;
    flat.select(chosen, near[chosen] || new Set());
    ball.select(chosen, near[chosen] || new Set());
    show();
  }
  function show() {
    info.replaceChildren();
    info.scrollTop = 0;
    const n = at[chosen];
    if (!n) { info.append(el('p', '', view.lead), el('p', '', auto ? '名前を押すと、つながる相手と、どう関わるかの文が、ここに出ます。' : '箱か名前を押すと、置いた根拠の文と、つながる相手が、ここに出ます。')); return; }
    const title = el('p', 'pr-info__title', n.name);
    title.tabIndex = -1;
    const layer = view.layers[a.layerOf[chosen]], c = notes[chosen];
    const paths = (view.hubs || []).map((x, i) => (chosen in a.far[i] && x.class !== chosen ? `${x.class}から線を ${a.far[i][chosen]} 本` : '')).filter(Boolean).join('、');
    const where = auto ? (layer ? (view.hubs ? `二つの入口の一つ（${c.side}）。${paths ? `${paths}たどると届きます。` : ''}` : 'まんなか。') : !a.step[chosen] ? `${core}から届く線がありません。` : view.hubs ? `${paths}たどると届きます。` : `まんなかから、線を ${a.step[chosen]} 本たどると届きます。`) : layer ? `層は「${layer.name}」。` : a.step[chosen] ? `層の外。線を ${a.step[chosen]} 本たどると、層の中に届きます。` : '層の外。層の中へ届く線がありません。';
    info.append(title, el('p', '', `${n.type}。${where} `, pageLink('ページを開く', n.path)));
    if (c?.quote) info.append(el('p', '', `「${c.quote}」`, ' ', el('small', '', '（', pageLink(`${c.from || chosen}のページ`, at[c.from || chosen].path), '）')));
    if (c?.note) info.append(el('p', '', c.note));
    if (wait[chosen]) info.append(el('p', '', `迷って、層に入れていません。${wait[chosen]}。`));
    group(chosen).slice(1).forEach((k) => info.append(el('p', '', 'この中に含めているもの：', pageLink(k, at[k].path))));
    const trial = (view.lines || []).filter((l) => l.from === chosen || l.to === chosen);
    if (trial.length) info.append(el('p', 'pr-info__head', `試しの線 ${trial.length}`), el('ul', '', ...trial.map((l) => {
      const out = l.from === chosen, other = out ? l.to : l.from;
      const how = l.kind === '要る' ? (out ? 'が要る' : 'に要る') : (out ? 'に助けられる' : 'を助ける');
      return el('li', '', go(other), ` ${how}${l.when ? `（${l.when}）` : ''}`, el('p', '', `「${l.text}」`));
    })));
    const mine = [...new Set(base.links.filter((l) => group(chosen).includes(l.a) || group(chosen).includes(l.b)).map((l) => (group(chosen).includes(l.a) ? l.b : l.a)).map((k) => a.inside[k] || k))].filter((k) => k !== chosen);
    if (mine.length) info.append(el('p', 'pr-info__head', `関連の線でつながる相手 ${mine.length}`), el('ul', '', ...mine.map((k) => el('li', '', go(k), ' ', el('small', '', at[k].type),
      ...says(chosen, k).map(([who, text]) => el('p', '', text, ' ', el('small', '', `（印は「${who}」のページ）`)))))));
  }

  const big = button('', '大きく見る', () => size(big.getAttribute('aria-pressed') !== 'true'));
  const size = (on) => { big.setAttribute('aria-pressed', on); flat.size(on, chosen); };
  big.setAttribute('aria-pressed', 'false');
  const plus = button('', '＋', () => ball.zoom(1.3)), minus = button('', '−', () => ball.zoom(1 / 1.3));
  plus.setAttribute('aria-label', '大きくする');
  minus.setAttribute('aria-label', '小さくする');
  const spin = button('', '', () => { turning = !turning; showSpin(); });
  const showSpin = () => { spin.textContent = turning ? '回転を止める' : '回転させる'; ball.turn(turning); };
  showSpin();
  const tools2 = el('span', 'pr-tools__set', big, el('span', 'pr-small uo-hint', 'スペース＋スクロールでもできます')), tools3 = el('span', 'pr-tools__set', spin, plus, minus, button('', '向きを戻す', () => ball.home()));
  const legend = el('p', 'pr-kinds', ...LINES.filter(([k]) => a.links.some((l) => l.kind === k)).map(([, key, text]) => el('span', '', el('i', `uo-key uo-key--${key}`), ` ${text}`)));
  const view2 = el('div', '', flat.box, legend), view3 = el('div', '', ball.canvas, count);
  const looks = [button('', '平面', () => look(false)), button('', '三次元', () => look(true))];
  function look(three) {
    root.three = three;
    looks[0].setAttribute('aria-pressed', !three);
    looks[1].setAttribute('aria-pressed', three);
    view2.hidden = tools2.hidden = three;
    view3.hidden = tools3.hidden = !three;
    if (three) ball.select(chosen, near[chosen] || new Set());
  }
  const set = el('span', 'pr-tools__set', ...looks);
  set.setAttribute('role', 'group');
  set.setAttribute('aria-label', '見せ方');
  const names = (list, why) => el('ul', why ? '' : 'pr-names', ...list.map((k) => el('li', '', pageLink(k, at[k].path), why ? `：${why[k]}` : '')));
  const undecided = Object.keys(wait).filter((k) => at[k]);
  const outside = el('details', 'pr-outside', el('summary', '', auto ? `${core}から線の届かないもの（${a.apart.length}）` : `迷って層に入れていないもの（${undecided.length}）と、線の届かないもの（${a.apart.length}）`),
    ...(auto ? [] : [el('p', 'pr-info__head', '迷って層に入れていないもの'), names(undecided, wait), el('p', 'pr-info__head', '層の中へ届く線の無いもの')]), names(a.apart));
  root.append(el('div', 'pr-tools', set, el('label', '', '選ぶ ', select), clear, tools2, tools3),
    el('p', 'pr-kinds', ...KINDS.map(([name, key, sign]) => el('span', '', el('b', `pr-c-${key}`, sign), ` ${name}`))),
    el('div', 'pr-see', el('div', 'pr-see__fig', view2, view3), info), outside, el('p', 'pr-small', `この並べ方を作った日：${view.date}`));
  look(!!start);
  pick(first || '');
  root.start = () => { if (root.clientWidth < 700) size(true); };
  root.chosen = () => chosen;
  root.leave = flat.leave;
  return root;
}

let ready = null;
/** 見た目と二つの JSON を読む。並べ方は手で直す JSON なので、いつも新しいものを読む */
export function prepare() {
  ready ||= Promise.all([load(), fetch(new URL('../content/uml-overview.json', import.meta.url), { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`uml-overview.json: ${r.status}`); return r.json(); }), new Promise((done, fail) => {
    const link = el('link');
    link.rel = 'stylesheet';
    link.href = new URL('../styles/uml-overview.css', import.meta.url);
    link.onload = done;
    link.onerror = () => { link.remove(); fail(new Error('uml-overview.css')); };
    document.head.append(link);
  })]).catch((error) => { ready = null; throw error; });
  return ready;
}

/** 並べ方のボタンと図の一組。画面に置いてから start を呼ぶ */
function whole(base, d) {
  const root = el('div', 'pr is-ready'), stage = el('div', '');
  const buttons = d.views.map((v) => button('', v.button, () => open(v)));
  let now = null;
  function open(v, first) {
    d.views.forEach((x, i) => buttons[i].setAttribute('aria-pressed', x === v));
    const next = build(v, base, first ?? now?.chosen(), now?.three);
    now?.leave(); // 前の図が見ていたキーを放す
    stage.replaceChildren(next);
    now = next;
    next.start();
  }
  const group = el('div', 'pr-tools', ...buttons);
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', '並べ方');
  root.append(group, stage);
  return { root, leave: () => now?.leave(), start: (id, first) => open(d.views.find((v) => v.id === id) || d.views[0], first || '') };
}

/** 図だけのページ：静的な一覧を、図に置き換える */
async function mountPage(place) {
  const [base, d] = await prepare();
  const ask = new URLSearchParams(location.search), fig = whole(base, d);
  place.replaceWith(fig.root);
  fig.start(ask.get('view'), ask.get('select'));
}

let dialog = null, opener = null;
/** ほかのページ：リンクカードの「概要」（page-summary.js）から、図を小窓で開く。from は押したボタンで、閉じたら戻る所 */
export async function openDialog(from) {
  const [base, d] = await prepare();
  if (!dialog) {
    dialog = el('dialog', 'peek uml-overview-dialog');
    dialog.setAttribute('aria-labelledby', 'uml-overview-title');
    const title = el('p', 'peek__title', 'UML全体図 ');
    title.id = 'uml-overview-title';
    const close = button('peek__close', '×', () => dialog.close());
    close.setAttribute('aria-label', '閉じる');
    const more = pageLink('図だけのページを開く', 'reader/uml-overview.html');
    more.className = 'peek__go';
    /* 図の読み方は、小窓の中で開け閉めする */
    const reading = el('div', 'uo-reading', ...d.views.flatMap((v) => [el('p', '', el('b', '', v.button)), el('ul', '', ...v.reading.map((t) => el('li', '', t)))]));
    reading.id = 'uml-overview-dialog-reading';
    reading.hidden = true;
    const info = el('a', 'info-i');
    info.tabIndex = 0; // href を付けると、ページの中のリンクとして扱われ、URL が変わる
    info.setAttribute('role', 'button');
    const flip = () => { reading.hidden = !reading.hidden; info.setAttribute('aria-expanded', !reading.hidden); };
    info.addEventListener('click', flip);
    info.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); flip(); } });
    info.setAttribute('aria-label', 'この図の読み方について');
    info.setAttribute('aria-controls', reading.id);
    info.setAttribute('aria-expanded', 'false');
    title.append(info);
    dialog.append(el('div', 'peek__head', title, close), reading, el('div', 'peek__body'), el('div', 'peek__foot', more));
    dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => {
      dialog.fig?.leave();
      dialog.querySelector('.peek__body').replaceChildren();
      opener?.focus({ preventScroll: true });
    });
    (document.querySelector('.reader-article') || document.body).append(dialog);
  }
  if (dialog.open) return;
  opener = from;
  const fig = whole(base, d), body = dialog.querySelector('.peek__body');
  dialog.fig = fig;
  body.replaceChildren(fig.root);
  dialog.showModal();
  fig.start();
  body.scrollTop = 0;
  dialog.querySelector('.peek__close').focus();
}

const place = document.querySelector('[data-uml-overview]');
if (place) mountPage(place).catch((error) => console.error(error));
