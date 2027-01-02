// uml-overview.js — 「UML 全体図 - 目次」（reader/uml-overview.html）の図を描く（2026-12-27）。ほかのページの小窓（openDialog）も、同じ図を使う。
// 並べ方は ../content/uml-overview.json（手で直す）。クラスと関連の線は page-relations.json（UML の印から自動で作る）。
// views の一つが「並べ替える」ボタン一つになる。並べ方の計算は uml-overview-layout.js、三次元と点の形は uml-overview-parts.js の部品を使う。
import { KINDS, KIND, load, el, svg, button, pageLink, shape, drawBall, t, setWords } from './uml-overview-parts.js';
import { arrange, rows, settle, limit, narrow, BOX } from './uml-overview-layout.js';

const LINES = [['関連', 'rel', '関連（ページの UML の印）'], ['要る', 'need', '要る（試し。矢の先が、要るもの）'], ['助け', 'help', '助け（試し。矢の先が、助けるもの）']];
const OPEN_AGAIN = 600; // 選んだ直後の続けた押しでは、ページを開かない（ミリ秒）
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

function drawFlat(view, a, at, press, zoomed) {
  const h = a.half;
  const root = svg('svg', { viewBox: `${-h} ${-h} ${2 * h} ${2 * h}`, role: 'group', 'aria-label': t('UML 全体図。#平面の図', view.button.replace(/並べ替える$/, '並べた')) });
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
    const g = svg('g', { class: 'pr-node', tabindex: 0, role: 'button', 'aria-pressed': false, 'aria-label': name }, svg('title', {}, name), ...inside);
    // もう一度押してページを開くのは、人の手の押し（isTrusted）と Enter だけ。スペースは大きさを変えるのにも使うので、選ぶだけ
    g.addEventListener('click', (e) => press(name, e.isTrusted && e.detail < 2));
    g.addEventListener('keydown', (e) => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); if (!e.repeat) press(name, e.key === 'Enter'); } });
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
      Object.entries(nodes).forEach(([k, g]) => { g.classList.toggle('is-hit', !!name && (k === name || near.has(k))); g.classList.toggle('is-me', k === name); g.setAttribute('aria-pressed', k === name); });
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
  const set0 = settle(given, base), view = { ...set0, layers: set0.layers.map((l) => ({ ...l, name: t(l.name) })) }, auto = !!view.auto, core = t(view.hubs ? '二つの入口' : 'まんなか').toLowerCase();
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
  const count = el('p', 'pr-small');
  const tag = el('p', 'uo-tag'); // 選んだ言葉のページへの入口。図の前にあり、読み上げもここだけが知らせる
  tag.setAttribute('role', 'status');
  let chosen = '', since = 0;
  const select = el('select', '', new Option(t('（全部を見る）'), ''), ...base.nodes.map((n) => new Option(n.name, n.name)));
  select.addEventListener('change', () => pick(select.value));
  const clear = button('', t('選択を外す'), () => { pick(''); select.focus(); });
  const go = (name) => button('pr-go', name, () => { pick(name); info.querySelector('.pr-info__title').focus(); });

  const flat = drawFlat(view, a, at, press, (on) => markBig(on));
  const middle = view.layers[0].classes.length === 1 ? view.layers[0].classes[0].class : '';
  const ball = drawBall({ center: middle, core, ball: { shells: a.shells }, links: a.links, nodes: base.nodes.filter((n) => a.ball[n.name]).map((n) => ({ name: n.name, type: n.type, ball: a.ball[n.name] })) }, pick, (t) => { count.textContent = t; });

  /** 図の箱か名前を押したとき。選んである箱なら、そのページを開く */
  function press(name, again) {
    if (again && chosen && (a.inside[name] || name) === chosen && performance.now() - since > OPEN_AGAIN) location.href = pageLink('', at[chosen].path).href;
    else pick(name);
  }
  function pick(name) {
    name = a.inside[name] || name;
    if (name !== chosen) since = performance.now();
    chosen = at[name] ? name : '';
    select.value = chosen;
    clear.disabled = !chosen;
    flat.select(chosen, near[chosen] || new Set());
    ball.select(chosen, near[chosen] || new Set());
    tag.replaceChildren(chosen ? pageLink(t('「#」のページを開く', chosen), at[chosen].path) : t('箱か名前を押すと、つながる相手が濃く残ります'));
    show();
  }
  /** 未完成のタグのあるクラスの箱：名・プロパティ・メソッドの三つの欄。足りないものは、その欄の下に出す */
  const classBox = (n) => {
    const part = (name, items) => el('div', '', el('b', 'uo-class__part', t(name)), ...items.map((x) => el('p', '', x)), ...(n.box.wip[name] ? [el('p', 'uo-class__wip', t('🚧 未完成：#', n.box.wip[name]))] : []));
    return el('div', 'uo-class', el('p', 'uo-class__name', n.name), part('プロパティ', n.box.attr.map(([k, v]) => `${k} = ${v}`)), part('メソッド', n.box.op.map((k) => `${k}()`)));
  };
  function show() {
    info.replaceChildren();
    info.scrollTop = 0;
    const n = at[chosen];
    if (!n) { info.append(el('p', '', view.lead), el('p', '', t(auto ? '名前を押すと、つながる相手と、どう関わるかの文が、ここに出ます。' : '箱か名前を押すと、置いた根拠の文と、つながる相手が、ここに出ます。'))); return; }
    const title = el('p', 'pr-info__title', n.name);
    title.tabIndex = -1;
    const layer = view.layers[a.layerOf[chosen]], c = notes[chosen];
    const paths = (view.hubs || []).map((x, i) => (chosen in a.far[i] && x.class !== chosen ? t('#から線を # 本', x.class, a.far[i][chosen]) : '')).filter(Boolean).join(t('、'));
    const where = auto ? (layer ? (view.hubs ? t('二つの入口の一つ（#）。', c.side) + (paths ? t('#たどると届きます。', paths) : '') : t('まんなか。')) : !a.step[chosen] ? t('#から届く線がありません。', core) : view.hubs ? t('#たどると届きます。', paths) : t('まんなかから、線を # 本たどると届きます。', a.step[chosen])) : layer ? t('層は「#」。', layer.name) : a.step[chosen] ? t('層の外。線を # 本たどると、層の中に届きます。', a.step[chosen]) : t('層の外。層の中へ届く線がありません。');
    info.append(title, el('p', '', t('#。# ', t(n.type), where), pageLink(t('ページを開く'), n.path)));
    if (n.box) info.append(classBox(n));
    if (c?.quote) info.append(el('p', '', t('「#」', c.quote), ' ', el('small', '', t('（#）').split('#')[0], pageLink(t('#のページ', c.from || chosen), at[c.from || chosen].path), t('（#）').split('#')[1])));
    if (c?.note) info.append(el('p', '', c.note));
    if (wait[chosen]) info.append(el('p', '', t('迷って、層に入れていません。#。', wait[chosen])));
    group(chosen).slice(1).forEach((k) => info.append(el('p', '', t('この中に含めているもの：'), pageLink(k, at[k].path))));
    const trial = (view.lines || []).filter((l) => l.from === chosen || l.to === chosen);
    if (trial.length) info.append(el('p', 'pr-info__head', t('試しの線 #', trial.length)), el('ul', '', ...trial.map((l) => {
      const out = l.from === chosen, other = out ? l.to : l.from;
      const how = t(l.kind === '要る' ? (out ? 'が要る' : 'に要る') : (out ? 'に助けられる' : 'を助ける'));
      return el('li', '', go(other), ` ${how}${l.when ? t('（#）', l.when) : ''}`, el('p', '', t('「#」', l.text)));
    })));
    const mine = [...new Set(base.links.filter((l) => group(chosen).includes(l.a) || group(chosen).includes(l.b)).map((l) => (group(chosen).includes(l.a) ? l.b : l.a)).map((k) => a.inside[k] || k))].filter((k) => k !== chosen);
    if (mine.length) info.append(el('p', 'pr-info__head', t('関連の線でつながる相手 #', mine.length)), el('ul', '', ...mine.map((k) => el('li', '', go(k), ' ', el('small', '', t(at[k].type)),
      ...says(chosen, k).map(([who, text]) => el('p', '', text, ' ', el('small', '', t('（印は「#」のページ）', who))))))));
  }

  let large = false;
  const big = button('', t('大きく見る'), () => size(!large));
  function markBig(on) { large = on; big.textContent = t(on ? '全体を見る' : '大きく見る'); }
  const size = (on) => { markBig(on); flat.size(on, chosen); };
  const plus = button('', '＋', () => ball.zoom(1.3)), minus = button('', '−', () => ball.zoom(1 / 1.3));
  plus.setAttribute('aria-label', t('大きくする'));
  minus.setAttribute('aria-label', t('小さくする'));
  const spin = button('', '', () => { turning = !turning; showSpin(); });
  const showSpin = () => { spin.textContent = t(turning ? '回転を止める' : '回転させる'); ball.turn(turning); };
  showSpin();
  const tools2 = el('span', 'pr-tools__set', big), tools3 = el('span', 'pr-tools__set', spin, plus, minus, button('', t('向きを戻す'), () => ball.home()));
  const kinds = () => KINDS.map(([name, key, sign]) => el('span', '', el('b', `pr-c-${key}`, sign), ` ${t(name)}`));
  const legend = el('p', 'pr-kinds uo-legend', ...kinds(), ...LINES.filter(([k]) => a.links.some((l) => l.kind === k)).map(([, key, text]) => el('span', '', el('i', `uo-key uo-key--${key}`), ` ${t(text)}`)));
  ball.canvas.setAttribute('aria-label', t('三次元の図。指かマウス、矢印キーで回せます。中身は「言葉を選ぶ」の一覧からも読めます'));
  const view2 = el('div', '', flat.box, legend), view3 = el('div', '', ball.canvas, el('p', 'pr-kinds uo-legend', ...kinds()), count);
  /* 図の枠の上端：操作と印の説明を開くボタンと、選んだ言葉のページへの入口 */
  const lists = (title, list) => [el('p', 'pr-info__head', t(title)), el('ul', '', ...list.map((x) => el('li', '', typeof x === 'string' ? t(x) : x)))];
  const layered = !auto, has = (test) => a.links.some(test);
  const how2 = el('div', '', ...lists('操作', ['箱か名前を押すと、つながる相手と線が濃く残ります。', 'もう一度押すか、「ページを開く」を押すと、そのページへ移ります。', '「大きく見る」で、字が読める大きさになります。大きくした図は、なぞるかスクロールして動かします。', el('span', 'uo-hint', t('図の上でスペースを押したままスクロールすると、指した所を中心に大きさが変わります。'))]),
    ...lists('線と形', [
      ...(has((l) => l.when) ? ['点線は、条件つきの「要る」です。'] : []),
      ...(has((l) => l.tree === false) ? ['薄い線は、内側からたどるときに通らない関連です。'] : []),
      ...(layered ? ['色の付いた輪は、内側から順に重ねた層です。', '色の輪の外にある名前は、層に入れていない言葉です。線を多くたどるものほど、外側にあります。', '太い枠の箱は、「湧く・なってしまう・意識の外で動く」と読んだ言葉です。'] : ['細い輪は、線を何本たどれば届くかを表します。']),
    ]));
  const how3 = el('div', '', ...lists('操作', ['点か名前を押すと、つながる相手と線が濃く残ります。「ページを開く」で、そのページへ移ります。', 'なぞると回り、＋と−で大きさが変わります。矢印キーでも回せます。', 'キーボードでは、「言葉を選ぶ」の一覧から選べます。']));
  const guide = el('div', 'uo-guide', button('uo-guide__close', '×', () => { open(false); ask.focus(); }), how2, how3);
  guide.querySelector('button').setAttribute('aria-label', t('使い方と凡例を閉じる'));
  const open = (on) => { guide.hidden = !on; ask.setAttribute('aria-expanded', on); };
  const ask = button('uo-ask', t('使い方と凡例'), () => open(guide.hidden));
  guide.addEventListener('keydown', (e) => { if (e.key === 'Escape') { e.preventDefault(); e.stopPropagation(); open(false); ask.focus(); } });
  open(false);
  const bar = el('div', 'uo-bar', ask, tag);
  const looks = [button('', t('平面'), () => look(false)), button('', t('三次元'), () => look(true))];
  function look(three) {
    root.three = three;
    looks[0].setAttribute('aria-pressed', !three);
    looks[1].setAttribute('aria-pressed', three);
    view2.hidden = tools2.hidden = how2.hidden = three;
    view3.hidden = tools3.hidden = how3.hidden = !three;
    if (three) ball.select(chosen, near[chosen] || new Set());
  }
  const set = el('span', 'pr-tools__set', ...looks);
  set.setAttribute('role', 'group');
  set.setAttribute('aria-label', t('見せ方'));
  const names = (list, why) => el('ul', why ? '' : 'pr-names', ...list.map((k) => el('li', '', pageLink(k, at[k].path), why ? t('：#', why[k]) : '')));
  const undecided = Object.keys(wait).filter((k) => at[k]);
  const outside = el('details', 'pr-outside', el('summary', '', auto ? t('#から線の届かないもの（#）', core, a.apart.length) : t('迷って層に入れていないもの（#）と、線の届かないもの（#）', undecided.length, a.apart.length)),
    ...(auto ? [] : [el('p', 'pr-info__head', t('迷って層に入れていないもの')), names(undecided, wait), el('p', 'pr-info__head', t('層の中へ届く線の無いもの'))]), names(a.apart));
  root.append(el('div', 'pr-tools', set, el('label', '', t('言葉を選ぶ '), select), clear, tools2, tools3),
    el('div', 'pr-see', el('div', 'pr-see__fig uo-frame', bar, guide, view2, view3), info), outside);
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

