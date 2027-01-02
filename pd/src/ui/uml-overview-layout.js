// uml-overview-layout.js — UML全体図の並べ方の計算（2026-12-27）。画面にも Node にも頼らない。
// 入れるもの：並べ方（uml-overview.json の views の一つ）と、クラスと関連の線（page-relations.json）。
// 出すもの：層の輪と箱の所・外の名の所・線の道・三次元の所。乱数の種を固定してあるので、同じ入力なら同じ図になる。

export const BOX = { w: 122, h: 60 };
const TAU = Math.PI * 2;
const polar = (r, a) => [r * Math.cos(a), r * Math.sin(a)];
const random = (seed) => () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
const wide = (s) => [...s].reduce((n, c) => n + (/[ -~]/.test(c) ? 0.56 : 1), 0);

/** 名を、幅 n 字までの行に分ける。助詞や中黒の後ろで切れる所を先に選ぶ */
export function rows(name, n) {
  if (wide(name) <= n) return [name];
  if (/^[A-Za-z]+(?:-[A-Za-z]+)*$/.test(name)) return [name]; // 英語の一語は割らず、字を小さくして一行に置く
  if (/^[^ぁ-んァ-ヶ一-龥]+ [^ぁ-んァ-ヶ一-龥]+$/.test(name)) { // 英語の名：語の切れ目だけで、箱は三行まで・外の名は二行までに分ける
    const parts = name.split(' '), most = Math.min(n < 6 ? 3 : 2, Math.ceil(wide(name) / n), parts.length), out = [];
    for (let left = most; left > 1; left -= 1) {
      const aim = wide(parts.join(' ')) / left, off = (k) => Math.abs(wide(parts.slice(0, k).join(' ')) - aim);
      let k = 1;
      while (k < parts.length - left + 1 && off(k + 1) < off(k)) k += 1;
      out.push(parts.splice(0, k).join(' '));
    }
    return [...out, parts.join(' ')];
  }
  const cs = [...name], mid = wide(name) / 2;
  let best = null;
  for (let i = 2; i < cs.length - 1; i += 1) {
    const good = /[・＝：のとをでにる\s]/.test(cs[i - 1]) || (/[ぁ-ん]/.test(cs[i - 1]) && /[一-龥ァ-ヶ]/.test(cs[i]));
    if (/[ー・）ゃゅょっァィゥェォ\s]/.test(cs[i])) continue;
    const cost = Math.abs(wide(cs.slice(0, i).join('')) - mid) + (good ? 0 : 2);
    if (!best || cost < best[0]) best = [cost, i];
  }
  return [cs.slice(0, best[1]).join('').trim(), cs.slice(best[1]).join('').trim()];
}

function away(p, q, c) { // 点 c から線分 pq までの遠さ。箱は横に長いので、横を縮めて測る
  const k = BOX.h / BOX.w, ax = p[0] * k, bx = q[0] * k, cx = c[0] * k, dx = bx - ax, dy = q[1] - p[1];
  const t = Math.max(0, Math.min(1, ((cx - ax) * dx + (c[1] - p[1]) * dy) / (dx * dx + dy * dy || 1)));
  return Math.hypot(ax + t * dx - cx, p[1] + t * dy - c[1]);
}

