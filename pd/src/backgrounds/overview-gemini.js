// hero-overview-preview.js
import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';

// ============================================================================
// 調整用定数（アニメーションの周期・稲妻の密度・渦の巻き具合・色調）
// ============================================================================
const CYCLE_DURATION = 18.0;       // 一巡の長さ（秒）
const STRIKE_INTERVAL = 0.62;      // 次の稲妻が走るまでの間隔（秒）
const MAX_STRIKES = 20;            // 一巡の中で走る稲妻の総本数
const FADE_OUT_START = 13.8;       // 全体がゆっくり溶け始める時刻（秒）
const FLASH_DURATION = 0.14;       // 走った瞬間の鋭い閃光の持続時間（秒）

const INITIAL_RADIUS = 0.22;       // 最初の稲妻が始まる中心からの半径
const STEP_LENGTH = 0.088;         // 稲妻1セグメントの基本の長さ
const MAIN_SEGMENTS = 15;          // 主幹のセグメント数
const BRANCH_DEPTH = 2;            // 枝分かれの深さ（0:なし, 1:一次分岐, 2:二次分岐）
const BRANCH_PROBABILITY = 0.42;   // 各節点から枝分かれする確率

const VORTEX_SWIRL_STRENGTH = 0.34; // 渦の巻きの強さ（接線方向へ曲げられる力）
const VORTEX_INWARD_PULL = 0.035;   // 中心へ緩やかに引き寄せる力（0で等半径を巡る）
const JAGGEDNESS = 0.38;            // 稲妻のギザギザの折れ幅（ラジアン）
const Z_DRIFT_SCALE = 0.42;         // 奥行き（Z軸）のゆらぎの強さ

const COLOR_CORE_FLASH = 0xf8f9ff;  // 走った瞬間の芯の色（白に近い淡い青白）
const COLOR_CORE_AFTER = 0x434d7a;  // 残光の芯の色（白いすりガラス上で沈まない淡い藍）
const COLOR_GLOW_VIOLET = 0x7b6ea8; // にじみ光の色（すみれ色）
const COLOR_GLOW_PEARL = 0x9fa8bd;  // 外縁の淡い光・粒子の色（パールグレー）

// ============================================================================
// シード付き決定論的乱数（Mulberry32）
// 渡された時刻のみで完全に同じ稲妻と渦の形を再構成するため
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

