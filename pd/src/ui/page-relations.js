// page-relations.js — ページの関連の図を描く、ただ一つの部品（2026-12-26・DESIGN-RULES §16）。
// 図だけのページ（mountPage）も、ほかのページの小窓（openDialog）も、ここと ../content/page-relations.json を使う。
// JSON は pd/scripts/uml_relations.py が UML の関連の印から作る。座標も入っているので、ここでは並べ直さない。
// 名を付けて出している部品（el・svg・shape・drawBall など）は、UML全体図（uml-overview.js）も使う。
// 平面は SVG、三次元は canvas。点を選ぶと、つながる相手と、どう関わるかの文を横（狭い幅では下）に出す。

const ROOT = new URL('../../', import.meta.url); // サイトの根。JSON のページの道は、ここから見た道
const DATA_URL = new URL('../content/page-relations.json', import.meta.url);
const CSS_URL = new URL('../styles/page-relations.css', import.meta.url);
const NS = 'http://www.w3.org/2000/svg';
export const KINDS = [['一般的な概念', 'std', '■'], ['このサイトの言葉', 'own', '●'], ['一般的ではない他者の論', 'ext', '▲'], ['やり方・手順', 'proc', '◆']];
export const KIND = Object.fromEntries(KINDS.map(([name, key]) => [name, key]));
const READING_ID = 'page-relations-reading';

let ready = null;
export function load() {
  if (ready) return ready;
  const css = new Promise((done, fail) => {
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = CSS_URL;
    link.onload = done;
    link.onerror = () => { link.remove(); fail(new Error('page-relations.css')); };
    document.head.append(link);
  });
  const data = fetch(DATA_URL).then((r) => {
    if (!r.ok) throw new Error(`page-relations.json: ${r.status}`);
    return r.json();
  });
  ready = Promise.all([data, css]).then(([d]) => d).catch((error) => { ready = null; throw error; });
  return ready;
}

export function el(tag, cls, ...inside) {
  const e = document.createElement(tag);
  if (cls) e.className = cls;
  e.append(...inside);
  return e;
}
export function svg(tag, attrs, ...inside) {
  const e = document.createElementNS(NS, tag);
  Object.entries(attrs).forEach(([k, v]) => e.setAttribute(k, v));
  e.append(...inside);
  return e;
}
export function button(cls, text, press) {
  const b = el('button', cls, text);
  b.type = 'button';
  b.addEventListener('click', press);
  return b;
}
export function pageLink(text, path) {
  const a = el('a', '', text);
  a.setAttribute('href', new URL(path, ROOT).pathname); // http で始めると、外のサイトの印が付く
  return a;
}
const deg = (r, a) => [r * Math.cos(a * Math.PI / 180), r * Math.sin(a * Math.PI / 180)];

export function shape(kind, x, y, r) {
  const cls = `pr-k-${kind}`;
  if (kind === 'own') return svg('circle', { class: cls, cx: x, cy: y, r });
  if (kind === 'std') return svg('rect', { class: cls, x: x - r * 0.9, y: y - r * 0.9, width: r * 1.8, height: r * 1.8 });
  const p = kind === 'ext' ? [[0, -1.2], [1.15, 0.9], [-1.15, 0.9]] : [[0, -1.35], [1.35, 0], [0, 1.35], [-1.35, 0]];
  return svg('polygon', { class: cls, points: p.map(([a, b]) => `${x + a * r},${y + b * r}`).join(' ') });
}