/** 輪に並べる：線が短く、ほかの箱の裏を通らない順を探す */
function placeRings(layers, radii, lines, labels) {
  const next = random(7), order = layers.map((l) => l.slice()), turn = layers.map((_, i) => i * 0.7);
  const spots = () => Object.fromEntries(order.flatMap((names, i) => names.map((n, k) => [n, polar(radii[i], turn[i] + TAU * k / names.length)])));
  const names = layers.flat();
  const cost = (at) => lines.reduce((sum, [a, b]) => {
    const p = at[a], q = at[b];
    let c = Math.hypot(p[0] - q[0], p[1] - q[1]);
    names.forEach((n) => { if (n !== a && n !== b && away(p, q, at[n]) < 33) c += 320; });
    return sum + c;
  }, 0) + names.reduce((sum, n, i) => { // 箱どうしと、層の名に重ならない
    const [x, y] = at[n];
    for (let k = i + 1; k < names.length; k += 1) {
      const q = at[names[k]], ox = BOX.w + 7 - Math.abs(x - q[0]), oy = BOX.h + 7 - Math.abs(y - q[1]);
      if (ox > 0 && oy > 0) sum += 700 + 12 * Math.min(ox, oy);
    }
    labels.forEach((l) => { const ox = l.half + BOX.w / 2 + 4 - Math.abs(x), oy = BOX.h / 2 + 13 - Math.abs(y - l.y); if (ox > 0 && oy > 0) sum += 500 + 8 * Math.min(ox, oy); });
    return sum;
  }, 0);
  const free = order.map((l, i) => i).filter((i) => radii[i] > 0);
  let now = cost(spots()), best = [now, order.map((l) => l.slice()), turn.slice()];
  const TRIES = free.length ? 7000 : 0;
  for (let step = 0; step < TRIES; step += 1) {
    const i = free[Math.floor(next() * free.length)], l = order[i], old = l.slice(), was = turn[i];
    if (l.length < 2 || next() < 0.2) turn[i] += (next() - 0.5) * 1.2;
    else {
      const a = Math.floor(next() * l.length), b = Math.floor(next() * l.length);
      if (next() < 0.5) [l[a], l[b]] = [l[b], l[a]];
      else l.splice(b, 0, l.splice(a, 1)[0]);
    }
    const c = cost(spots()), heat = 420 * (1 - step / TRIES) ** 2 + 1;
    if (c < now || next() < Math.exp((now - c) / heat)) {
      now = c;
      if (c < best[0]) best = [c, order.map((x) => x.slice()), turn.slice()];
    } else { order[i] = old; turn[i] = was; }
  }
  best[1].forEach((l, i) => { order[i] = l; turn[i] = best[2][i]; });
  return spots();
}

/** 輪の上で、望む向きの順を保ったまま、間を gap より詰めない */
function spread(items, gap) {
  items.sort((p, q) => p.angle - q.angle);
  const n = items.length, room = Math.min(gap, TAU / n * 0.98);
  for (let k = 0; k < 400 && n > 1; k += 1) {
    let moved = false;
    items.forEach((p, i) => {
      const q = items[(i + 1) % n], d = q.angle - p.angle + (i === n - 1 ? TAU : 0);
      if (d < room - 1e-4) { p.angle -= (room - d) / 2; q.angle += (room - d) / 2; moved = true; }
    });
    if (!moved) break;
  }
}

/** 線だけで決める並べ方（auto: "lines"）の、まんなか。いちばん大きい網の中で、ほかの全部へたどる本数の合計が、いちばん小さいクラス。
    同じなら、いちばん遠い相手までの本数、じかにつながる相手の数（多いほう）、名の順で決める */
function middle(base) {
  const near = {};
  base.links.forEach((l) => { (near[l.a] ||= new Set()).add(l.b); (near[l.b] ||= new Set()).add(l.a); });
  const key = (s) => {
    const far = { [s]: 0 }, line = [s];
    for (const x of line) near[x].forEach((y) => { if (!(y in far)) { far[y] = far[x] + 1; line.push(y); } });
    const all = Object.values(far);
    return [-all.length, all.reduce((p, q) => p + q, 0), Math.max(...all), -near[s].size];
  };
  return Object.keys(near).sort().map((n) => [n, key(n)]).reduce((p, q) => {
    const i = p[1].findIndex((v, k) => v !== q[1][k]);
    return i >= 0 && q[1][i] < p[1][i] ? q : p;
  })[0];
}

/** 並べ方の定義をそろえる。auto の並べ方は、まんなか（hubs なら二つの入口）だけを層にし、ほかは線をたどる本数の輪に任せる */
export const settle = (view, base) => (view.auto === 'hubs' ? { ...view, layers: [{ name: '二つの入口', color: '#eef2f7', strong: true, classes: view.hubs }] } : view.auto ? { ...view, layers: [{ name: 'まんなか', color: '#eef2f7', strong: true, classes: [{ class: middle(base) }] }] } : view);

/** 呼び出し元（プロジェクトデザイン・サイト）を一つ選んだときの、見せるクラスと線。from の無いクラスは、プロジェクトデザインの側 */
export function limit(base, from) {
  if (!from) return base;
  const nodes = base.nodes.filter((n) => (n.from || ['プロジェクトデザイン']).includes(from)), names = new Set(nodes.map((n) => n.name));
  return { ...base, nodes, links: base.links.filter((l) => names.has(l.a) && names.has(l.b)) };
}