// ============================================================================
// 稲妻の分岐ネットワークを事前生成（時刻に依存しない純粋な幾何データ）
// ============================================================================
function buildLightningCycle(seed) {
  const rng = createRng(seed);
  const strikes = [];
  const spawnCandidates = [];

  const startAngle = rng() * Math.PI * 2;
  const firstOrigin = new THREE.Vector3(
    Math.cos(startAngle) * INITIAL_RADIUS,
    Math.sin(startAngle) * INITIAL_RADIUS,
    (rng() - 0.5) * Z_DRIFT_SCALE
  );

  let currentDir = new THREE.Vector2(
    -Math.sin(startAngle),
    Math.cos(startAngle)
  ).normalize();

  for (let s = 0; s < MAX_STRIKES; s++) {
    const birthTime = 0.25 + s * STRIKE_INTERVAL;
    let origin;
    let baseDir;

    if (s === 0 || spawnCandidates.length === 0) {
      origin = firstOrigin.clone();
      baseDir = currentDir.clone();
    } else {
      const recentStart = Math.max(0, spawnCandidates.length - 48);
      const pickIndex =
        recentStart + Math.floor(Math.pow(rng(), 0.75) * (spawnCandidates.length - recentStart));
      const picked = spawnCandidates[pickIndex];
      origin = picked.pos.clone();

      const radial = new THREE.Vector2(origin.x, origin.y);
      const rLen = radial.length();
      if (rLen > 0.001) {
        const tangent = new THREE.Vector2(-radial.y / rLen, radial.x / rLen);
        baseDir = picked.dir
          .clone()
          .multiplyScalar(0.35)
          .addScaledVector(tangent, 0.65)
          .normalize();
      } else {
        baseDir = picked.dir.clone();
      }
    }

    const segments = [];
    const sparkNodes = [];
    const strikeNodesForNextSpawn = [];

    function growBranch(startPos, startDir, numSteps, depth, widthScale) {
      let pos = startPos.clone();
      let dir = startDir.clone().normalize();
      const stepLen = STEP_LENGTH * Math.pow(0.76, depth);

      for (let i = 0; i < numSteps; i++) {
        const t = i / numSteps;

        const radial = new THREE.Vector2(pos.x, pos.y);
        const rLen = radial.length();
        if (rLen > 0.0001) {
          const tangent = new THREE.Vector2(-radial.y / rLen, radial.x / rLen);
          const inward = radial.clone().divideScalar(-rLen);

          dir.addScaledVector(tangent, VORTEX_SWIRL_STRENGTH * (0.7 + 0.5 * t));
          dir.addScaledVector(inward, VORTEX_INWARD_PULL);
          dir.normalize();
        }

        const jagAngle = (rng() - 0.5) * JAGGEDNESS * (1.15 - 0.3 * t);
        const cosA = Math.cos(jagAngle);
        const sinA = Math.sin(jagAngle);
        const nextDir = new THREE.Vector2(
          dir.x * cosA - dir.y * sinA,
          dir.x * sinA + dir.y * cosA
        ).normalize();

        const zTarget =
          Math.sin(Math.atan2(pos.y, pos.x) * 2.0 + s * 0.45) * Z_DRIFT_SCALE * 0.55 +
          (rng() - 0.5) * 0.06;
        const nextZ = THREE.MathUtils.lerp(pos.z, zTarget, 0.28);

        const nextPos = new THREE.Vector3(
          pos.x + nextDir.x * stepLen,
          pos.y + nextDir.y * stepLen,
          nextZ
        );

        const thickness = widthScale * (1.0 - t * 0.52);
        segments.push({
          a: pos.clone(),
          b: nextPos.clone(),
          thickness,
          depth,
          orderRatio: t,
          phase: rng() * Math.PI * 2,
        });

        if (depth <= 1 && i >= 2 && i <= numSteps - 2) {
          strikeNodesForNextSpawn.push({
            pos: nextPos.clone(),
            dir: nextDir.clone(),
          });
        }

        if (depth < BRANCH_DEPTH && i >= 2 && i < numSteps - 2 && rng() < BRANCH_PROBABILITY) {
          const branchSide = rng() < 0.5 ? 1 : -1;
          const splitAngle = branchSide * (0.32 + rng() * 0.35);
          const bCos = Math.cos(splitAngle);
          const bSin = Math.sin(splitAngle);
          const branchDir = new THREE.Vector2(
            nextDir.x * bCos - nextDir.y * bSin,
            nextDir.x * bSin + nextDir.y * bCos
          ).normalize();

          const subSteps = Math.max(4, Math.floor((numSteps - i) * 0.62));
          growBranch(nextPos, branchDir, subSteps, depth + 1, thickness * 0.68);

          if (rng() < 0.65) {
            sparkNodes.push({
              pos: nextPos.clone(),
              size: 0.7 + rng() * 0.8,
              drift: new THREE.Vector3(
                (rng() - 0.5) * 0.05,
                (rng() - 0.5) * 0.05,
                (rng() - 0.5) * 0.04
              ),
              phase: rng() * Math.PI * 2,
            });
          }
        }

        if (i === numSteps - 1 && rng() < 0.85) {
          sparkNodes.push({
            pos: nextPos.clone(),
            size: 0.85 + rng() * 0.9,
            drift: new THREE.Vector3(
              (rng() - 0.5) * 0.06,
              (rng() - 0.5) * 0.06,
              (rng() - 0.5) * 0.05
            ),
            phase: rng() * Math.PI * 2,
          });
        }

        pos = nextPos;
        dir = nextDir;
      }
    }

    const stepCount = Math.max(9, MAIN_SEGMENTS - Math.floor(s * 0.18));
    growBranch(origin, baseDir, stepCount, 0, 1.0);

    for (let k = 0; k < strikeNodesForNextSpawn.length; k++) {
      spawnCandidates.push(strikeNodesForNextSpawn[k]);
    }

    strikes.push({
      index: s,
      birthTime,
      origin,
      segments,
      sparkNodes,
    });
  }

  return strikes;
}

// ============================================================================
// シェーダー定義
// ============================================================================