/* ---------- 平面 ---------- */
function drawFlat(d, pick) {
  const h = d.flat.half;
  const root = svg('svg', { viewBox: `${-h} ${-h} ${2 * h} ${2 * h}`, role: 'group', 'aria-label': 'ページどうしの関連を、輪に並べた平面の図' });
  d.flat.rings.forEach((r) => root.append(svg('circle', { class: 'pr-ring', r })));
  const lines = d.links.map((l) => {
    const p = svg('path', { class: 'pr-line', d: l.path });
    root.append(p);
    return [l, p];
  });
  const text = (x, y, s, size, anchor = 'start') => svg('text', { x, y, 'font-size': size, 'text-anchor': anchor }, s);
  const ring = (cx, cy) => svg('circle', { class: 'pr-over', cx, cy, r: 17 });
  const nodes = {};
  d.nodes.forEach((n) => {
    const f = n.flat;
    if (!f) return;
    const g = svg('g', { class: 'pr-node', tabindex: 0, role: 'button', 'aria-label': n.name }, svg('title', {}, n.name));
    const kind = KIND[n.type];
    if (f.rows) {
      const back = Math.cos(f.angle * Math.PI / 180) < 0;
      const side = back ? -1 : 1;
      const x = side * (f.radius + 14);
      g.setAttribute('transform', `rotate(${f.angle + (back ? 180 : 0)})`);
      g.append(svg('rect', { x: back ? x - 208 : x - 24, y: -25, width: 232, height: 50, fill: 'transparent' }), shape(kind, side * f.radius, 0, 9), ring(side * f.radius, 0));
      f.rows.forEach((s, i) => g.append(text(x, 8 + 23 * (i - (f.rows.length - 1) / 2), s, 22, back ? 'end' : 'start')));
    } else if (f.width) {
      g.append(svg('rect', { class: 'pr-mid', x: -f.width / 2, y: -30, width: f.width, height: 60, rx: 9 }), shape(kind, 22 - f.width / 2, 0, 9), ring(22 - f.width / 2, 0), text(40 - f.width / 2, 9, n.name, 26));
    } else {
      g.append(shape(kind, f.x, f.y, 9), ring(f.x, f.y), text(f.x + 22, f.y + 8, n.name, 22));
    }
    g.addEventListener('click', () => pick(n.name));
    g.addEventListener('keydown', (e) => {
      if (e.key !== 'Enter' && e.key !== ' ') return;
      e.preventDefault();
      pick(n.name);
    });
    root.append(g);
    nodes[n.name] = g;
  });
  if (d.flat.apart !== null) root.append(text(14 - h, d.flat.apart, `まんなかから届かない ${d.outside.apart.flat().length}`, 24));
  const box = el('div', 'pr-flat', root);
  let big = false;
  const center = (r) => {
    const b = box.getBoundingClientRect();
    box.scrollLeft += (r.left + r.right - b.left - b.right) / 2;
    box.scrollTop += (r.top + r.bottom - b.top - b.bottom) / 2;
  };
  return {
    box,
    select(name, near) {
      box.classList.toggle('is-on', !!name);
      Object.entries(nodes).forEach(([k, g]) => {
        g.classList.toggle('is-hit', !!name && (k === name || near.has(k)));
        g.classList.toggle('is-me', k === name);
      });
      lines.forEach(([l, p]) => p.classList.toggle('is-hit', !!name && (l.a === name || l.b === name)));
      if (big && nodes[name]) {
        const r = nodes[name].getBoundingClientRect();
        const b = box.getBoundingClientRect();
        if (r.left < b.left || r.right > b.right || r.top < b.top || r.bottom > b.bottom) center(r);
      }
    },
    size(on, name) {
      big = on;
      box.classList.toggle('is-big', on);
      if (on) center((nodes[name] || nodes[d.center]).getBoundingClientRect());
    },
  };
}

