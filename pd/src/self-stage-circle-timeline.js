export const DEPTH = 690;
const SLOTS = 12; // 元の円の −i から i まで。点群では 6.5・7 の枠を使わない。
const SLICES_PER_YEAR = 4;
const POINTS_PER_SLICE = 24;

/* 35〜38歳の細かな推移は架空。中心に来る以前の区画を交代させる。 */
const REVISITING_FOCUS = ['4', '2/3', '3', '1', '3/4', '2', '4', '1', '2/3', '2', '3', '3/4'];
const smooth = x => {
  const t = Math.max(0, Math.min(1, x));
  return t * t * (3 - 2 * t);
};

function ordinaryViews(weights, anchors, next, progress, age, roomForLaterViews) {
  const a = anchors[next - 1].index, b = anchors[next].index;
  const mix = .68 * progress + .32 * smooth(progress);
  const center = (1 - mix) * a + mix * b;
  // 区画ごとに架空の波をずらし、以前の見方がしばらくまとまって現れては薄れるようにする。
  const earlier = weights.map((_, stage) => {
    const access = (stage < a ? 1 - mix : 0) + (stage < b ? mix : 0);
    const phase = age * (.69 + .032 * stage) + 1.83 * stage + .24 * Math.sin(age * .83 + stage);
    const pulse = Math.exp(-5.5 * Math.sin(phase) ** 2);
    return access * (.035 + .965 * pulse) * Math.exp(-.16 * Math.max(0, center - 1 - stage)) * (stage ? 1 : .65);
  });
  const share = .09 + .43 * Math.max(...earlier);
  const total = earlier.reduce((sum, n) => sum + n, 0);
  const recurrence = earlier.map(n => total ? n / total * share : 0);
  recurrence.forEach((n, j) => { weights[j] = n; });
  const main = total ? 1 - share : 1;
  const later = .28 * roomForLaterViews;
  weights[a] += main * (1 - later) * (1 - mix);
  weights[b] += main * (1 - later) * mix;
  // 中心より先の見方にも触れる。節目の前後で消えないよう、同じ目盛り上で少しずつ配分する。
  // ここで使う目盛りは架空の配分を作るためだけのもので、段階の到達や発達量を表さない。
  for (const [offset, proportion] of [[.88, .65], [1.76, .35]]) {
    const position = Math.min(anchors.length - 1, next - 1 + progress + offset);
    const left = Math.floor(position), right = Math.min(anchors.length - 1, left + 1);
    const blend = smooth(position - left), amount = main * later * proportion;
    weights[anchors[left].index] += amount * (1 - blend);
    weights[anchors[right].index] += amount * blend;
  }
  return recurrence;
}

export function stageSectors(stages) {
  return stages.filter(stage => Number.isInteger(stage.ring) && stage.ring >= 0 && stage.ring < 10)
    .sort((a, b) => a.ring - b.ring)
    .map(({ stage, name, other, ring }) => ({
      stage, name: stage === '5/6' ? name : other || name,
      from: ring * Math.PI / SLOTS, to: (ring + 1) * Math.PI / SLOTS,
    }));
}

// 再生中の年齢に合わせて押す段階。点群の中心が次の節目の側へ移る中ほどで切り替え、35〜38歳は多元のまま（おおよその目安。2026-12-06）
export function stageAtAge({ milestones, revisiting }, age) {
  if (age >= revisiting.from && age < revisiting.to) return milestones.find(m => m.age === revisiting.from).stage;
  let stage = milestones[0].stage;
  for (let i = 1; i < milestones.length; i++) {
    if (age >= (milestones[i - 1].age + milestones[i].age) / 2) stage = milestones[i].stage;
  }
  return stage;
}