/* だれの見方で見るか。クラスの側の印（UML:caller）の名と、ボタンの字。空は全部 */
const SIDES = [['プロジェクトデザイン', 'プロジェクトデザインから見る'], ['サイト', 'このサイトと AI 協働から見る'], ['', '両方を見る']];

/** 並べ方のボタンと図の一組。画面に置いてから start を呼ぶ */
function whole(all, d) {
  const marked = all.nodes.some((n) => n.from); // 印が一つも無いうちは、見方のボタンを出さない
  let base = all, side = '';
  const root = el('div', 'pr is-ready'), stage = el('div', '');
  const buttons = d.views.map((v) => button('', v.button, () => open(v)));
  let now = null, shown = null;
  /** 見方を替える。使えない並べ方のボタンは押せなくし、いまの並べ方が使えなければ、使えるものへ移る */
  function face(key) {
    side = key;
    base = limit(all, side);
    d.views.forEach((v, i) => { buttons[i].disabled = !narrow(v, base); });
    faces.forEach((b, i) => b.setAttribute('aria-pressed', SIDES[i][0] === side));
  }
  const usable = (v) => (v && narrow(v, base) ? v : d.views.find((x) => narrow(x, base)));
  const faces = SIDES.map(([key, text]) => button('', t(text), () => { face(key); open(usable(shown)); }));
  function open(v, first) {
    d.views.forEach((x, i) => buttons[i].setAttribute('aria-pressed', x === v));
    const next = build(narrow(v, base), base, first ?? now?.chosen(), now?.three);
    shown = v;
    now?.leave(); // 前の図が見ていたキーを放す
    stage.replaceChildren(next);
    now = next;
    next.start();
    [[group, buttons[d.views.indexOf(v)]], [who, faces[SIDES.findIndex(([key]) => key === side)]]].forEach(([row, b]) => { row.scrollLeft = b.offsetLeft - row.offsetLeft - 24; }); // 狭い画面では横に送る列なので、選んだボタンを見える所へ
  }
  const group = el('div', 'pr-tools uo-views', ...buttons);
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', t('並べ方'));
  const who = el('div', 'pr-tools uo-views', ...faces);
  who.setAttribute('role', 'group');
  who.setAttribute('aria-label', t('だれの見方で見るか'));
  root.append(...(marked ? [who] : []), group, stage);
  /* from は、始めの見方。無ければプロジェクトデザインから。選んだ言葉がその見方に無いときも、全部を見せる */
  const start = (id, first, from) => {
    face(!marked ? '' : SIDES.some(([key]) => key === from) ? from : SIDES[0][0]);
    if (first && !base.nodes.some((n) => n.name === first)) face('');
    open(usable(d.views.find((v) => v.id === id) || d.views[0]), first || '');
  };
  return { root, leave: () => now?.leave(), start };
}