/* ---------- 三次元 ---------- */
export function drawBall(d, pick, say) {
  const canvas = el('canvas', 'pr-ball');
  canvas.tabIndex = 0;
  canvas.setAttribute('role', 'img');
  canvas.setAttribute('aria-label', '三次元の図。指かマウス、矢印キーで回せます。中身は「選ぶ」の一覧からも読めます');
  const cx = canvas.getContext('2d');
  const EYE = 3600;
  const TOP = d.ball.shells.at(-1);
  const at = Object.fromEntries(d.nodes.filter((n) => n.ball).map((n) => [n.name, n]));
  const lines = d.links.filter((l) => at[l.a] && at[l.b]);
  let yaw = 0, tilt = 0, zoom = 1, chosen = '', near = new Set(), W = 0, H = 0, scale = 1, queued = 0, fly = 0, seen = [], color = null, mouse = null, over = '';
  const limit = (v, a) => Math.max(-a, Math.min(a, v));

  function colors() {
    const s = getComputedStyle(canvas);
    const v = (k) => s.getPropertyValue(k).trim();
    color = { bg: v('--pr-bg'), ink: v('--pr-ink'), sub: v('--pr-sub'), hot: v('--pr-hot'), ...Object.fromEntries(KINDS.map(([, k]) => [k, v(`--pr-${k}`)])) };
  }
  function turn(p) {
    const ca = Math.cos(yaw), sa = Math.sin(yaw), cb = Math.cos(tilt), sb = Math.sin(tilt);
    const x = p[0] * ca - p[2] * sa, z = p[2] * ca + p[0] * sa, y = p[1] * cb - z * sb, depth = z * cb + p[1] * sb;
    const k = EYE / (EYE - depth) * scale;
    return { x: W / 2 + x * k, y: H / 2 + y * k, depth };
  }
  function mark(kind, x, y, r) {
    cx.beginPath();
    if (kind === 'own') cx.arc(x, y, r, 0, 7);
    else if (kind === 'std') cx.rect(x - r * 0.9, y - r * 0.9, r * 1.8, r * 1.8);
    else (kind === 'ext' ? [[0, -1.3], [1.2, 1], [-1.2, 1]] : [[0, -1.4], [1.4, 0], [0, 1.4], [-1.4, 0]]).forEach(([a, b], i) => cx[i ? 'lineTo' : 'moveTo'](x + a * r, y + b * r));
    cx.fill();
  }
  /* その所にある、押せる点か名（選んでいるときは、つながる相手だけ） */
  const hitAt = (x, y) => (seen.filter(([k, a, b, w, h]) => (!chosen || k === chosen || near.has(k)) && x >= a - 6 && x <= a + w + 6 && y >= b - 6 && y <= b + h + 6).sort((p, q) => q[5] - p[5])[0] || [''])[0];
  function hover() {
    const k = mouse ? hitAt(...mouse) : '';
    canvas.classList.toggle('is-over', !!k);
    const changed = k !== over;
    over = k;
    return changed;
  }
  function draw() {
    queued = 0;
    const dpr = devicePixelRatio || 1;
    W = canvas.clientWidth;
    H = canvas.clientHeight;
    if (!W) return;
    if (!color) colors();
    if (canvas.width !== Math.round(W * dpr) || canvas.height !== Math.round(H * dpr)) {
      canvas.width = Math.round(W * dpr);
      canvas.height = Math.round(H * dpr);
    }
    cx.setTransform(dpr, 0, 0, dpr, 0, 0);
    cx.clearRect(0, 0, W, H);
    scale = Math.min(W, H) / 2300 * zoom;
    const fade = (depth) => (depth + TOP) / (2 * TOP);
    d.ball.shells.slice(1).forEach((r) => {
      cx.beginPath();
      cx.arc(W / 2, H / 2, r * EYE / Math.sqrt(EYE ** 2 - r * r) * scale, 0, 7);
      cx.strokeStyle = color.sub;
      cx.globalAlpha = 0.3;
      cx.lineWidth = 1;
      cx.stroke();
    });
    const pos = Object.fromEntries(Object.entries(at).map(([k, n]) => [k, turn(n.ball)]));
    const mine = (l) => l.a === chosen || l.b === chosen;
    const deep = (l) => (pos[l.a].depth + pos[l.b].depth) / 2;
    lines.slice().sort((p, q) => mine(p) - mine(q) || deep(p) - deep(q)).forEach((l) => {
      const p = pos[l.a], q = pos[l.b], on = mine(l);
      cx.beginPath();
      cx.moveTo(p.x, p.y);
      cx.lineTo(q.x, q.y);
      cx.strokeStyle = on ? color.hot : color.ink;
      cx.globalAlpha = on ? 0.95 : chosen ? 0.06 : 0.42 * (0.3 + 0.7 * fade(deep(l)));
      cx.lineWidth = on ? 2 : 1;
      cx.stroke();
    });
    const lit = (k) => !chosen || k === chosen || near.has(k);
    const names = Object.keys(pos);
    seen = [];
    names.slice().sort((p, q) => pos[p].depth - pos[q].depth).forEach((k) => {
      const p = pos[k], kind = KIND[at[k].type];
      cx.globalAlpha = lit(k) ? 0.45 + 0.55 * fade(p.depth) : 0.15;
      cx.fillStyle = color[kind];
      mark(kind, p.x, p.y, k === d.center ? 7 : 4.5);
      seen.push([k, p.x - 7, p.y - 7, 14, 14, p.depth]);
    });
    /* 名：手前から順に置き、もう置いた名に当たるものは出さない。選んだものと、まんなかを先に置く */
    const size = W < 600 ? 12 : 13, font = (k) => `${k === chosen || k === d.center ? '700 ' : ''}${size}px "Noto Sans JP","Hiragino Sans",Meiryo,sans-serif`;
    const put = [];
    names.filter(lit).sort((p, q) => (q === chosen) - (p === chosen) || (q === d.center) - (p === d.center) || pos[q].depth - pos[p].depth).forEach((k) => {
      const p = pos[k];
      if (p.x < 0 || p.x > W || p.y < 0 || p.y > H) return;
      cx.font = font(k);
      const w = cx.measureText(k).width, h = size + 2;
      const free = [[p.x + 8, p.y - h / 2], [p.x - w - 8, p.y - h / 2], [p.x - w / 2, p.y + 8], [p.x - w / 2, p.y - h - 8]]
        .map(([x, y]) => [Math.max(4, Math.min(W - w - 4, x)), y])
        .find(([x, y]) => !(x < p.x + 5 && p.x - 5 < x + w && y < p.y + 5 && p.y - 5 < y + h)
          && !put.some((c) => x < c.x + c.w + 2 && c.x < x + w + 2 && y < c.y + h && c.y < y + h));
      if (!free) return;
      put.push({ k, x: free[0], y: free[1], w, depth: p.depth });
      seen.push([k, free[0], free[1], w, h, p.depth + 3000]);
    });
    put.sort((p, q) => p.depth - q.depth).forEach(({ k, x, y, depth }) => {
      cx.font = font(k);
      cx.globalAlpha = chosen ? 1 : 0.55 + 0.45 * fade(depth);
      cx.lineWidth = 3;
      cx.lineJoin = 'round';
      cx.strokeStyle = color.bg;
      cx.strokeText(k, x, y + size);
      cx.fillStyle = k === chosen ? color.hot : color.ink;
      cx.fillText(k, x, y + size);
    });
    cx.globalAlpha = 1;
    hover();
    if (over) { /* 押すと選ばれる点に輪を付ける */
      cx.beginPath();
      cx.arc(pos[over].x, pos[over].y, 11, 0, 7);
      cx.strokeStyle = color.hot;
      cx.lineWidth = 2;
      cx.stroke();
    }
    const hidden = names.filter(lit).length - put.length;
    say(chosen && !at[chosen] ? `「${chosen}」は、まんなかから届かないので、三次元にはありません。`
      : `出ている名 ${put.length}${hidden ? `・出ていない名 ${hidden}（回すか、大きくすると出ます）` : ''}`);
  }
  const redraw = () => { if (!queued) queued = requestAnimationFrame(draw); };
  function face(k) {
    cancelAnimationFrame(fly);
    const p = at[k] && at[k].ball;
    if (!p || k === d.center) { redraw(); return; }
    const y0 = yaw, t0 = tilt, a = Math.atan2(p[0], p[2]), t1 = Math.asin(p[1] / Math.hypot(...p)) * 0.7;
    const da = ((a - y0 + Math.PI) % (2 * Math.PI) + 2 * Math.PI) % (2 * Math.PI) - Math.PI;
    const time = matchMedia('(prefers-reduced-motion: reduce)').matches ? 0 : 450, start = performance.now();
    const tick = (now) => {
      const u = time ? Math.max(0, Math.min(1, (now - start) / time)) : 1, e = 1 - (1 - u) ** 3;
      yaw = y0 + da * e;
      tilt = t0 + (t1 - t0) * e;
      draw();
      if (u < 1) fly = requestAnimationFrame(tick);
    };
    tick(start);
  }
  const setZoom = (z) => { zoom = Math.max(0.6, Math.min(6, z)); redraw(); };
  const fingers = new Map();
  let moved = 0, span = 0;
  canvas.addEventListener('pointerdown', (e) => {
    cancelAnimationFrame(fly);
    canvas.setPointerCapture(e.pointerId);
    fingers.set(e.pointerId, [e.offsetX, e.offsetY]);
    if (fingers.size === 1) moved = 0;
    span = 0;
  });
  canvas.addEventListener('pointermove', (e) => {
    const o = fingers.get(e.pointerId);
    if (!o) {
      mouse = e.pointerType === 'touch' ? null : [e.offsetX, e.offsetY];
      if (hover()) redraw();
      return;
    }
    const dx = e.offsetX - o[0], dy = e.offsetY - o[1];
    fingers.set(e.pointerId, [e.offsetX, e.offsetY]);
    if (fingers.size === 2) {
      const [a, b] = [...fingers.values()], g = Math.hypot(a[0] - b[0], a[1] - b[1]);
      if (span) setZoom(zoom * g / span);
      span = g;
      moved = 99;
      return;
    }
    moved += Math.abs(dx) + Math.abs(dy);
    if (moved > 6) mouse = null; /* 回しているあいだは、つかむ手のまま */
    yaw -= dx * 0.006 / Math.sqrt(zoom);
    tilt = limit(tilt - dy * 0.006 / Math.sqrt(zoom), 1.55);
    redraw();
  });
  const lift = (e) => {
    const one = fingers.size === 1;
    fingers.delete(e.pointerId);
    span = 0;
    if (!one || moved > 6 || e.type !== 'pointerup') return;
    pick(hitAt(e.offsetX, e.offsetY));
  };
  canvas.addEventListener('pointerup', lift);
  canvas.addEventListener('pointercancel', lift);
  canvas.addEventListener('pointerleave', () => { mouse = null; if (hover()) redraw(); });
  canvas.addEventListener('wheel', (e) => {
    if (!e.ctrlKey && !e.metaKey) return;
    e.preventDefault();
    setZoom(zoom * Math.exp(-e.deltaY * 0.004));
  }, { passive: false });
  canvas.addEventListener('keydown', (e) => {
    const m = { ArrowLeft: [0.15, 0], ArrowRight: [-0.15, 0], ArrowUp: [0, 0.15], ArrowDown: [0, -0.15] }[e.key];
    if (m) {
      e.preventDefault();
      yaw += m[0];
      tilt = limit(tilt + m[1], 1.55);
      redraw();
    } else if (e.key === '+' || e.key === '=') setZoom(zoom * 1.25);
    else if (e.key === '-') setZoom(zoom / 1.25);
  });
  new ResizeObserver(redraw).observe(canvas);
  return {
    canvas,
    select(name, hits) { chosen = name; near = hits; if (canvas.clientWidth) face(name); else redraw(); },
    zoom: (k) => setZoom(zoom * k),
    home() { cancelAnimationFrame(fly); yaw = tilt = 0; zoom = 1; redraw(); },
  };
}

