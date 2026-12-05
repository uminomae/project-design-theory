// overview-gemini.js
// HOME の頭の図「プロジェクトデザインとはなにか？」の背景。pd/src/ui/hero-gallery.js が遅れて読み込む。
// これからも度々磨く図。磨く前にこの頭のコメントを読み、直したら同じ作業でここを直す
// （判定の記録は docs/rules/decisions.md の同じ図の行）。
//
// 【狙い】稲妻は探索の枝。たくさんの探索とやり直しが外へ発散していき、その中の一部が
//   渦の目へ収束していく。細く軽い線にしない。厚みと重さのある稲妻と、渦を巻くエネルギーの
//   雲で見せる（風神雷神と呼べそうな重さ）。
//
// 【スライドの表示時間に合わせた流れ】
//   序盤は短い稲妻が伸びては引き、根元に残光が残る。
//   中盤から探索の枝がつながって広がり、続く稲妻が内へ寄って太くなる。
//   表示時間の 78% で一番太い一本が渦の目へ走り、91% から全体が溶ける。
//   稲妻が伸びる時間と閃光の長さは秒で保ち、4〜6 秒でも最後の一本を見せる。
//
// 【今の作り】
//   稲妻：節ごとの四角の帯を継ぎ目でそろえ（マイター）、一本の連続した帯にする。
//     帯の中の芯の割合を頂点ごとに持たせ、太い幹でもにじみの幅に上限を置く（光る管に見せない）。
//     進む向きは渦に任せ、節ごとに大きく折れるジグザグにする（ずれを積み重ねると髪の毛に見える）。
//     揺れは位置の関数にする（節ごとに揺らすと継ぎ目に隙間や数珠が出る）。
//   雲：fbm のノイズを対数の渦で巻き、領域をゆがめ、もくもくした質感に左上からの陰影を付ける。
//     稲妻が増えるほど厚くなり（uBuild）、閃光の位置（最大 MAX_FLASH_LIGHTS）から内側を照らし、
//     収束で目の周りが締まる（uConverge）。図の枠は横に広く縦に低いので、枠の縁に近いほど薄める。
//   ほか：渦の場の細かな粒（DUST）、閃光の火花、中心のオーラ。
//
// 【残っている気がかり（次に磨くときの候補）】
//   ・雲が渦に流された筋に寄り、刷毛で塗ったように見えるところがある。粒立った塊に寄せる余地。
//   ・雲の描画が重くなった。スマートフォンでは描く画素を約 16 万・一秒 30 回に抑えた
//     （MOBILE_MAX_PIXELS・MOBILE_FPS。2026-12-05）。実機での滑らかさは試していない。
//   ・3D の背景は Gemini に作ってもらうのが本来の分担（stance §2-8）。Claude が磨いているのは今の版。
//
// 【試し方】http://localhost:3001/ の HOME で次の図へ送る。時刻を止めて見たいときは、
//   createOverviewPreview(canvas).draw(経過秒, 表示秒数) を呼ぶ試しのページを手元に作る（commit しない）。
import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';

// ============================================================================
// 調整用定数
// ============================================================================
const SCENE_TIME_SCALE = 18;       // 雲・粒・残光が一巡する間の、描画上の時間
const FIRST_STRIKE = 0.04;
const ADVANCE_START = 0.46;
const CONVERGE_START = 0.65;
const FINAL_START = 0.78;
const FADE_OUT_START = 0.91;
const PROBE_STRIKES = 5;           // 序盤に伸びては引く稲妻の本数
const PROBE_INTERVAL = (ADVANCE_START - FIRST_STRIKE) / PROBE_STRIKES;
const DIVERGE_STRIKES = 15;        // 発散していく稲妻の本数
const CONVERGE_STRIKES = 8;        // 収束へ向かう稲妻の本数
const FLASH_DURATION = 0.14;       // 閃光の減衰の目安（秒）
const LEADER_DURATION = 0.13;      // 稲妻が先端まで伸びきる時間（秒）

const INITIAL_RADIUS = 0.2;        // 最初の稲妻が始まる中心からの半径
const STEP_LENGTH = 0.082;         // 稲妻 1 セグメントの基本の長さ
const VORTEX_SWIRL_STRENGTH = 0.34; // 渦の巻きの強さ
const JAGGEDNESS = 1.05;            // ジグザグの折れ幅（ラジアン）
const Z_DRIFT_SCALE = 0.42;         // 奥行きのゆらぎの強さ

const HALO_SCALE = 6.5;            // にじみの幅（芯の幅の何倍まで光を広げるか）
const CORE_HALF_WIDTH = 0.0088;    // 主幹の芯の半幅
const FLICKER_PULSES = [[0.0, 1.0], [0.07, 0.6], [0.17, 0.38], [0.3, 0.2]];

const COLOR_CORE_FLASH = 0xffffff;  // 閃光の芯（白）
const COLOR_CORE_AFTER = 0x3b3a9e;  // 残光の芯（雲の上でも地の上でも沈まないすみれ）
const COLOR_GLOW_VIOLET = 0x8a7cf0; // にじみ（電気のすみれ）
const COLOR_GLOW_PEARL = 0xa4afd8;  // 退いたにじみ（青みのパール）
const COLOR_GLOW_FLASH = 0x58c8ff;  // 閃光のにじみ（青白い電光）

const DUST_COUNT = 1800;           // 渦の場の細かな粒
const COLOR_DUST_CORE = 0x5b64c4;
const COLOR_DUST_HALO = 0xb6c0f4;

const CLOUD_SIZE = 3.4;            // 雲の板の一辺
const MAX_FLASH_LIGHTS = 6;        // 雲を内側から照らす閃光の数

const MOBILE_MAX_PIXELS = 160000;  // スマートフォンで描く画素の上限（雲のシェーダーが全面に掛かるため）
const MOBILE_FPS = 30;             // スマートフォンで一秒に描く回数