/** 英語版のページ：クラスの名と文を、英語に替えた写しを返す。行き先は、静的な一覧のリンク（英語版があればそちら）から取る */
async function inEnglish(base, d, place) {
  const r = await fetch(new URL('../content/uml-overview-en.json', import.meta.url), { cache: 'no-cache' });
  if (!r.ok) throw new Error(`uml-overview-en.json: ${r.status}`);
  setWords(await r.json());
  const keep = ['id', 'auto', 'color', 'date', 'kind', 'type', 'path']; // 言葉でないものと、見分けに使う種類の名
  const ready = (x) => (typeof x === 'string' ? !/[ぁ-んァ-ヶ一-龥]/.test(t(x)) : Object.values(x).every(ready));
  const turn = (x, key) => (key === 'from' && Array.isArray(x) ? x : typeof x === 'string' ? (keep.includes(key) ? x : t(x)) : Array.isArray(x) ? x.map((y) => turn(y)) : x && typeof x === 'object' ? Object.fromEntries(Object.entries(x).map(([k, y]) => [k, turn(y, k)])) : x);
  const to = Object.fromEntries([...place.querySelectorAll('a')].map((a) => [a.textContent, a.getAttribute('href').replace(/^\.\.\//, '')]));
  const all = turn({ ...base, nodes: base.nodes.map(({ box, ...n }) => (box && ready([...box.attr, box.op, Object.values(box.wip)]) ? { ...n, box } : n)) }); // プロパティとメソッドの欄は、英語がそろったクラスだけに出す
  all.nodes.forEach((n) => { n.path = to[n.name] || n.path; });
  return [all, turn(d)];
}

/** 図だけのページ：静的な一覧を、図に置き換える */
async function mountPage(place) {
  let [base, d] = await prepare();
  if (document.documentElement.lang === 'en') [base, d] = await inEnglish(base, d, place);
  const ask = new URLSearchParams(location.search), fig = whole(base, d);
  place.replaceWith(fig.root);
  fig.start(ask.get('view'), t(ask.get('select')), ask.get('from'));
}

let dialog = null, opener = null;
/** ほかのページ：リンクカードの「概要」（page-summary.js）から、図を小窓で開く。from は押したボタンで、閉じたら戻る所 */
export async function openDialog(from) {
  const [base, d] = await prepare();
  if (!dialog) {
    dialog = el('dialog', 'peek uml-overview-dialog');
    dialog.setAttribute('aria-labelledby', 'uml-overview-title');
    const title = el('p', 'peek__title', '概念とやり方のページのつながり（UML 全体図） ');
    title.id = 'uml-overview-title';
    const close = button('peek__close', '×', () => dialog.close());
    close.setAttribute('aria-label', '閉じる');
    const more = pageLink('図だけのページを開く', 'reader/uml-overview.html');
    more.className = 'peek__go';
    /* 図の読み方は、小窓の中で開け閉めする */
    const reading = el('div', 'uo-reading', ...d.views.flatMap((v) => [el('p', '', el('b', '', v.button)), el('ul', '', ...v.reading.map((t) => el('li', '', t)), el('li', '', `この並べ方を作った日：${v.date}`))]));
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