/* ---------- 図の全体（平面・三次元・選んだ点の中身・図の外） ---------- */
function build(d, first) {
  const at = Object.fromEntries(d.nodes.map((n) => [n.name, n]));
  const near = Object.fromEntries(d.nodes.map((n) => [n.name, []]));
  d.links.forEach((l) => { near[l.a].push([l.b, l.says]); near[l.b].push([l.a, l.says]); });
  const root = el('div', 'pr is-ready');
  const info = el('div', 'pr-info');
  info.setAttribute('aria-live', 'polite');
  const count = el('p', 'pr-small');
  let chosen = '';

  const select = el('select', '', new Option('（全部を見る）', ''), ...d.nodes.map((n) => new Option(n.name, n.name)));
  select.addEventListener('change', () => pick(select.value));
  const clear = button('', '選択を外す', () => { pick(''); select.focus(); });

  function pick(name) {
    chosen = at[name] ? name : '';
    const hits = new Set((near[chosen] || []).map(([k]) => k));
    select.value = chosen;
    clear.disabled = !chosen;
    flat.select(chosen, hits);
    ball.select(chosen, hits);
    show();
  }
  /* 相手の名を押すと、その名の行が消えるので、選んだ点の題へ移す */
  const go = (name) => button('pr-go', name, () => { pick(name); info.querySelector('.pr-info__title').focus(); });

  function show() {
    info.replaceChildren();
    info.scrollTop = 0;
    const n = at[chosen];
    if (!n) {
      info.append(el('p', '', '点か名前を押すと、つながる相手と、どう関わるかの文がここに出ます。'));
      return;
    }
    const title = el('p', 'pr-info__title', n.name);
    title.tabIndex = -1;
    const mine = near[chosen].slice().sort((p, q) => (at[p[0]].step ?? 99) - (at[q[0]].step ?? 99));
    const where = n.step === 0 ? 'まんなか。' : n.step ? `まんなかから ${n.step} 本先。` : mine.length ? 'まんなかからは届きません。' : '関連の線を持ちません。';
    info.append(title, el('p', '', `${n.type}。${where} `, pageLink('ページを開く', n.path)));
    if (mine.length) {
      info.append(el('p', 'pr-info__head', `つながる相手 ${mine.length}`), el('ul', '', ...mine.map(([k, says]) => el('li', '', go(k), ' ', el('small', '', at[k].type), ' ', pageLink('開く', at[k].path),
        ...says.map(([who, text]) => el('p', '', text, ' ', el('small', '', `（印は「${who}」のページ）`)))))));
      info.querySelectorAll('li > a').forEach((a, i) => a.setAttribute('aria-label', `「${mine[i][0]}」のページを開く`));
    }
    const off = d.outside.notClass.filter((x) => x.from === chosen);
    if (off.length) info.append(el('p', 'pr-info__head', `図に点の無い相手 ${off.length}`), el('ul', '', ...off.map((x) => el('li', '', x.path ? pageLink(x.to, x.path) : el('b', '', x.to), el('p', '', x.text)))));
  }

  const flat = drawFlat(d, pick);
  const ball = drawBall(d, pick, (t) => { count.textContent = t; });

  const big = button('', '大きく見る', () => size(big.getAttribute('aria-pressed') !== 'true'));
  function size(on) { big.setAttribute('aria-pressed', on); flat.size(on, chosen); }
  big.setAttribute('aria-pressed', 'false');
  const plus = button('', '＋', () => ball.zoom(1.3)), minus = button('', '−', () => ball.zoom(1 / 1.3));
  plus.setAttribute('aria-label', '大きくする');
  minus.setAttribute('aria-label', '小さくする');
  const tools2 = el('span', 'pr-tools__set', big), tools3 = el('span', 'pr-tools__set', plus, minus, button('', '向きを戻す', () => ball.home()));
  const view2 = el('div', '', flat.box, el('p', 'pr-small', '名を読むときは、「大きく見る」を押して動かすか、「選ぶ」から選びます。')), view3 = el('div', '', ball.canvas, count);
  const views = [button('', '平面', () => view(false)), button('', '三次元', () => view(true))];
  function view(three) {
    views[0].setAttribute('aria-pressed', !three);
    views[1].setAttribute('aria-pressed', three);
    view2.hidden = tools2.hidden = three;
    view3.hidden = tools3.hidden = !three;
    if (three) ball.select(chosen, new Set((near[chosen] || []).map(([k]) => k)));
  }
  const group = el('span', 'pr-tools__set', ...views);
  group.setAttribute('role', 'group');
  group.setAttribute('aria-label', '見せ方');
  const kinds = el('p', 'pr-kinds', ...KINDS.map(([name, key, sign]) => el('span', '', el('b', `pr-c-${key}`, sign), ` ${name}`)));

  const alone = d.outside.alone, off = d.outside.notClass;
  const outside = el('details', 'pr-outside', el('summary', '', `図の外に置いたもの（${alone.length + off.length}）`),
    el('p', 'pr-info__head', `関連の線を持たないページ ${alone.length}`), el('ul', 'pr-names', ...alone.map((k) => el('li', '', pageLink(k, at[k].path)))),
    el('p', 'pr-info__head', `関連の印はあるが、相手が図の点でないもの ${off.length}`),
    el('ul', '', ...off.map((x) => el('li', '', pageLink(x.from, at[x.from].path), ' → ', x.path ? pageLink(x.to, x.path) : x.to, el('p', '', x.text)))));

  root.append(el('div', 'pr-tools', group, el('label', '', '選ぶ ', select), clear, tools2, tools3), kinds,
    el('div', 'pr-see', el('div', 'pr-see__fig', view2, view3), info), outside,
    el('p', 'pr-small', `作成日：${d.created}　組み直した日：${d.rebuilt}`));
  view(false);
  pick(first || '');
  /* 狭い幅では、全体を収めると名が読めないので、まんなかを大きくした形から始める */
  root.start = () => { if (root.clientWidth < 700) size(true); };
  return root;
}

