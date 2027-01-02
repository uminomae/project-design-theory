// uml-overview-parts.js — UML全体図（uml-overview.js）が使う部品：データの読み込み・点の形・三次元の図（2026-12-27）。
// データは ../content/page-relations.json（クラスと関連の線。pd/scripts/uml_relations.py が UML の印から作る）。

const ROOT = new URL('../../', import.meta.url); // サイトの根。JSON のページの道は、ここから見た道
const DATA_URL = new URL('../content/page-relations.json', import.meta.url);
const NS = 'http://www.w3.org/2000/svg';
export const KINDS = [['一般的な概念', 'std', '■'], ['このサイトの言葉', 'own', '●'], ['一般的ではない他者の論', 'ext', '▲'], ['やり方・手順', 'proc', '◆']];
export const KIND = Object.fromEntries(KINDS.map(([name, key]) => [name, key]));

/** 英語版（reader/uml-overview-en.html）の言葉。uml-overview-en.json を読んだときだけ入る。# は、数や名の入る所 */
let words = null;
export const setWords = (w) => { words = w; };
export const t = (s, ...v) => { const w = words?.names[s] ?? words?.texts[s] ?? s; return v.length ? w.replace(/#/g, () => v.shift()) : w; };

export async function load() {
  const r = await fetch(DATA_URL);
  if (!r.ok) throw new Error(`page-relations.json: ${r.status}`);
  return r.json();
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

export function shape(kind, x, y, r) {
  const cls = `pr-k-${kind}`;
  if (kind === 'own') return svg('circle', { class: cls, cx: x, cy: y, r });
  if (kind === 'std') return svg('rect', { class: cls, x: x - r * 0.9, y: y - r * 0.9, width: r * 1.8, height: r * 1.8 });
  const p = kind === 'ext' ? [[0, -1.2], [1.15, 0.9], [-1.15, 0.9]] : [[0, -1.35], [1.35, 0], [0, 1.35], [-1.35, 0]];
  return svg('polygon', { class: cls, points: p.map(([a, b]) => `${x + a * r},${y + b * r}`).join(' ') });
}

/* ---------- 三次元 ---------- */
/* 何もしなくても、カメラがゆっくり回り、わずかに上下する。さわっているあいだと、点を指しているあいだは止まり、離すと静かに動き出す。
   画面の外と、隠れているときは描かない。動きを減らす設定（prefers-reduced-motion）では、始めは止めておく */
const ROUND = 110000, SWAY = 0.16, SWAY_TIME = 38000, REST = 1200, FADE = 450; // 一周・上下の幅・上下の周期・さわったあとの間・名の出入り（ミリ秒）
export function drawBall(d, pick, say) {
  const canvas = el('canvas', 'pr-ball');
  canvas.tabIndex = 0;
  canvas.setAttribute('role', 'img');
  canvas.setAttribute('aria-label', t('三次元の図。指かマウス、矢印キーで回せます。中身は「選ぶ」の一覧からも読めます'));
  const cx = canvas.getContext('2d');
  const EYE = 3600;
  const TOP = d.ball.shells.at(-1);
  const at = Object.fromEntries(d.nodes.filter((n) => n.ball).map((n) => [n.name, n]));
  const lines = d.links.filter((l) => at[l.a] && at[l.b]);
  let yaw = 0, tilt = 0, zoom = 1, chosen = '', near = new Set(), W = 0, H = 0, scale = 1, queued = 0, fly = 0, seen = [], dirty = true, pace = 0, clock = 0, last = 0, rest = 0, pointed = 0, shownNow = false, turning = !matchMedia('(prefers-reduced-motion: reduce)').matches, color = null, mouse = null, over = '';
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
  let kept = {}; /* 出ている名：濃さと、置いた側。回っても名がちらつかないように、前と同じ所を先に使う */
  function draw(dt = 1e4) {
    dirty = false;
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
    const put = [], near3 = (k) => pos[k].depth + (kept[k]?.on ? 260 : 0);
    names.filter(lit).sort((p, q) => (q === chosen) - (p === chosen) || (q === d.center) - (p === d.center) || near3(q) - near3(p)).forEach((k) => {
      const p = pos[k];
      if (p.x < 0 || p.x > W || p.y < 0 || p.y > H) return;
      cx.font = font(k);
      const w = cx.measureText(k).width, h = size + 2;
      const free = [[p.x + 8, p.y - h / 2], [p.x - w - 8, p.y - h / 2], [p.x - w / 2, p.y + 8], [p.x - w / 2, p.y - h - 8]]
        .map(([x, y], side) => [Math.max(4, Math.min(W - w - 4, x)), y, side])
        .sort((a, b) => (b[2] === kept[k]?.side) - (a[2] === kept[k]?.side))
        .find(([x, y]) => !(x < p.x + 5 && p.x - 5 < x + w && y < p.y + 5 && p.y - 5 < y + h)
          && !put.some((c) => x < c.x + c.w + 2 && c.x < x + w + 2 && y < c.y + h && c.y < y + h));
      if (!free) return;
      put.push({ k, x: free[0], y: free[1], w, depth: p.depth, side: free[2] });
      seen.push([k, free[0], free[1], w, h, p.depth + 3000]);
    });
    const next = {};
    put.forEach((c) => { next[c.k] = { on: true, side: c.side, dx: c.x - pos[c.k].x, dy: c.y - pos[c.k].y, a: Math.min(1, (kept[c.k]?.a || 0) + dt / FADE) }; });
    Object.entries(kept).forEach(([k, c]) => { if (!next[k] && lit(k) && c.a > dt / FADE) next[k] = { ...c, on: false, a: c.a - dt / FADE }; });
    kept = next;
    const words = Object.entries(kept).map(([k, c]) => ({ k, x: pos[k].x + c.dx, y: pos[k].y + c.dy, depth: pos[k].depth, a: c.a }));
    words.sort((p, q) => p.depth - q.depth).forEach(({ k, x, y, depth, a }) => {
      cx.font = font(k);
      cx.globalAlpha = a * (chosen ? 1 : 0.55 + 0.45 * fade(depth));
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
    say(chosen && !at[chosen] ? t('「#」は、#から届かないので、三次元にはありません。', chosen, d.core)
      : turning ? t('ゆっくり回っています。指かマウスでも回せます。') : t('出ている名 #', put.length) + (hidden ? t('・出ていない名 #（回すか、大きくすると出ます）', hidden) : ''));
  }
  function frame(now) {
    queued = 0;
    if (!canvas.isConnected || !canvas.clientWidth) { last = 0; return; }
    const dt = last ? Math.min(60, now - last) : 16;
    last = now;
    const go = turning && shownNow && !fly && !fingers.size && now > rest && !(over && now - pointed < 2500);
    pace += ((go ? 1 : 0) - pace) * Math.min(1, dt / 700);
    if (pace > 0.002) {
      yaw -= 2 * Math.PI * dt * pace / ROUND;
      tilt = limit(tilt + SWAY * 2 * Math.PI / SWAY_TIME * Math.cos(2 * Math.PI * clock / SWAY_TIME) * dt * pace, 1.55);
      clock += dt * pace;
      dirty = true;
    }
    if (!fly && (dirty || Object.values(kept).some((c) => (c.on ? c.a < 1 : c.a > 0)))) draw(dt);
    if (shownNow && (turning || pace > 0.002 || Object.values(kept).some((c) => (c.on ? c.a < 1 : true)))) queued = requestAnimationFrame(frame);
    else last = 0;
  }
  const wake = () => { if (!queued) queued = requestAnimationFrame(frame); };
  const redraw = () => { dirty = true; wake(); };
  const touched = () => { rest = performance.now() + REST; };
  function face(k) {
    cancelAnimationFrame(fly);
    fly = 0;
    touched();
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
      fly = u < 1 ? requestAnimationFrame(tick) : 0;
      if (!fly) { touched(); redraw(); }
    };
    tick(start);
  }
  const setZoom = (z) => { zoom = Math.max(0.6, Math.min(6, z)); redraw(); };
  const fingers = new Map();
  let moved = 0, span = 0;
  canvas.addEventListener('pointerdown', (e) => {
    cancelAnimationFrame(fly);
    fly = pace = 0;
    canvas.setPointerCapture(e.pointerId);
    fingers.set(e.pointerId, [e.offsetX, e.offsetY]);
    if (fingers.size === 1) moved = 0;
    span = 0;
  });
  canvas.addEventListener('pointermove', (e) => {
    const o = fingers.get(e.pointerId);
    if (!o) {
      mouse = e.pointerType === 'touch' ? null : [e.offsetX, e.offsetY];
      pointed = performance.now();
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
    touched();
    wake();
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
    touched();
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
  new IntersectionObserver(([e]) => { shownNow = e.isIntersecting; if (shownNow) redraw(); }).observe(canvas);
  return {
    canvas,
    select(name, hits) { chosen = name; near = hits; if (canvas.clientWidth) face(name); else redraw(); },
    zoom: (k) => setZoom(zoom * k),
    turn(on) { turning = on; redraw(); },
    home() { cancelAnimationFrame(fly); fly = clock = 0; touched(); yaw = tilt = 0; zoom = 1; redraw(); },
  };
}