// ============================================================================
// シード付き決定論的乱数（Mulberry32）
// ============================================================================
function createRng(seed) {
  let a = seed >>> 0;
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

// 節と節の継ぎ目で、帯の向きをそろえる（マイター）。端の幅も次の節に合わせる
function joinSegments(segments) {
  const dirOf = seg => new THREE.Vector2(seg.b.x - seg.a.x, seg.b.y - seg.a.y).normalize();
  for (const seg of segments) seg.dir = dirOf(seg);
  for (const seg of segments) {
    const own = seg.dir;
    const before = seg.prev >= 0 ? segments[seg.prev].dir : own;
    const after = seg.next >= 0 ? segments[seg.next].dir : own;
    const ownNormal = new THREE.Vector2(-own.y, own.x);
    const miter = (d0, d1) => {
      const tan = d0.clone().add(d1);
      if (tan.lengthSq() < 1e-6) tan.copy(own);
      tan.normalize();
      const n = new THREE.Vector2(-tan.y, tan.x);
      const scale = 1 / Math.max(0.62, n.dot(ownNormal));
      return n.multiplyScalar(scale);
    };
    seg.na = miter(before, own);
    seg.nb = miter(own, after);
    seg.thicknessB = seg.next >= 0 ? segments[seg.next].thickness : seg.thickness * 0.85;
  }
}

const rotate2 = (v, ang) => {
  const c = Math.cos(ang);
  const s = Math.sin(ang);
  return new THREE.Vector2(v.x * c - v.y * s, v.x * s + v.y * c).normalize();
};

// ============================================================================
// 一巡の稲妻を事前生成（時刻に依存しない幾何データ）
// ============================================================================
function buildLightningCycle(seed) {
  const rng = createRng(seed);
  const strikes = [];
  const spawn = [];

  // 一本の稲妻を育てる。opts で、渦への寄り方・枝の多さ・やり直しの多さを変える
  function growStrike(origin, baseDir, opts) {
    const segments = [];
    const sparks = [];
    const nodes = [];
    let maxReach = 0;

    function grow(startPos, startDir, numSteps, depth, width, reach0, isRetry) {
      let last = -1; // 同じ枝の一つ前の節（継ぎ目をつなぐため）
      let pos = startPos.clone();
      let dir = startDir.clone().normalize();
      let reach = reach0;
      const stepLen = STEP_LENGTH * Math.pow(0.74, depth) * (opts.stepScale || 1);

      for (let i = 0; i < numSteps; i++) {
        const t = i / numSteps;
        const radial = new THREE.Vector2(pos.x, pos.y);
        const rLen = radial.length();
        if (rLen > 0.0001) {
          const tangent = new THREE.Vector2(-radial.y / rLen, radial.x / rLen);
          const inward = radial.clone().divideScalar(-rLen);
          const swirl = VORTEX_SWIRL_STRENGTH * (0.7 + 0.5 * t) * (isRetry ? 0.6 : 1);
          dir.addScaledVector(tangent, swirl);
          // 外へ出すぎた枝は、渦の縁で内へ曲がる
          const edge = Math.max(0, rLen - 0.82) * 1.6;
          // 最後の幹は外周で巻き、途中から目に向かう力を強める。
          const eyePull = opts.toEye && depth === 0 ? 1.12 * THREE.MathUtils.smoothstep(t, 0.32, 0.88) : 0;
          dir.addScaledVector(inward, (isRetry ? -0.02 : opts.inward) + edge + eyePull);
          dir.normalize();
          if (opts.toEye && depth === 0 && rLen < 0.07) break;
        }

        // 進む向き（dir）は渦が決め、節ごとにその左右へ大きく折れる：稲妻のジグザグ
        const jag = (rng() - 0.5) * JAGGEDNESS * (isRetry ? 1.3 : 1.0 - 0.25 * t);
        const nextDir = rotate2(dir, jag);
        const zTarget =
          Math.sin(Math.atan2(pos.y, pos.x) * 2.0 + opts.zPhase) * Z_DRIFT_SCALE * 0.5 +
          (rng() - 0.5) * 0.07;
        const nextPos = new THREE.Vector3(
          pos.x + nextDir.x * stepLen,
          pos.y + nextDir.y * stepLen,
          THREE.MathUtils.lerp(pos.z, zTarget, 0.28)
        );
        reach += stepLen;
        if (reach > maxReach) maxReach = reach;

        const thickness = width * (1.0 - t * 0.55);
        segments.push({
          a: pos.clone(),
          b: nextPos.clone(),
          thickness,
          depth,
          retry: isRetry,
          reach,
          prev: last,
          next: -1,
        });
        if (last >= 0) segments[last].next = segments.length - 1;
        last = segments.length - 1;

        if (!isRetry && depth <= 1 && i >= 2 && i <= numSteps - 2) {
          nodes.push({ pos: nextPos.clone(), dir: nextDir.clone() });
        }

        // 枝分かれ：探索の枝
        if (depth < opts.maxDepth && i >= 1 && i < numSteps - 1 && rng() < opts.branchProb * (isRetry ? 0.5 : 1)) {
          const side = rng() < 0.5 ? 1 : -1;
          const bDir = rotate2(nextDir, side * (0.3 + rng() * 0.45));
          const sub = Math.max(3, Math.floor((numSteps - i) * (0.45 + rng() * 0.3)));
          grow(nextPos, bDir, sub, depth + 1, thickness * 0.6, reach, isRetry || depth + 1 >= 2);
        }

        // やり直しの枝：短く折れて、すぐ消える試し
        if (!isRetry && rng() < opts.retryProb) {
          const side = rng() < 0.5 ? 1 : -1;
          const rDir = rotate2(nextDir, side * (0.7 + rng() * 0.9));
          grow(nextPos, rDir, 2 + Math.floor(rng() * 3), depth + 1, thickness * 0.42, reach, true);
        }

        if (i === numSteps - 1 && !isRetry && rng() < 0.8) {
          sparks.push({
            pos: nextPos.clone(),
            size: 0.6 + rng() * 0.8,
            drift: new THREE.Vector3((rng() - 0.5) * 0.05, (rng() - 0.5) * 0.05, (rng() - 0.5) * 0.04),
            phase: rng() * Math.PI * 2,
          });
        }

        pos = nextPos;
        dir = dir.clone().lerp(nextDir, 0.22).normalize();
      }
    }

    grow(origin, baseDir, opts.steps, 0, opts.width, 0, false);
    joinSegments(segments);

    // 主幹の中ほどを、雲を照らす光の位置にする
    const trunk = segments.filter(seg => seg.depth === 0);
    const mid = trunk[Math.floor(trunk.length * 0.5)] || segments[0];
    return { segments, sparks, nodes, maxReach: Math.max(maxReach, 0.001), light: mid.b.clone() };
  }

  const startAngle = rng() * Math.PI * 2;
  const firstOrigin = new THREE.Vector3(
    Math.cos(startAngle) * INITIAL_RADIUS,
    Math.sin(startAngle) * INITIAL_RADIUS,
    (rng() - 0.5) * Z_DRIFT_SCALE
  );
  const firstDir = new THREE.Vector2(-Math.sin(startAngle), Math.cos(startAngle));

  const total = DIVERGE_STRIKES + CONVERGE_STRIKES;
  for (let s = 0; s < total; s++) {
    const converging = s >= DIVERGE_STRIKES;
    const k = converging ? (s - DIVERGE_STRIKES + 1) / CONVERGE_STRIKES : 0;
    let origin;
    let baseDir;

    if (s === 0 || spawn.length === 0) {
      origin = firstOrigin.clone();
      baseDir = firstDir.clone();
    } else {
      // 発散の間は新しい枝先から、収束の間は外側の枝先から出る
      let pick;
      if (converging) {
        const outer = spawn.filter(p => p.pos.length() < 0.95).sort((p, q) => q.pos.length() - p.pos.length());
        pick = outer[Math.floor(rng() * Math.min(outer.length, 24))];
      } else {
        const recent = Math.max(0, spawn.length - 60);
        pick = spawn[recent + Math.floor(Math.pow(rng(), 0.7) * (spawn.length - recent))];
      }
      origin = pick.pos.clone();
      const radial = new THREE.Vector2(origin.x, origin.y);
      const rLen = radial.length();
      if (rLen > 0.001) {
        const tangent = new THREE.Vector2(-radial.y / rLen, radial.x / rLen);
        const inward = radial.clone().divideScalar(-rLen);
        baseDir = pick.dir.clone().multiplyScalar(0.35).addScaledVector(tangent, 0.65);
        if (converging) baseDir.addScaledVector(inward, 0.35 * k);
        baseDir.normalize();
      } else {
        baseDir = pick.dir.clone();
      }
    }

    const strike = growStrike(origin, baseDir, converging
      ? { steps: 16, width: 1.15 + 0.6 * k, inward: 0.08 + 0.2 * k, branchProb: 0.32, retryProb: 0.22, maxDepth: 2, zPhase: s * 0.45 }
      : { steps: 14, width: 0.9, inward: 0.012, branchProb: 0.5, retryProb: 0.42, maxDepth: 3, zPhase: s * 0.45 });

    for (const node of strike.nodes) spawn.push(node);
    strike.probe = s < PROBE_STRIKES;
    if (strike.probe) {
      strike.start = FIRST_STRIKE + s * PROBE_INTERVAL;
    } else if (converging) {
      strike.start = THREE.MathUtils.lerp(CONVERGE_START, FINAL_START, (s - DIVERGE_STRIKES) / CONVERGE_STRIKES);
    } else {
      strike.start = THREE.MathUtils.lerp(ADVANCE_START, CONVERGE_START, (s - PROBE_STRIKES) / (DIVERGE_STRIKES - PROBE_STRIKES));
    }
    strike.power = converging ? 0.85 + 0.25 * k : 0.75;
    strikes.push(strike);
  }

  // 収束の一本：外の枝先から、渦をたどって目へ落ちる
  const outerMost = spawn
    .filter(p => p.pos.length() < 0.9)
    .reduce((best, p) => (p.pos.length() > best.pos.length() ? p : best), spawn[0]);
  const oR = new THREE.Vector2(outerMost.pos.x, outerMost.pos.y);
  const oLen = Math.max(0.001, oR.length());
  const finalDir = new THREE.Vector2(-oR.y / oLen, oR.x / oLen).addScaledVector(oR, -0.6 / oLen).normalize();
  const finalStrike = growStrike(outerMost.pos.clone(), finalDir, {
    steps: 40, width: 2.2, inward: 0.3, branchProb: 0.22, retryProb: 0.1, maxDepth: 2, zPhase: 1.7, toEye: true,
  });
  finalStrike.start = FINAL_START;
  finalStrike.power = 1.35;
  finalStrike.final = true;
  strikes.push(finalStrike);

  return strikes;
}

// ============================================================================
// シェーダー
// ============================================================================
const lightningVertexShader = /* glsl */ `
  attribute float aSide;
  attribute float aAlpha;
  attribute float aFlash;
  attribute float aAge;
  attribute float aDepth;
  attribute float aCore;

  varying float vCore;
  varying vec2 vUv;
  varying float vAlpha;
  varying float vFlash;
  varying float vAge;
  varying float vDepth;

  void main() {
    vUv = vec2(uv.x, aSide);
    vAlpha = aAlpha;
    vFlash = aFlash;
    vAge = aAge;
    vDepth = aDepth;
    vCore = aCore;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const lightningFragmentShader = /* glsl */ `
  uniform vec3 uColorFlash;
  uniform vec3 uColorCoreAfter;
  uniform vec3 uColorGlowViolet;
  uniform vec3 uColorGlowPearl;
  uniform vec3 uColorGlowFlash;
  varying float vCore;
  varying vec2 vUv;
  varying float vAlpha;
  varying float vFlash;
  varying float vAge;
  varying float vDepth;

  void main() {
    float dist = abs(vUv.y);

    float coreR = vCore * mix(1.0, 1.35, vFlash);
    float core = exp(-pow(dist / coreR, 2.0) * 2.0);
    float halo = exp(-dist * dist * 4.5) * (1.0 - smoothstep(0.72, 1.0, dist));
    float haloLife = 0.18 + 0.82 * exp(-vAge * 0.55);

    vec3 afterGlow = mix(uColorGlowViolet, uColorGlowPearl, clamp(vAge * 0.09 + vDepth * 0.25, 0.0, 1.0));
    vec3 glowColor = mix(afterGlow, uColorGlowFlash, clamp(vFlash * 1.2, 0.0, 1.0));
    vec3 agedCore = mix(uColorCoreAfter, uColorGlowPearl, clamp(vAge * 0.08 + vDepth * 0.18, 0.0, 0.7));
    vec3 coreColor = mix(agedCore, uColorFlash, clamp(vFlash * 1.3, 0.0, 1.0));

    // 芯のすぐ外の明るい縁：光が芯からあふれる
    float rim = exp(-pow(dist / (coreR * 2.4), 2.0) * 2.0) - core;
    vec3 rimColor = mix(glowColor, vec3(1.0), 0.45 + 0.45 * vFlash);
    // 芯の中央は、残光でも白く細い筋を残す（厚みのある光の管に見せる）
    float spine = exp(-pow(dist / (coreR * 0.38), 2.0) * 2.0);

    vec3 col = glowColor;
    col = mix(col, rimColor, clamp(rim, 0.0, 1.0));
    col = mix(col, coreColor, clamp(core * 1.15, 0.0, 1.0));
    col = mix(col, vec3(1.0), clamp(spine * (0.35 + 0.6 * vFlash) * haloLife, 0.0, 1.0));

    float alpha = (halo * mix(0.18, 0.6, vFlash) * haloLife
      + max(rim, 0.0) * mix(0.32, 0.75, vFlash) * haloLife
      + core * mix(0.45 + 0.5 * exp(-vAge * 0.2), 1.0, vFlash)) * vAlpha;

    if (alpha < 0.003) discard;
    gl_FragColor = vec4(col, clamp(alpha, 0.0, 1.0));
  }
`;

const cloudVertexShader = /* glsl */ `
  varying vec2 vPos;
  void main() {
    vPos = position.xy;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

// 渦を巻くエネルギーの雲：墨のように重く、稲妻が走ると内側から光る
const cloudFragmentShader = /* glsl */ `
  uniform float uTime;
  uniform float uBuild;
  uniform float uConverge;
  uniform float uDissolve;
  uniform vec2 uResolution;
  uniform vec3 uFlashPos[${MAX_FLASH_LIGHTS}];
  uniform float uFlashAmp[${MAX_FLASH_LIGHTS}];
  varying vec2 vPos;

  float hash(vec2 p) {
    p = fract(p * vec2(123.34, 456.21));
    p += dot(p, p + 45.32);
    return fract(p.x * p.y);
  }
  float noise(vec2 p) {
    vec2 i = floor(p);
    vec2 f = fract(p);
    f = f * f * (3.0 - 2.0 * f);
    return mix(mix(hash(i), hash(i + vec2(1.0, 0.0)), f.x),
               mix(hash(i + vec2(0.0, 1.0)), hash(i + vec2(1.0, 1.0)), f.x), f.y);
  }
  float fbm(vec2 p) {
    float v = 0.0;
    float a = 0.5;
    mat2 m = mat2(1.6, 1.2, -1.2, 1.6);
    for (int i = 0; i < 5; i++) {
      v += a * noise(p);
      p = m * p;
      a *= 0.5;
    }
    return v;
  }

  void main() {
    vec2 p = vPos;
    float r = length(p);
    float a = atan(p.y, p.x);

    // 渦：内側ほど速く巻く
    float sw = a + 2.1 * log(r + 0.06) - uTime * (0.05 + 0.1 / (r + 0.3));
    vec2 q = vec2(cos(sw), sin(sw)) * r;
    vec2 w = vec2(fbm(q * 2.0 + uTime * 0.03), fbm(q * 2.0 + vec2(5.2, 1.3) - uTime * 0.02));
    float nSwirl = fbm(q * 2.4 + w * 1.7);
    // もくもくと盛り上がる塊：渦に流されきらない、厚みのある雲の肌
    vec2 pb = p * 3.2 + w * 1.2 + vec2(uTime * 0.04, -uTime * 0.03);
    float fb = fbm(pb);
    float billow = 1.0 - abs(2.0 * fb - 1.0);
    billow = pow(billow, 1.6);
    float n = mix(nSwirl, nSwirl * 0.45 + billow * 0.7, 0.55);
    float arms = 0.5 + 0.5 * cos(2.0 * sw);

    float ring = smoothstep(0.04, 0.34, r) * (1.0 - smoothstep(0.72, 1.3, r));
    float dens = smoothstep(0.36, 0.8, n * (0.7 + 0.55 * arms)) * ring * uBuild;
    // 収束が進むと、目の周りに雲が締まる
    float eye = exp(-pow((r - 0.2) / 0.13, 2.0));
    dens += uConverge * eye * smoothstep(0.3, 0.75, n) * 0.85;
    dens = clamp(dens, 0.0, 1.0);

    float glow = 0.0;
    for (int i = 0; i < ${MAX_FLASH_LIGHTS}; i++) {
      vec2 d = p - uFlashPos[i].xy;
      glow += uFlashAmp[i] * exp(-dot(d, d) / 0.07);
    }

    // 塊の上側が明るく、下側が沈む（左上からの光）
    float e = 0.02;
    float bx = fbm(pb + vec2(e * 3.2, 0.0)) - fb;
    float by = fbm(pb + vec2(0.0, e * 3.2)) - fb;
    float relief = clamp(0.5 + (-bx + by) * 9.0, 0.0, 1.0);
    float shade = mix(fbm(q * 5.5 - w * 1.3), relief, 0.6);
    vec3 light = vec3(0.84, 0.86, 0.94);
    vec3 mid = vec3(0.42, 0.44, 0.6);
    vec3 ink = vec3(0.13, 0.14, 0.25);
    vec3 col = mix(light, mid, smoothstep(0.0, 0.45, dens));
    col = mix(col, ink, smoothstep(0.4, 1.0, dens) * (0.35 + 0.65 * (1.0 - shade)));
    col = mix(col, light, smoothstep(0.55, 1.0, shade) * smoothstep(0.15, 0.7, dens) * 0.35);

    // 内側から照らされる：青白く、雲の厚いところほど光を抱える
    vec3 lit = mix(vec3(0.62, 0.78, 1.0), vec3(0.95, 0.97, 1.0), clamp(glow - 0.6, 0.0, 1.0));
    col = mix(col, lit, clamp(glow * (0.35 + 0.9 * dens), 0.0, 0.92));

    float alpha = dens * 0.78 + clamp(glow, 0.0, 1.0) * (0.05 + 0.25 * dens);
    alpha *= uDissolve;
    // 図の枠の縁で切れないよう、画面の縁に近づくほど薄れる
    vec2 su = gl_FragCoord.xy / uResolution;
    vec2 edge = min(su, 1.0 - su) * vec2(uResolution.x / uResolution.y, 1.0);
    alpha *= smoothstep(0.0, 0.2, min(edge.x, edge.y));
    if (alpha < 0.003) discard;
    gl_FragColor = vec4(col, clamp(alpha, 0.0, 1.0));
  }
`;

const auraVertexShader = /* glsl */ `
  varying vec2 vUv;
  void main() {
    vUv = uv * 2.0 - 1.0;
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const auraFragmentShader = /* glsl */ `
  uniform vec3 uColor;
  uniform float uIntensity;
  varying vec2 vUv;
  void main() {
    float r = length(vUv);
    if (r > 1.0) discard;
    float alpha = pow(1.0 - r, 2.6) * uIntensity;
    gl_FragColor = vec4(uColor, alpha);
  }
`;

const pointVertexShader = /* glsl */ `
  attribute float aSize;
  attribute float aAlpha;
  varying float vAlpha;
  varying float vFade;
  void main() {
    vAlpha = aAlpha;
    vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
    vFade = clamp(1.25 - (-mvPosition.z - 3.3) * 0.9, 0.35, 1.0);
    gl_PointSize = aSize * (260.0 / max(0.5, -mvPosition.z));
    gl_Position = projectionMatrix * mvPosition;
  }
`;

const pointFragmentShader = /* glsl */ `
  uniform vec3 uColorCore;
  uniform vec3 uColorHalo;
  uniform float uSharp;
  varying float vAlpha;
  varying float vFade;
  void main() {
    vec2 p = gl_PointCoord * 2.0 - 1.0;
    float r = length(p);
    if (r > 1.0) discard;
    float core = exp(-r * r * uSharp);
    float halo = pow(1.0 - r, 2.1) * 0.4;
    vec3 col = mix(uColorHalo, uColorCore, core);
    float alpha = (core + halo) * vAlpha * vFade;
    if (alpha < 0.004) discard;
    gl_FragColor = vec4(col, alpha);
  }
`;

// ============================================================================
// 渦の場の粒
// ============================================================================
function buildDustField(seed) {
  const rng = createRng(seed);
  const dust = [];
  for (let i = 0; i < DUST_COUNT; i++) {
    const r = 0.16 + Math.pow(rng(), 0.8) * 1.0;
    const arm = Math.floor(rng() * 2);
    const onArm = rng() < 0.4;
    const scatter = onArm ? (rng() - 0.5) * 1.1 : rng() * Math.PI * 2;
    dust.push({
      r,
      theta: arm * Math.PI + 2.3 * Math.log(r / 0.16) + scatter,
      z: (rng() - 0.5) * 0.5 * (0.4 + r),
      omega: 0.11 * Math.pow(0.35 / r, 1.1),
      inward: 0.004 + rng() * 0.006,
      size: (onArm ? 0.13 : 0.09) + rng() * 0.16,
      bright: onArm ? 0.55 + rng() * 0.45 : 0.25 + rng() * 0.35,
      phase: rng() * Math.PI * 2,
      twinkle: 0.6 + rng() * 1.8,
    });
  }
  return dust;
}

function flashAt(age) {
  let f = 0;
  for (const [t0, amp] of FLICKER_PULSES) {
    const d = age - t0;
    if (d < 0) continue;
    f = Math.max(f, amp * Math.exp(-d / (FLASH_DURATION * 0.42)));
  }
  return Math.min(1, f);
}

function pointsMaterial(core, halo, sharp) {
  return new THREE.ShaderMaterial({
    vertexShader: pointVertexShader,
    fragmentShader: pointFragmentShader,
    uniforms: {
      uColorCore: { value: new THREE.Color(core) },
      uColorHalo: { value: new THREE.Color(halo) },
      uSharp: { value: sharp },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.NormalBlending,
  });
}

function pointsBuffer(count) {
  const positions = new Float32Array(count * 3);
  const sizes = new Float32Array(count);
  const alphas = new Float32Array(count);
  const geometry = new THREE.BufferGeometry();
  geometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  geometry.setAttribute("aSize", new THREE.BufferAttribute(sizes, 1));
  geometry.setAttribute("aAlpha", new THREE.BufferAttribute(alphas, 1));
  return { positions, sizes, alphas, geometry };
}

// ============================================================================
// メインエクスポート関数
// ============================================================================
export function createOverviewPreview(canvas) {
  const renderer = new THREE.WebGLRenderer({
    canvas,
    alpha: true,
    antialias: true,
    powerPreference: "high-performance",
  });
  renderer.setClearColor(0x000000, 0);
  renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(34, 1, 0.1, 20);
  camera.position.set(0, 0, 3.8);
  camera.lookAt(0, 0, 0);

  const vortexGroup = new THREE.Group();
  scene.add(vortexGroup);

  // --- 雲 ---
  const cloudMaterial = new THREE.ShaderMaterial({
    vertexShader: cloudVertexShader,
    fragmentShader: cloudFragmentShader,
    uniforms: {
      uTime: { value: 0 },
      uBuild: { value: 0 },
      uConverge: { value: 0 },
      uDissolve: { value: 1 },
      uResolution: { value: new THREE.Vector2(1, 1) },
      uFlashPos: { value: Array.from({ length: MAX_FLASH_LIGHTS }, () => new THREE.Vector3()) },
      uFlashAmp: { value: new Array(MAX_FLASH_LIGHTS).fill(0) },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.NormalBlending,
  });
  const cloudMesh = new THREE.Mesh(new THREE.PlaneGeometry(CLOUD_SIZE, CLOUD_SIZE), cloudMaterial);
  cloudMesh.position.z = -0.25;
  cloudMesh.renderOrder = 0;
  vortexGroup.add(cloudMesh);

  // --- 粒 ---
  const dustField = buildDustField(20261204);
  const dust = pointsBuffer(DUST_COUNT);
  const dustPoints = new THREE.Points(dust.geometry, pointsMaterial(COLOR_DUST_CORE, COLOR_DUST_HALO, 14.0));
  dustPoints.frustumCulled = false;
  dustPoints.renderOrder = 1;
  vortexGroup.add(dustPoints);

  // --- 稲妻 ---
  const MAX_SEGMENTS = 9000;
  const positions = new Float32Array(MAX_SEGMENTS * 4 * 3);
  const uvs = new Float32Array(MAX_SEGMENTS * 4 * 2);
  const sides = new Float32Array(MAX_SEGMENTS * 4);
  const alphas = new Float32Array(MAX_SEGMENTS * 4);
  const flashes = new Float32Array(MAX_SEGMENTS * 4);
  const ages = new Float32Array(MAX_SEGMENTS * 4);
  const depths = new Float32Array(MAX_SEGMENTS * 4);
  const cores = new Float32Array(MAX_SEGMENTS * 4);
  const indices = new Uint16Array(MAX_SEGMENTS * 6);
  for (let i = 0; i < MAX_SEGMENTS; i++) {
    const v = i * 4;
    indices.set([v, v + 1, v + 2, v + 2, v + 1, v + 3], i * 6);
    uvs.set([0, 0, 0, 1, 1, 0, 1, 1], v * 2);
    sides.set([-1, 1, -1, 1], v);
  }
  const lightningGeometry = new THREE.BufferGeometry();
  lightningGeometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  lightningGeometry.setAttribute("uv", new THREE.BufferAttribute(uvs, 2));
  lightningGeometry.setAttribute("aSide", new THREE.BufferAttribute(sides, 1));
  lightningGeometry.setAttribute("aAlpha", new THREE.BufferAttribute(alphas, 1));
  lightningGeometry.setAttribute("aFlash", new THREE.BufferAttribute(flashes, 1));
  lightningGeometry.setAttribute("aAge", new THREE.BufferAttribute(ages, 1));
  lightningGeometry.setAttribute("aDepth", new THREE.BufferAttribute(depths, 1));
  lightningGeometry.setAttribute("aCore", new THREE.BufferAttribute(cores, 1));
  lightningGeometry.setIndex(new THREE.BufferAttribute(indices, 1));

  const lightningMaterial = new THREE.ShaderMaterial({
    vertexShader: lightningVertexShader,
    fragmentShader: lightningFragmentShader,
    uniforms: {
      uColorFlash: { value: new THREE.Color(COLOR_CORE_FLASH) },
      uColorCoreAfter: { value: new THREE.Color(COLOR_CORE_AFTER) },
      uColorGlowViolet: { value: new THREE.Color(COLOR_GLOW_VIOLET) },
      uColorGlowPearl: { value: new THREE.Color(COLOR_GLOW_PEARL) },
      uColorGlowFlash: { value: new THREE.Color(COLOR_GLOW_FLASH) },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    side: THREE.DoubleSide,
    blending: THREE.NormalBlending,
  });
  const lightningMesh = new THREE.Mesh(lightningGeometry, lightningMaterial);
  lightningMesh.frustumCulled = false;
  lightningMesh.renderOrder = 2;
  vortexGroup.add(lightningMesh);

  // --- 枝先の火花 ---
  const MAX_SPARKS = 900;
  const sparkBuf = pointsBuffer(MAX_SPARKS);
  const sparkPoints = new THREE.Points(sparkBuf.geometry, pointsMaterial(COLOR_CORE_FLASH, COLOR_GLOW_VIOLET, 9.0));
  sparkPoints.frustumCulled = false;
  sparkPoints.renderOrder = 3;
  vortexGroup.add(sparkPoints);

  // --- 閃光の暈 ---
  const auraMaterial = new THREE.ShaderMaterial({
    vertexShader: auraVertexShader,
    fragmentShader: auraFragmentShader,
    uniforms: {
      uColor: { value: new THREE.Color(0xa9c8ff) },
      uIntensity: { value: 0 },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.NormalBlending,
  });
  const auraMesh = new THREE.Mesh(new THREE.PlaneGeometry(2.6, 2.6), auraMaterial);
  auraMesh.renderOrder = 4;
  vortexGroup.add(auraMesh);

  let cachedCycleIndex = -1;
  let cachedStrikes = [];
  function getCycleData(cycleIndex) {
    if (cycleIndex !== cachedCycleIndex) {
      cachedCycleIndex = cycleIndex;
      cachedStrikes = buildLightningCycle(20260319 + cycleIndex * 7919);
    }
    return cachedStrikes;
  }

  // スマートフォン（指で触る画面か、幅 768px 未満）では、描く画素を MOBILE_MAX_PIXELS までに抑え、
  // 一秒に MOBILE_FPS 回だけ描く。PC は今までどおり。
  const coarsePointer = window.matchMedia('(pointer: coarse)');
  function isSmallScreen(width) {
    return coarsePointer.matches || width < 768;
  }

  let lastWidth = 0;
  let lastHeight = 0;
  let lastDpr = 0;
  function syncSize() {
    const width = canvas.clientWidth || canvas.width || 800;
    const height = canvas.clientHeight || canvas.height || 600;
    let dpr = Math.min(window.devicePixelRatio || 1, 2);
    if (isSmallScreen(width)) dpr = Math.min(dpr, Math.sqrt(MOBILE_MAX_PIXELS / (width * height)));
    if (width !== lastWidth || height !== lastHeight || dpr !== lastDpr) {
      lastWidth = width;
      lastHeight = height;
      lastDpr = dpr;
      renderer.setPixelRatio(dpr);
      renderer.setSize(width, height, false);
      camera.aspect = width / Math.max(1, height);
      cloudMaterial.uniforms.uResolution.value.set(width * dpr, height * dpr);
      camera.updateProjectionMatrix();
      return true;
    }
    return false;
  }

  let lastFrame = -1;
  let lastDuration;

  const tmpA = new THREE.Vector3();
  const tmpB = new THREE.Vector3();
  const lights = [];

  function draw(elapsedSeconds, duration = SCENE_TIME_SCALE) {
    if (renderer.getContext().isContextLost()) {
      lastFrame = -1;
      return false;
    }
    const resized = syncSize();

    let safeTime = Math.max(0, Number.isFinite(elapsedSeconds) ? elapsedSeconds : 0);
    if (isSmallScreen(lastWidth)) {
      const frame = Math.floor(safeTime * MOBILE_FPS);
      if (!resized && frame === lastFrame && duration === lastDuration) return true;
      lastFrame = frame;
      lastDuration = duration;
      safeTime = frame / MOBILE_FPS;
    }
    const cycleIndex = Math.floor(safeTime / duration);
    const cycleSeconds = safeTime - cycleIndex * duration;
    const progress = cycleSeconds / duration;
    const t = progress * SCENE_TIME_SCALE;
    const strikes = getCycleData(cycleIndex);

    vortexGroup.rotation.z = t * 0.045;
    vortexGroup.rotation.x = Math.sin(t * 0.22) * 0.12;
    vortexGroup.rotation.y = Math.cos(t * 0.18) * 0.14;

    const fade = THREE.MathUtils.smoothstep(progress, FADE_OUT_START, 1);
    const dissolve = 1 - fade;

    let segCount = 0;
    let sparkCount = 0;
    let maxFlash = 0;
    let auraIntensity = 0;
    const auraCenter = new THREE.Vector3();
    lights.length = 0;

    for (let s = 0; s < strikes.length; s++) {
      const strike = strikes[s];
      const secondsSinceStrike = cycleSeconds - strike.start * duration;
      if (secondsSinceStrike < 0) continue;

      const age = (progress - strike.start) * SCENE_TIME_SCALE;
      const leaderTime = LEADER_DURATION * (strike.final ? 2.4 : 1);
      let reveal = 1.0 - Math.pow(1.0 - THREE.MathUtils.clamp(secondsSinceStrike / leaderTime, 0, 1), 2.2);
      let visibility = 1;
      if (strike.probe) {
        // 伸びた先から引き、次の試みまで根元だけが残る。
        const attempt = secondsSinceStrike / (PROBE_INTERVAL * duration);
        const retreat = THREE.MathUtils.smoothstep(attempt, 0.42, 0.94);
        reveal *= THREE.MathUtils.lerp(0.68, 0.16, retreat);
        visibility = THREE.MathUtils.lerp(0.8, 0.24, retreat);
      }
      const flashAge = secondsSinceStrike - leaderTime * 0.85;
      const flash = flashAt(strike.final ? flashAge * 0.65 : flashAge)
        * (0.35 + 0.65 * reveal) * Math.min(1.0, strike.power) * visibility;
      if (flash > maxFlash) maxFlash = flash;
      if (flash > 0.02) {
        lights.push({ pos: strike.light, amp: flash * strike.power * dissolve });
        const intensity = flash * (strike.final ? 0.55 : 0.3) * dissolve;
        if (intensity > auraIntensity) {
          auraIntensity = intensity;
          auraCenter.copy(strike.light);
        }
      }

      const afterglow = Math.exp(-age * 0.1);
      const baseAlpha = (flash * 0.45 + afterglow * 0.8 * visibility) * Math.min(1.0, 0.4 + reveal) * dissolve;
      if (baseAlpha < 0.004) continue;

      const ageThinning = 1.0 / (1.0 + age * 0.1);
      const sway = Math.min(0.014, age * 0.0014);

      for (const seg of strike.segments) {
        if (segCount >= MAX_SEGMENTS) break;
        if (seg.reach > reveal * strike.maxReach * 1.02) continue;

        // やり直しの枝は、光ったあとすぐに消える。残るのは探索の幹
        let fate = 1.0;
        if (seg.retry) fate = Math.exp(-age * 0.9);
        else if (seg.depth >= 1) fate = 0.35 + 0.65 * Math.exp(-age * 0.18);
        const segAlpha = baseAlpha * fate * (1.0 - (seg.reach / strike.maxReach) * 0.25);
        if (segAlpha < 0.004) continue;

        // 揺らぎは位置で決める。継ぎ目の両側が同じだけ動き、帯が切れない
        const sA = Math.sin(t * 1.45 + seg.a.x * 9.0 + seg.a.y * 7.0) * sway;
        const sB = Math.sin(t * 1.45 + seg.b.x * 9.0 + seg.b.y * 7.0) * sway;
        const zA = Math.cos(t * 1.1 + seg.a.x * 6.0 - seg.a.y * 8.0) * sway * 1.4;
        const zB = Math.cos(t * 1.1 + seg.b.x * 6.0 - seg.b.y * 8.0) * sway * 1.4;
        tmpA.set(seg.a.x + sA, seg.a.y - sA * 0.7, seg.a.z + zA);
        tmpB.set(seg.b.x + sB, seg.b.y - sB * 0.7, seg.b.z + zB);

        const widthBase = CORE_HALF_WIDTH * (1.0 + flash * 0.9) * ageThinning * (0.65 + 0.35 * dissolve);
        const coreA = widthBase * (0.25 + 0.75 * seg.thickness);
        const coreB = widthBase * (0.25 + 0.75 * seg.thicknessB);
        // にじみは芯の幅に比べて、細い枝ほど広く、太い幹ほど控えめに
        const haloOf = c => Math.min(c * HALO_SCALE, c * 2.6 + 0.032) * (1.0 + flash * 0.45);
        const halfA = haloOf(coreA);
        const halfB = haloOf(coreB);

        const v = segCount * 4;
        const p = v * 3;
        positions[p + 0] = tmpA.x + seg.na.x * halfA;
        positions[p + 1] = tmpA.y + seg.na.y * halfA;
        positions[p + 2] = tmpA.z;
        positions[p + 3] = tmpA.x - seg.na.x * halfA;
        positions[p + 4] = tmpA.y - seg.na.y * halfA;
        positions[p + 5] = tmpA.z;
        positions[p + 6] = tmpB.x + seg.nb.x * halfB;
        positions[p + 7] = tmpB.y + seg.nb.y * halfB;
        positions[p + 8] = tmpB.z;
        positions[p + 9] = tmpB.x - seg.nb.x * halfB;
        positions[p + 10] = tmpB.y - seg.nb.y * halfB;
        positions[p + 11] = tmpB.z;
        cores[v + 0] = cores[v + 1] = coreA / halfA;
        cores[v + 2] = cores[v + 3] = coreB / halfB;
        for (let k = 0; k < 4; k++) {
          alphas[v + k] = segAlpha;
          flashes[v + k] = flash;
          ages[v + k] = age;
          depths[v + k] = seg.depth;
        }
        segCount++;
      }

      for (const sp of strike.sparks) {
        if (sparkCount >= MAX_SPARKS) break;
        const life = THREE.MathUtils.clamp(1.0 - age / 3.0, 0, 1);
        if (life <= 0.01 || reveal < 0.95) continue;
        const drift = Math.min(age, 3.0);
        const i3 = sparkCount * 3;
        sparkBuf.positions[i3 + 0] = sp.pos.x + sp.drift.x * drift + Math.sin(t * 1.9 + sp.phase) * 0.008;
        sparkBuf.positions[i3 + 1] = sp.pos.y + sp.drift.y * drift + Math.cos(t * 1.6 + sp.phase) * 0.008;
        sparkBuf.positions[i3 + 2] = sp.pos.z + sp.drift.z * drift;
        sparkBuf.sizes[sparkCount] = sp.size * (0.7 + flash * 0.8) * life;
        sparkBuf.alphas[sparkCount] = Math.pow(life, 1.4) * (0.45 + flash * 0.5) * dissolve;
        sparkCount++;
      }
    }

    // 雲：稲妻が増えるにつれて厚くなり、収束の一本で目が締まる
    lights.sort((a, b) => b.amp - a.amp);
    const u = cloudMaterial.uniforms;
    u.uTime.value = t;
    u.uBuild.value = 0.25 + 0.18 * THREE.MathUtils.smoothstep(progress, 0, ADVANCE_START)
      + 0.57 * THREE.MathUtils.smoothstep(progress, ADVANCE_START, FINAL_START);
    u.uConverge.value = THREE.MathUtils.smoothstep(progress, CONVERGE_START, FINAL_START + 0.04);
    u.uDissolve.value = dissolve;
    for (let i = 0; i < MAX_FLASH_LIGHTS; i++) {
      const light = lights[i];
      if (light) u.uFlashPos.value[i].copy(light.pos);
      u.uFlashAmp.value[i] = light ? light.amp : 0;
    }

    // 粒：閃光のたびに明るむ
    const gain = (0.18 + 0.62 * THREE.MathUtils.smoothstep(t, 0.0, 7.0)) * dissolve * (1.0 + maxFlash * 0.9);
    for (let i = 0; i < DUST_COUNT; i++) {
      const d = dustField[i];
      const r = Math.max(0.08, d.r - d.inward * t);
      const th = d.theta + d.omega * t;
      dust.positions[i * 3 + 0] = Math.cos(th) * r;
      dust.positions[i * 3 + 1] = Math.sin(th) * r;
      dust.positions[i * 3 + 2] = d.z + Math.sin(t * 0.4 + d.phase) * 0.03;
      const tw = 0.65 + 0.35 * Math.sin(t * d.twinkle + d.phase);
      dust.sizes[i] = d.size * (0.85 + 0.3 * tw);
      dust.alphas[i] = d.bright * tw * gain * 0.55;
    }
    dust.geometry.attributes.position.needsUpdate = true;
    dust.geometry.attributes.aSize.needsUpdate = true;
    dust.geometry.attributes.aAlpha.needsUpdate = true;

    if (auraIntensity > 0.002) {
      auraMesh.visible = true;
      auraMesh.position.lerp(auraCenter, 0.55);
      auraMaterial.uniforms.uIntensity.value = auraIntensity;
    } else {
      auraMesh.visible = false;
    }

    lightningGeometry.setDrawRange(0, segCount * 6);
    for (const name of ["position", "aAlpha", "aFlash", "aAge", "aDepth", "aCore"]) {
      lightningGeometry.attributes[name].needsUpdate = true;
    }
    sparkBuf.geometry.setDrawRange(0, sparkCount);
    sparkBuf.geometry.attributes.position.needsUpdate = true;
    sparkBuf.geometry.attributes.aSize.needsUpdate = true;
    sparkBuf.geometry.attributes.aAlpha.needsUpdate = true;

    renderer.render(scene, camera);
    return true;
  }

  return { draw };
}