/** 図だけのページ：静的な一覧を、図に置き換える */
export async function mountPage(place) {
  const d = await load();
  let first = '';
  try { first = decodeURIComponent(new URLSearchParams(location.search).get('select') || ''); } catch (error) { /* 読めない名は、選ばない */ }
  const root = build(d, first);
  place.replaceWith(root);
  root.start();
}

let dialog = null;
let opener = null;

/** ほかのページ：小窓で開く。a は押したボタン（閉じたら戻る所）、first は始めに選ぶ点の名 */
export async function openDialog(a, first) {
  const d = await load();
  if (!dialog) {
    dialog = el('dialog', 'peek page-relations-dialog');
    dialog.setAttribute('aria-labelledby', 'page-relations-title');
    const title = el('p', 'peek__title', d.title, ' ');
    title.id = 'page-relations-title';
    const close = button('peek__close', '×', () => dialog.close());
    close.setAttribute('aria-label', '閉じる');
    const more = pageLink('図だけのページを開く', 'reader/page-relations.html');
    more.className = 'peek__go';
    dialog.append(el('div', 'peek__head', title, close), el('div', 'peek__body'), el('div', 'peek__foot', more));
    /* 図の読み方：小窓の部品（reader-peek.js）があるページでは、その小窓で開く。無いページでは、その場で開く */
    const info = el('a', 'info-i');
    info.href = `#${READING_ID}`;
    info.setAttribute('role', 'button');
    info.setAttribute('aria-label', 'この図の読み方について');
    title.append(info);
    const reading = el('details', 'page-relations-reading', el('summary', '', `${d.title}：図の読み方`), el('ul', '', ...d.reading.map((t) => el('li', '', t))));
    reading.id = READING_ID;
    reading.hidden = true;
    reading.setAttribute('data-peek', '');
    dialog.querySelector('.peek__head').after(reading);
    info.addEventListener('click', (e) => { e.preventDefault(); reading.hidden = !reading.hidden; reading.open = !reading.hidden; });
    dialog.addEventListener('click', (e) => { if (e.target === dialog) dialog.close(); });
    dialog.addEventListener('close', () => {
      dialog.querySelector('.peek__body').replaceChildren();
      if (opener) opener.focus({ preventScroll: true });
    });
    (document.querySelector('.reader-article') || document.body).append(dialog);
  }
  if (dialog.open) return;
  opener = a;
  const root = build(d, first);
  const body = dialog.querySelector('.peek__body');
  body.replaceChildren(root);
  dialog.showModal();
  root.start();
  body.scrollTop = 0;
  dialog.querySelector('.peek__close').focus();
}