export function createExampleEvents(sectors, { milestones, revisiting }) {
  const indexOf = code => sectors.findIndex(s => s.stage === code);
  const anchors = milestones.map(m => ({ ...m, index: indexOf(m.stage) }));
  const first = anchors[0], last = anchors.at(-1);
  const plural = anchors.find(m => m.age === revisiting.from).index;
  const focus = REVISITING_FOCUS.map(indexOf);
  let seed = 70241; // 全読者に同じ一人分を表示する。
  const random = () => ((seed = (Math.imul(1664525, seed) + 1013904223) >>> 0) / 4294967296);
  const count = (last.age - first.age) * SLICES_PER_YEAR;
  const events = [];
  for (let i = 0; i < count; i++) {
    const from = first.age + i / SLICES_PER_YEAR;
    const mid = from + .5 / SLICES_PER_YEAR;
    const weights = Array(sectors.length).fill(0);
    let recurrence;
    const isRevisiting = mid >= revisiting.from && mid < revisiting.to;
    let available;
    if (isRevisiting) {
      const elapsed = mid - revisiting.from;
      const part = elapsed / (revisiting.to - revisiting.from);
      const peak = focus[Math.floor(part * focus.length)];
      const mix = smooth(elapsed / .32);
      available = plural + 1;
      for (let j = 0; j < available; j++) weights[j] = mix * .52 / available;
      weights[peak] += mix * .48;
      weights[plural] += 1 - mix;
    } else {
      // 区切りの直前だけで切り替えず、節目の間を通して二つの見方を重ねる。
      const next = anchors.findIndex(m => m.age >= mid);
      const a = anchors[next - 1], b = anchors[next];
      const progress = (mid - a.age) / (b.age - a.age);
      // 35〜38歳に限って以前の区画を巡る描写はそのまま。前後は滑らかにつなぐ。
      // 先の見方に触れる点は、言葉を持つ前の幼い時期には少なく、学童期にかけて増やす。
      const childhood = smooth(mid / 10);
      const room = childhood * (mid < revisiting.from ? smooth((revisiting.from - mid) / 1.25) : smooth((mid - revisiting.to) / 1.25));
      recurrence = ordinaryViews(weights, anchors, next, progress, mid, room);
      available = b.index + 1;
    }

    // まず以前の全区画に少数を残す。さらに先の区画には固定枠を設けず、配分に応じて点が現れる。
    // 35〜38歳も、同じ長さの区間に描く総数は変わらない。
    const free = POINTS_PER_SLICE - available;
    const candidates = isRevisiting ? weights.slice(0, available) : weights;
    const allocation = candidates.map((weight, index) => {
      const exact = free * weight;
      const base = Math.floor(exact);
      return { index, dots: Number(index < available) + base, fraction: exact - base };
    });
    const left = POINTS_PER_SLICE - allocation.reduce((sum, row) => sum + row.dots, 0);
    const rank = index => (index + i) % candidates.length;
    allocation.sort((a, b) => b.fraction - a.fraction || rank(a.index) - rank(b.index));
    for (let j = 0; j < left; j++) allocation[j].dots++;

    const slots = allocation.flatMap(({ index, dots }) => Array(dots).fill(index));
    for (let j = slots.length - 1; j > 0; j--) {
      const other = Math.floor(random() * (j + 1));
      [slots[j], slots[other]] = [slots[other], slots[j]];
    }
    slots.forEach((index, j) => {
      const sector = sectors[index];
      const age = from + (j + random()) / slots.length / SLICES_PER_YEAR;
      const u = random();
      const share = recurrence ? free * recurrence[index] / (1 + free * weights[index]) : 0;
      const edge = isRevisiting ? .14 : .025;
      // 波として現れる点だけが、同じ区画内の近い場所に集まる。明るさや点の総数は変えない。
      const position = u < share
        ? .5 + .13 * Math.sin(age * .78 + index * 2.3) + .43 * (u / share - .5)
        : edge + (1 - 2 * edge) * ((u - share) / (1 - share));
      const angle = sector.from + (sector.to - sector.from) * position;
      // 1 は後年の「言葉以前」への評定でなく、名残を示す別の記号。
      events.push({ age, stage: sector.stage, angle, outline: sector.stage === '1' });
    });
  }
  return events;
}