/** 並べ方を、見せるクラスだけにする。まんなかか入口が見えないとき、線が一本も無いときは null（その並べ方は使えない） */
export function narrow(view, base) {
  const known = new Set(base.nodes.map((n) => n.name)), keep = (list) => (list || []).filter((x) => known.has(x.class));
  if (view.auto) return base.links.length && (view.hubs || []).every((x) => known.has(x.class)) ? view : null;
  if (!view.layers[0].classes.every((x) => known.has(x.class))) return null;
  return { ...view, layers: view.layers.map((l) => ({ ...l, classes: keep(l.classes) })).filter((l) => l.classes.length), include: keep(view.include).filter((x) => known.has(x.in)), undecided: keep(view.undecided), lines: (view.lines || []).filter((l) => known.has(l.from) && known.has(l.to)) };
}

/** 名を、左・同じ近さ・右の側ごとに分ける */
const split = (names, side) => [-1, 0, 1].map((s) => names.filter((n) => side(n) === s));

/** auto の輪の中の並び：まんなか以外の線の回り道が短くなるように、席を入れ替える。
    side（hubs のとき）は、近い入口の側（-1 左・1 右・0 同じ近さ）。左右は半分ずつに分け、同じ近さのものは上と下に置き、同じ側の中だけで入れ替える */
function seatRings(waves, near, side) {
  const next = random(7), seat = {}, of = {}, spots = [];
  const order = waves.map((w) => {
    if (!side) { spots.push(w.names.map((_, k) => TAU * k / w.names.length - Math.PI / 2)); return w.names.slice(); }
    const [left, same, right] = split(w.names, side), cut = Math.ceil(same.length / 2), below = same.slice(0, cut), above = same.slice(cut);
    const gap = 44 / w.radius, low = below.length * gap / 2, high = above.length * gap / 2;
    const fill = (list, from, to) => list.map((_, k) => from + (to - from) * (k + 0.5) / list.length);
    spots.push([...fill(right, high - Math.PI / 2, Math.PI / 2 - low), ...fill(below, Math.PI / 2 - low, Math.PI / 2 + low), ...fill(left, Math.PI / 2 + low, Math.PI * 1.5 - high), ...fill(above, Math.PI * 1.5 - high, Math.PI * 1.5 + high)]);
    return [...right, ...below, ...left, ...above];
  });
  order.forEach((names, i) => names.forEach((n, k) => { seat[n] = k; of[n] = i; }));
  const angle = (n) => spots[of[n]][seat[n]];
  const cost = (n) => [...near[n]].reduce((sum, m) => (m in of ? sum + Math.abs(Math.atan2(Math.sin(angle(n) - angle(m)), Math.cos(angle(n) - angle(m)))) * Math.max(waves[of[n]].radius, waves[of[m]].radius) : sum), 0);
  const all = order.flat(), TRIES = 120000;
  for (let t = 0; t < TRIES; t += 1) {
    const a = all[Math.floor(next() * all.length)], names = order[of[a]], b = names[Math.floor(next() * names.length)];
    if (a === b || (side && side(a) !== side(b))) continue;
    const swap = () => { [names[seat[a]], names[seat[b]]] = [b, a]; [seat[a], seat[b]] = [seat[b], seat[a]]; };
    const was = cost(a) + cost(b);
    swap();
    const now = cost(a) + cost(b);
    if (now > was && next() >= Math.exp((was - now) / (600 * (1 - t / TRIES) ** 2 + 1))) swap();
  }
  return Object.fromEntries(all.map((n) => [n, angle(n)]));
}