const lightningVertexShader = /* glsl */ `
  attribute float aSide;
  attribute float aAlpha;
  attribute float aFlash;
  attribute float aAge;
  attribute float aDepth;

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
    gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
  }
`;

const lightningFragmentShader = /* glsl */ `
  uniform vec3 uColorFlash;
  uniform vec3 uColorCoreAfter;
  uniform vec3 uColorGlowViolet;
  uniform vec3 uColorGlowPearl;

  varying vec2 vUv;
  varying float vAlpha;
  varying float vFlash;
  varying float vAge;
  varying float vDepth;

  void main() {
    float dist = abs(vUv.y);

    float coreWidth = mix(0.11, 0.19, vFlash) * mix(1.0, 0.72, clamp(vAge * 0.12, 0.0, 1.0));
    float core = exp(-pow(dist / max(coreWidth, 0.02), 2.0) * 3.2);

    float halo = exp(-dist * dist * 4.2) * (1.0 - smoothstep(0.65, 1.0, dist));

    vec3 afterGlowColor = mix(uColorGlowViolet, uColorGlowPearl, clamp(vAge * 0.14 + vDepth * 0.25, 0.0, 1.0));
    vec3 glowColor = mix(afterGlowColor, uColorFlash, vFlash * 0.82);
    vec3 coreColor = mix(uColorCoreAfter, uColorFlash, clamp(vFlash * 1.15 + (1.0 - clamp(vAge * 0.6, 0.0, 1.0)) * 0.35, 0.0, 1.0));

    vec3 finalColor = mix(glowColor, coreColor, clamp(core * 1.1, 0.0, 1.0));

    float haloOpacity = halo * mix(0.26, 0.55, vFlash);
    float coreOpacity = core * mix(0.58, 0.98, vFlash);
    float alpha = (haloOpacity + coreOpacity) * vAlpha;

    if (alpha < 0.003) discard;
    gl_FragColor = vec4(finalColor, clamp(alpha, 0.0, 1.0));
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
    float falloff = pow(1.0 - r, 2.6);
    float alpha = falloff * uIntensity;
    gl_FragColor = vec4(uColor, alpha);
  }
`;

const sparkVertexShader = /* glsl */ `
  attribute float aSize;
  attribute float aAlpha;
  varying float vAlpha;

  void main() {
    vAlpha = aAlpha;
    vec4 mvPosition = modelViewMatrix * vec4(position, 1.0);
    gl_PointSize = aSize * (260.0 / max(0.5, -mvPosition.z));
    gl_Position = projectionMatrix * mvPosition;
  }
`;