export function createTimeline(THREE, radius, cx, cy, stages, data) {
  const group = new THREE.Group();
  const sectors = stageSectors(stages);
  const events = createExampleEvents(sectors, data);
  const endAge = data.milestones.at(-1).age;
  // 0歳は既存の円の平面。年齢が進むほど奥（負のz）に置く。
  const zAt = age => -(age / endAge) * DEPTH;
  const p = (angle, age, r = radius) => new THREE.Vector3(
    cx - r * Math.sin(angle), cy - r * Math.cos(angle), zAt(age));
  const guide = new THREE.LineBasicMaterial({ color: 0x6b7672, opacity: .29, transparent: true, depthWrite: false });
  const seams = new THREE.LineBasicMaterial({ color: 0x126a82, opacity: .17, transparent: true, depthWrite: false });
  const axis = new THREE.LineBasicMaterial({ color: 0x43504b, opacity: .82, transparent: true, depthWrite: false });
  const interval = new THREE.LineBasicMaterial({ color: 0x924c37, opacity: .85, transparent: true, depthWrite: false });
  const ax = cx + radius * .86, ay = cy + radius * 1.05;
  const line = (points, material, loop = false) => {
    const shape = new (loop ? THREE.LineLoop : THREE.Line)(
      new THREE.BufferGeometry().setFromPoints(points), material);
    shape.renderOrder = -4;
    group.add(shape);
  };
  const axisPoint = (age, x = 0, y = 0) => new THREE.Vector3(ax + x, ay + y, zAt(age));
  const ages = [...new Set([0, ...data.milestones.map(m => m.age), data.revisiting.to])].sort((a, b) => a - b);
  for (const age of ages) {
    line(Array.from({ length: 96 }, (_, j) => p(j * 2 * Math.PI / 96, age)), guide, true);
    line([axisPoint(age, -7), axisPoint(age, 7)], axis);
  }
  for (const a of [0, Math.PI / 2, Math.PI, 3 * Math.PI / 2]) line([p(a, 0), p(a, endAge)], guide);
  for (const angle of [...sectors.map(s => s.from), sectors.at(-1).to]) {
    // 点のある左半円上に、元の図の区画と同じ境界線を引く。
    line([p(angle, 0), p(angle, endAge)], seams);
    line([p(angle, endAge), p(angle, endAge, radius + 13)], axis);
  }
  line([axisPoint(0), axisPoint(endAge + 2.5)], axis);
  line([axisPoint(endAge + .8, -7), axisPoint(endAge + 2.5), axisPoint(endAge + .8, 7)], axis);
  line([axisPoint(data.revisiting.from, 11), axisPoint(data.revisiting.to, 11)], interval);
  const cursor = new THREE.LineLoop(
    new THREE.BufferGeometry().setFromPoints(Array.from({ length: 96 }, (_, j) => p(j * 2 * Math.PI / 96, 0))),
    new THREE.LineBasicMaterial({ color: 0x126a82, opacity: .72, transparent: true, depthWrite: false }));
  cursor.renderOrder = -3;
  group.add(cursor);

  const geometry = new THREE.BufferGeometry().setFromPoints(events.map(e => p(e.angle, e.age)));
  geometry.setAttribute('outline', new THREE.Float32BufferAttribute(events.map(e => e.outline ? 1 : 0), 1));
  const material = new THREE.ShaderMaterial({
    transparent: true, depthWrite: false, depthTest: false,
    uniforms: { uRatio: { value: 1 }, uDepth: { value: 0 }, uInk: { value: new THREE.Color(0x126a82) } },
    vertexShader: `
      uniform float uRatio;
      uniform float uDepth;
      attribute float outline;
      varying float vOutline;
      void main() {
        vOutline = outline;
        vec4 view = modelViewMatrix * vec4(position, 1.0);
        gl_Position = projectionMatrix * view;
        // 遠近のあるカメラ（uDepth > 0）では、奥の点ほど小さく描く。uDepth はカメラから筒の中ほどまでの距離。
        float depth = uDepth > 0.0 ? clamp(uDepth / -view.z, .55, 1.6) : 1.0;
        gl_PointSize = mix(3.6, 5.3, vOutline) * uRatio * depth;
      }`,
    fragmentShader: `
      uniform vec3 uInk;
      varying float vOutline;
      void main() {
        float r = length(gl_PointCoord - vec2(0.5));
        float fill = 1.0 - smoothstep(0.25, 0.50, r);
        float rim = smoothstep(0.17, 0.28, r) * (1.0 - smoothstep(0.39, 0.50, r));
        float alpha = 0.43 * mix(fill, rim, vOutline);
        if (alpha < 0.01) discard;
        gl_FragColor = vec4(uInk, alpha);
        #include <colorspace_fragment>
      }`,
  });
  const cloud = new THREE.Points(geometry, material);
  cloud.renderOrder = -2;
  group.add(cloud);

  function setAge(age) {
    let lo = 0, hi = events.length;
    while (lo < hi) {
      const m = (lo + hi) >>> 1;
      if (events[m].age <= age) lo = m + 1;
      else hi = m;
    }
    geometry.setDrawRange(0, lo);
    cursor.position.z = zAt(age);
    cursor.visible = age > 0;
  }

  return { group, sectors, endAge, setAge, setPixelRatio: value => { material.uniforms.uRatio.value = value; },
    setViewDepth: value => { material.uniforms.uDepth.value = value; } };
}