export function arrange(view, base) {
  const known = new Set(base.nodes.map((n) => n.name)), inside = Object.fromEntries((view.include || []).map((x) => [x.class, x.in]));
  const as = (n) => inside[n] || n;
  const layers = view.layers.map((l) => l.classes.map((c) => c.class).filter((n) => known.has(n)));
  const layerOf = Object.fromEntries(layers.flatMap((l, i) => l.map((n) => [n, i])));
  /* 線：手で書いた線を先に取り、同じ二つのあいだの関連は、重ねて引かない */
  const pairs = new Map(), key = (a, b) => (a < b ? `${a}|${b}` : `${b}|${a}`);
  (view.lines || []).forEach((l) => { if (l.from in layerOf && l.to in layerOf) pairs.set(`${l.from}>${l.to}`, { a: l.from, b: l.to, kind: l.kind, when: l.when || '' }); });
  const taken = new Set([...pairs.values()].map((l) => key(l.a, l.b)));
  base.links.forEach((l) => {
    const a = as(l.a), b = as(l.b);
    if (a !== b && !taken.has(key(a, b))) { taken.add(key(a, b)); pairs.set(key(a, b), { a, b, kind: '関連', when: '' }); }
  });
  const links = [...pairs.values()], near = {};
  links.forEach((l) => { (near[l.a] ||= new Set()).add(l.b); (near[l.b] ||= new Set()).add(l.a); });

  const radii = [];
  layers.forEach((l, i) => radii.push(!i && l.length === 1 ? 0 : Math.max(l.length * (BOX.w + 9) / TAU, i ? radii[i - 1] + (radii[i - 1] ? 118 : 150) : 150)));
  const edge = radii.at(-1) + 62;
  const rims = radii.map((r, i) => (i + 1 < radii.length ? (r + radii[i + 1]) / 2 : edge));
  const labels = view.layers.flatMap((l, i) => (radii[i] ? [{ y: 11 - rims[i], half: wide(l.name) * 9.5 }] : []));
  const inner = links.filter((l) => l.a in layerOf && l.b in layerOf);
  const hubs = view.auto === 'hubs' ? layers[0] : null; // 二つの入口は、左と右に置く
  const at = hubs ? Object.fromEntries(hubs.map((n, i) => [n, [i ? radii[0] : -radii[0], 0]])) : placeRings(layers, radii, inner.map((l) => [l.a, l.b]), labels);

  /* 外の名：線を何本たどれば届くか。三本より先は、いちばん外の輪へまとめる（auto の並べ方では、まとめない） */
  const step = Object.fromEntries(Object.keys(layerOf).map((n) => [n, 0])), parent = {}, outer = {}, rings = [];
  for (let wave = Object.keys(layerOf), k = 1; wave.length; k += 1) {
    const got = [];
    wave.forEach((n) => (near[n] || []).forEach((m) => { if (!(m in step)) { step[m] = k; parent[m] = n; got.push(m); } }));
    wave = got;
  }
  const far = (hubs || []).map((h) => { // 入口ごとの、たどる本数
    const got = { [h]: 0 }, line = [h];
    for (const x of line) (near[x] || []).forEach((y) => { if (!(y in got)) { got[y] = got[x] + 1; line.push(y); } });
    return got;
  });
  const side = hubs ? (n) => Math.sign((far[0][n] ?? 99) - (far[1][n] ?? 99)) : undefined;
  const place = (n) => at[n] || polar(1, outer[n].angle);
  const top = view.auto ? Math.max(...Object.values(step)) : 3, ringOf = (n) => Math.min(step[n], top);
  if (view.auto) {
    const waves = [];
    const room = (names) => { // 輪に要る席の数。左右に分けるときは、多いほうの半分に合わせる
      if (!side) return names.length;
      const [left, same, right] = split(names, side);
      return 2 * Math.max(left.length, right.length) + same.length + 1;
    };
    for (let k = 1; k <= top; k += 1) {
      const names = Object.keys(step).filter((n) => step[n] === k).sort();
      waves.push({ names, radius: Math.max((waves.at(-1)?.radius || edge - 120) + 215, room(names) * 44 / TAU) });
    }
    const angles = seatRings(waves, near, side);
    waves.forEach(({ names, radius }) => { rings.push(radius); names.forEach((n) => { outer[n] = { angle: angles[n], radius, rows: rows(n, 10) }; }); });
  } else [1, 2, 3].forEach((k) => {
    const names = Object.keys(step).filter((n) => ringOf(n) === k);
    if (!names.length) return;
    const radius = edge + 60 + (k - 1) * 195;
    rings.push(radius);
    const items = names.map((n) => {
      const from = [...near[n]].filter((m) => step[m] === step[n] - 1 && (at[m] || outer[m])).map(place);
      const v = from.reduce((s, p) => { const h = Math.hypot(...p) || 1; return [s[0] + p[0] / h, s[1] + p[1] / h]; }, [0, 0]);
      return { name: n, angle: Math.atan2(v[1], v[0]), radius };
    });
    spread(items, 42 / radius);
    items.forEach((x) => { outer[x.name] = { angle: x.angle, radius, rows: rows(x.name, 10) }; });
  });
  const apart = base.nodes.map((n) => n.name).filter((n) => !(n in step) && !(n in inside));

  /* 線の道：箱の裏を通るときだけ、少し曲げる */
  const boxes = Object.entries(at);
  const cut = (c, o) => { // 箱の縁で切る
    const dx = o[0] - c[0], dy = o[1] - c[1], t = Math.min(1, 1 / Math.max(Math.abs(dx) / (BOX.w / 2 + 5), Math.abs(dy) / (BOX.h / 2 + 5), 1e-6));
    return [c[0] + dx * t, c[1] + dy * t];
  };
  let behind = 0;
  links.forEach((l) => {
    const p = at[l.a], q = at[l.b], f = ([x, y]) => `${x.toFixed(1)} ${y.toFixed(1)}`;
    if (p && q) {
      const dx = q[0] - p[0], dy = q[1] - p[1];
      const score = (bend) => {
        const m = [(p[0] + q[0]) / 2 - dy * bend, (p[1] + q[1]) / 2 + dx * bend];
        const mid = [(p[0] + 2 * m[0] + q[0]) / 4, (p[1] + 2 * m[1] + q[1]) / 4], q1 = [(9 * p[0] + 6 * m[0] + q[0]) / 16, (9 * p[1] + 6 * m[1] + q[1]) / 16], q3 = [(p[0] + 6 * m[0] + 9 * q[0]) / 16, (p[1] + 6 * m[1] + 9 * q[1]) / 16];
        const hits = boxes.filter(([n, c]) => n !== l.a && n !== l.b && [[p, q1], [q1, mid], [mid, q3], [q3, q]].some(([s, e]) => away(s, e, c) < 31)).length;
        return [hits, m];
      };
      const [hits, m] = [0, 0.1, -0.1, 0.2, -0.2, 0.32, -0.32, 0.45, -0.45].map(score).reduce((s, t) => (t[0] < s[0] ? t : s));
      behind += hits > 0;
      l.path = `M${f(cut(p, m))}Q${f(m)} ${f(cut(q, m))}`;
    } else if ((p || outer[l.a]) && (q || outer[l.b])) {
      const spot = (n) => at[n] || polar(outer[n].radius - 10, outer[n].angle);
      l.path = `M${f(spot(l.a))}L${f(spot(l.b))}`;
      l.tree = parent[l.a] === l.b || parent[l.b] === l.a;
    }
  });

  /* 三次元：平面と同じ層を、球の殻に。つながる相手の向きへ寄せ、同じ殻の中では離す */
  const shells = [...radii.map((r) => (hubs ? 240 : r / (radii.at(-1) || 1) * 590)), ...rings.map((_, i) => (view.auto ? 1000 * ((i + 1) / rings.length) ** 0.7 : 600 + 400 * (i + 1) / rings.length))];
  const ball = {}, names = Object.keys(step), next = random(3);
  const shell = (n) => (n in layerOf ? layerOf[n] : radii.length + ringOf(n) - 1);
  names.forEach((n) => { const z = next() * 2 - 1, a = next() * TAU, s = Math.sqrt(1 - z * z); ball[n] = [s * Math.cos(a), s * Math.sin(a), z]; });
  hubs?.forEach((n, i) => { ball[n] = [i ? 1 : -1, 0, 0]; });
  for (let k = 0; k < 90; k += 1) {
    names.forEach((n) => {
      if (hubs?.includes(n)) return;
      const v = ball[n], f = [0, 0, 0];
      near[n]?.forEach((m) => { if (ball[m]) for (let i = 0; i < 3; i += 1) f[i] += ball[m][i] * 0.05; });
      names.forEach((m) => {
        if (m === n || Math.abs(shell(m) - shell(n)) > 1) return;
        const w = ball[m], d2 = (v[0] - w[0]) ** 2 + (v[1] - w[1]) ** 2 + (v[2] - w[2]) ** 2 + 0.01;
        for (let i = 0; i < 3; i += 1) f[i] += (v[i] - w[i]) / d2 * 0.022;
      });
      const u = v.map((x, i) => x + f[i] * 0.5), h = Math.hypot(...u) || 1;
      ball[n] = u.map((x) => x / h);
    });
  }
  names.forEach((n) => { ball[n] = ball[n].map((x) => x * shells[shell(n)]); });

  return { layers, layerOf, inside, radii, at, outer, rings, apart, step, far, links, behind, shells, ball, rims, half: (rings.at(-1) || edge) + 190 };
}