const sparkFragmentShader = /* glsl */ `
  uniform vec3 uColorCore;
  uniform vec3 uColorHalo;
  varying float vAlpha;

  void main() {
    vec2 p = gl_PointCoord * 2.0 - 1.0;
    float r = length(p);
    if (r > 1.0) discard;
    float core = exp(-r * r * 9.0);
    float halo = pow(1.0 - r, 2.2) * 0.45;
    vec3 col = mix(uColorHalo, uColorCore, core);
    float alpha = (core + halo) * vAlpha;
    if (alpha < 0.004) discard;
    gl_FragColor = vec4(col, alpha);
  }
`;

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
  camera.position.set(0, 0, 3.6);
  camera.lookAt(0, 0, 0);

  const vortexGroup = new THREE.Group();
  scene.add(vortexGroup);

  const MAX_SEGMENTS = 2600;
  const verticesPerSeg = 4;
  const indicesPerSeg = 6;

  const positions = new Float32Array(MAX_SEGMENTS * verticesPerSeg * 3);
  const uvs = new Float32Array(MAX_SEGMENTS * verticesPerSeg * 2);
  const sides = new Float32Array(MAX_SEGMENTS * verticesPerSeg);
  const alphas = new Float32Array(MAX_SEGMENTS * verticesPerSeg);
  const flashes = new Float32Array(MAX_SEGMENTS * verticesPerSeg);
  const ages = new Float32Array(MAX_SEGMENTS * verticesPerSeg);
  const depths = new Float32Array(MAX_SEGMENTS * verticesPerSeg);
  const indices = new Uint16Array(MAX_SEGMENTS * indicesPerSeg);

  for (let i = 0; i < MAX_SEGMENTS; i++) {
    const vBase = i * 4;
    const iBase = i * 6;
    indices[iBase + 0] = vBase + 0;
    indices[iBase + 1] = vBase + 1;
    indices[iBase + 2] = vBase + 2;
    indices[iBase + 3] = vBase + 2;
    indices[iBase + 4] = vBase + 1;
    indices[iBase + 5] = vBase + 3;

    uvs[vBase * 2 + 0] = 0;
    uvs[vBase * 2 + 1] = 0;
    uvs[vBase * 2 + 2] = 0;
    uvs[vBase * 2 + 3] = 1;
    uvs[vBase * 2 + 4] = 1;
    uvs[vBase * 2 + 5] = 0;
    uvs[vBase * 2 + 6] = 1;
    uvs[vBase * 2 + 7] = 1;

    sides[vBase + 0] = -1;
    sides[vBase + 1] = 1;
    sides[vBase + 2] = -1;
    sides[vBase + 3] = 1;
  }

  const lightningGeometry = new THREE.BufferGeometry();
  lightningGeometry.setAttribute("position", new THREE.BufferAttribute(positions, 3));
  lightningGeometry.setAttribute("uv", new THREE.BufferAttribute(uvs, 2));
  lightningGeometry.setAttribute("aSide", new THREE.BufferAttribute(sides, 1));
  lightningGeometry.setAttribute("aAlpha", new THREE.BufferAttribute(alphas, 1));
  lightningGeometry.setAttribute("aFlash", new THREE.BufferAttribute(flashes, 1));
  lightningGeometry.setAttribute("aAge", new THREE.BufferAttribute(ages, 1));
  lightningGeometry.setAttribute("aDepth", new THREE.BufferAttribute(depths, 1));
  lightningGeometry.setIndex(new THREE.BufferAttribute(indices, 1));

  const lightningMaterial = new THREE.ShaderMaterial({
    vertexShader: lightningVertexShader,
    fragmentShader: lightningFragmentShader,
    uniforms: {
      uColorFlash: { value: new THREE.Color(COLOR_CORE_FLASH) },
      uColorCoreAfter: { value: new THREE.Color(COLOR_CORE_AFTER) },
      uColorGlowViolet: { value: new THREE.Color(COLOR_GLOW_VIOLET) },
      uColorGlowPearl: { value: new THREE.Color(COLOR_GLOW_PEARL) },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    side: THREE.DoubleSide,
    blending: THREE.NormalBlending,
  });

  const lightningMesh = new THREE.Mesh(lightningGeometry, lightningMaterial);
  lightningMesh.frustumCulled = false;
  vortexGroup.add(lightningMesh);

  const auraGeometry = new THREE.PlaneGeometry(1.45, 1.45);
  const auraMaterial = new THREE.ShaderMaterial({
    vertexShader: auraVertexShader,
    fragmentShader: auraFragmentShader,
    uniforms: {
      uColor: { value: new THREE.Color(0xeef1ff) },
      uIntensity: { value: 0.0 },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.NormalBlending,
  });
  const auraMesh = new THREE.Mesh(auraGeometry, auraMaterial);
  vortexGroup.add(auraMesh);

  const MAX_SPARKS = 600;
  const sparkPositions = new Float32Array(MAX_SPARKS * 3);
  const sparkSizes = new Float32Array(MAX_SPARKS);
  const sparkAlphas = new Float32Array(MAX_SPARKS);

  const sparkGeometry = new THREE.BufferGeometry();
  sparkGeometry.setAttribute("position", new THREE.BufferAttribute(sparkPositions, 3));
  sparkGeometry.setAttribute("aSize", new THREE.BufferAttribute(sparkSizes, 1));
  sparkGeometry.setAttribute("aAlpha", new THREE.BufferAttribute(sparkAlphas, 1));

  const sparkMaterial = new THREE.ShaderMaterial({
    vertexShader: sparkVertexShader,
    fragmentShader: sparkFragmentShader,
    uniforms: {
      uColorCore: { value: new THREE.Color(COLOR_CORE_FLASH) },
      uColorHalo: { value: new THREE.Color(COLOR_GLOW_VIOLET) },
    },
    transparent: true,
    depthWrite: false,
    depthTest: false,
    blending: THREE.NormalBlending,
  });

  const sparkPoints = new THREE.Points(sparkGeometry, sparkMaterial);
  sparkPoints.frustumCulled = false;
  vortexGroup.add(sparkPoints);

  let cachedCycleIndex = -1;
  let cachedStrikes = [];

  function getCycleData(cycleIndex) {
    if (cycleIndex !== cachedCycleIndex) {
      cachedCycleIndex = cycleIndex;
      const seed = 20260319 + cycleIndex * 7919;
      cachedStrikes = buildLightningCycle(seed);
    }
    return cachedStrikes;
  }

  let lastWidth = 0;
  let lastHeight = 0;
  let lastDpr = 0;

  function syncSize() {
    const dpr = Math.min(window.devicePixelRatio || 1, 2);
    const width = canvas.clientWidth || canvas.width || 800;
    const height = canvas.clientHeight || canvas.height || 600;

    if (width !== lastWidth || height !== lastHeight || dpr !== lastDpr) {
      lastWidth = width;
      lastHeight = height;
      lastDpr = dpr;
      renderer.setPixelRatio(dpr);
      renderer.setSize(width, height, false);
      camera.aspect = width / Math.max(1, height);
      camera.updateProjectionMatrix();
    }
  }

  const tmpA = new THREE.Vector3();
  const tmpB = new THREE.Vector3();
  const tmpDir = new THREE.Vector2();
  const tmpNormal = new THREE.Vector2();

  function draw(elapsedSeconds) {
    syncSize();

    const safeTime = Math.max(0, Number.isFinite(elapsedSeconds) ? elapsedSeconds : 0);
    const cycleIndex = Math.floor(safeTime / CYCLE_DURATION);
    const t = safeTime - cycleIndex * CYCLE_DURATION;

    const strikes = getCycleData(cycleIndex);

    vortexGroup.rotation.z = t * 0.048;
    vortexGroup.rotation.x = Math.sin(t * 0.22) * 0.14;
    vortexGroup.rotation.y = Math.cos(t * 0.18) * 0.16;

    let globalDissolve = 1.0;
    if (t > FADE_OUT_START) {
      const fadeProgress = THREE.MathUtils.clamp(
        (t - FADE_OUT_START) / (CYCLE_DURATION - FADE_OUT_START),
        0,
        1
      );
      globalDissolve = Math.pow(1.0 - fadeProgress, 1.85);
    }

    let segCount = 0;
    let sparkCount = 0;
    let maxAuraIntensity = 0;
    const auraCenter = new THREE.Vector3();

    for (let s = 0; s < strikes.length; s++) {
      const strike = strikes[s];
      const age = t - strike.birthTime;

      if (age < 0) continue;

      const strikeReveal = THREE.MathUtils.clamp(age / 0.028, 0.0, 1.0);
      if (strikeReveal <= 0) continue;

      const flashRaw = Math.max(0, 1.0 - age / FLASH_DURATION);
      const flash = Math.pow(flashRaw, 1.6);

      const afterglowDecay = Math.exp(-age * 0.115);
      const baseAlpha =
        (flash * 0.55 + afterglowDecay * 0.58) * strikeReveal * globalDissolve;

      if (baseAlpha < 0.004) continue;

      if (flash > 0.02) {
        const intensity = flash * 0.22 * globalDissolve;
        if (intensity > maxAuraIntensity) {
          maxAuraIntensity = intensity;
          auraCenter.copy(strike.origin);
        }
      }

      const ageThinning = 1.0 / (1.0 + age * 0.14);
      const swayAmplitude = Math.min(0.014, age * 0.0014);

      const segs = strike.segments;
      for (let i = 0; i < segs.length; i++) {
        if (segCount >= MAX_SEGMENTS) break;
        const seg = segs[i];

        if (seg.orderRatio > strikeReveal * 1.15) continue;

        const swayA = Math.sin(t * 1.45 + seg.phase) * swayAmplitude;
        const swayB = Math.sin(t * 1.45 + seg.phase + 0.6) * swayAmplitude;
        const swayZ = Math.cos(t * 1.1 + seg.phase) * swayAmplitude * 1.4;

        tmpA.set(seg.a.x + swayA, seg.a.y - swayA * 0.7, seg.a.z + swayZ);
        tmpB.set(seg.b.x + swayB, seg.b.y - swayB * 0.7, seg.b.z + swayZ);

        const halfWidth =
          (0.011 + flash * 0.019) * seg.thickness * ageThinning * (0.65 + 0.35 * globalDissolve);

        tmpDir.set(tmpB.x - tmpA.x, tmpB.y - tmpA.y);
        if (tmpDir.lengthSq() < 1e-8) {
          tmpDir.set(1, 0);
        } else {
          tmpDir.normalize();
        }
        tmpNormal.set(-tmpDir.y * halfWidth, tmpDir.x * halfWidth);

        const vBase = segCount * 4;
        const pIdx = vBase * 3;

        positions[pIdx + 0] = tmpA.x + tmpNormal.x;
        positions[pIdx + 1] = tmpA.y + tmpNormal.y;
        positions[pIdx + 2] = tmpA.z;

        positions[pIdx + 3] = tmpA.x - tmpNormal.x;
        positions[pIdx + 4] = tmpA.y - tmpNormal.y;
        positions[pIdx + 5] = tmpA.z;

        positions[pIdx + 6] = tmpB.x + tmpNormal.x;
        positions[pIdx + 7] = tmpB.y + tmpNormal.y;
        positions[pIdx + 8] = tmpB.z;

        positions[pIdx + 9] = tmpB.x - tmpNormal.x;
        positions[pIdx + 10] = tmpB.y - tmpNormal.y;
        positions[pIdx + 11] = tmpB.z;

        const tipFade = 1.0 - seg.orderRatio * 0.28;
        const segAlpha = baseAlpha * tipFade;

        for (let v = 0; v < 4; v++) {
          alphas[vBase + v] = segAlpha;
          flashes[vBase + v] = flash;
          ages[vBase + v] = age;
          depths[vBase + v] = seg.depth;
        }

        segCount++;
      }

      const sparks = strike.sparkNodes;
      for (let k = 0; k < sparks.length; k++) {
        if (sparkCount >= MAX_SPARKS) break;
        const sp = sparks[k];

        const sparkLife = THREE.MathUtils.clamp(1.0 - age / 3.4, 0.0, 1.0);
        if (sparkLife <= 0.01) continue;

        const driftFactor = Math.min(age, 3.5);
        const floatX = Math.sin(t * 1.9 + sp.phase) * 0.008;
        const floatY = Math.cos(t * 1.6 + sp.phase) * 0.008;

        const spIdx = sparkCount * 3;
        sparkPositions[spIdx + 0] = sp.pos.x + sp.drift.x * driftFactor + floatX;
        sparkPositions[spIdx + 1] = sp.pos.y + sp.drift.y * driftFactor + floatY;
        sparkPositions[spIdx + 2] = sp.pos.z + sp.drift.z * driftFactor;

        sparkSizes[sparkCount] = sp.size * (0.7 + flash * 0.75) * sparkLife;
        sparkAlphas[sparkCount] =
          Math.pow(sparkLife, 1.4) * (0.45 + flash * 0.5) * globalDissolve;

        sparkCount++;
      }
    }

    if (maxAuraIntensity > 0.002) {
      auraMesh.visible = true;
      auraMesh.position.lerp(auraCenter, 0.55);
      auraMaterial.uniforms.uIntensity.value = maxAuraIntensity;
    } else {
      auraMesh.visible = false;
      auraMaterial.uniforms.uIntensity.value = 0;
    }

    lightningGeometry.setDrawRange(0, segCount * 6);
    lightningGeometry.attributes.position.needsUpdate = true;
    lightningGeometry.attributes.aAlpha.needsUpdate = true;
    lightningGeometry.attributes.aFlash.needsUpdate = true;
    lightningGeometry.attributes.aAge.needsUpdate = true;
    lightningGeometry.attributes.aDepth.needsUpdate = true;

    sparkGeometry.setDrawRange(0, sparkCount);
    sparkGeometry.attributes.position.needsUpdate = true;
    sparkGeometry.attributes.aSize.needsUpdate = true;
    sparkGeometry.attributes.aAlpha.needsUpdate = true;

    renderer.render(scene, camera);
  }

  return {
    draw,
  };
}