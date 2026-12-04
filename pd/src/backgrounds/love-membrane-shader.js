// LDD の背景と HOME のプレビューが共有する、膜の渦の描画。
const VERTEX_SHADER = /* glsl */ `
varying vec2 vUv;
void main() {
    vUv = uv;
    gl_Position = vec4(position.xy, 0.0, 1.0);
}
`;

const FRAGMENT_SHADER = /* glsl */ `
precision highp float;

varying vec2 vUv;

uniform float uTime;
uniform float uBreath;
uniform vec2 uResolution;
uniform vec2 uViewCenter;
uniform float uMaxSteps;
uniform float uYaw;
uniform float uPitch;
uniform float uVortex;
uniform float uSplit;
uniform float uShell;
uniform float uJitter;
uniform float uDist;
uniform float uMembraneGain;
uniform float uFall;
uniform float uLens;
uniform float uDim; // 1 がふつう。長く動かしたあと始めに戻すとき、いったん 0 へ
uniform float uGlass; // HOME の白いすりガラスの上では、光を淡い膜の線に置き換える
uniform vec3 uCool;
uniform vec3 uWarm;
uniform vec3 uGate;
uniform vec3 uGold;
uniform vec3 uSilver;

const float FAR = 12.0;
const float FREQ_LOW = 2.5;
const float FREQ_HIGH = 1.0;
const float THICK_LOW = 0.085;
const float THICK_HIGH = 0.15;
const float ENVELOPE = 2.44;
const float DENSITY_GAIN = 0.2;
const float STEP_NEAR = 0.084;
const float STEP_FAR = 0.215;
const float GATE_TINT = 0.88;
const float LIGHT_BOOST = 1.55;
const float PRE_GAMMA = 2.04;
const float EXPOSURE = 2.45;

// 画素ごとの最初の一歩のずらし（cs と同じ形。WebGL の highp で使う）
float hash21(vec2 p) {
    return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453);
}

mat2 rot2(float a) {
    float s = sin(a);
    float c = cos(a);
    return mat2(c, -s, s, c);
}

float gyroid(vec3 p) {
    return dot(sin(p), cos(p.yzx));
}

// 二枚の膜の濃さ（x：g = +c の膜、y：g = −c の膜）と、軸のまわりの柔らかい層（z）
vec3 getDensity(vec3 p, float progress, float breath, float timeSec) {
    vec3 q = p;
    // 落ちていく：膜の場そのものを、カメラへ向けて uFall だけ送る（カメラが軸に沿って奥へ進むのと同じ）。
    // 色と周波数（progress）はカメラに対して決まったままなので、奥の金の光にはいつまでも届かない
    // 回転のあとに足す（cs の流れと同じ位置。回転の前に足すと、大きな値が横へ混ざって形が崩れる）
    float X = p.x + uFall;
    // 軸（x）の周りの渦。軸に近いほど強くねじれる（見えない源）
    float rad2 = dot(p.yz, p.yz);
    q.yz *= rot2(X * 0.3 + timeSec * 0.1 + uVortex / (0.45 + rad2));
    // cs と同じ、奥行きでのねじれと軸のうねり（cs の流れ FLOW は、落ちる動き uFall に置き換えた）
    q.xy *= rot2(p.z * 0.24 + timeSec * 0.12);
    q.x += uFall;
    vec2 axisCurve = vec2(
        0.24 * sin(X * 0.66 + timeSec * 0.31),
        0.18 * cos(X * 0.53 - timeSec * 0.28)
    );
    q.yz -= axisCurve;

    float frequency = mix(FREQ_LOW, FREQ_HIGH, progress);
    float g0 = gyroid(q * frequency);
    float g1 = gyroid((q + vec3(1.2, -0.8, 0.5)) * (frequency * 1.35));
    float field = g0 * 0.74 + g1 * 0.26;

    float thickness = mix(THICK_LOW, THICK_HIGH, progress) * (1.0 + breath * 0.38);
    float c = uSplit;
    float a = 1.0 - smoothstep(0.0, thickness, abs(field - c));
    float b = 1.0 - smoothstep(0.0, thickness, abs(field + c));
    // cs の shell：軸のまわりの柔らかい層。歩幅の縞で、細い同心の輪の束になる
    float radial = length(q.yz);
    float shell = exp(-3.6 * radial * radial) * (0.22 + 0.46 * progress) * uShell;
    return vec3(a, b, shell);
}

void main() {
    vec2 uv = (vUv - uViewCenter) * 2.0;
    float aspect = max(uResolution.x / max(uResolution.y, 1.0), 0.0001);
    uv.x *= aspect;

    float breath = clamp(uBreath, 0.0, 1.0);

    vec3 ro = vec3(0.0, 0.0, uDist);
    vec3 rd = normalize(vec3(uv, -1.8));
    rd.xz = rot2(uYaw) * rd.xz;
    rd.yz = rot2(uPitch) * rd.yz;
    ro.xz = rot2(uYaw) * ro.xz;
    ro.yz = rot2(uPitch) * ro.yz;
    rd = normalize(rd);

    vec3 col = vec3(0.0);
    float transmittance = 1.0;
    float timeSec = uTime;
    float t = hash21(gl_FragCoord.xy + vec2(mod(timeSec * 17.0, 1000.0), mod(timeSec * 11.0, 1000.0))) * uJitter;

    vec3 p = ro + rd * t;
    for (int i = 0; i < 64; i++) {
        if (float(i) >= uMaxSteps) break;

        float progress = smoothstep(-2.5, 2.5, p.x);
        float radial = length(p.yz);

        float envelope = smoothstep(ENVELOPE, 0.08, radial);
        envelope *= smoothstep(-3.0, -1.75, p.x);
        envelope *= 1.0 - smoothstep(4.35, 5.75, p.x);

        if (envelope > 0.0005) {
            vec3 dens = getDensity(p, progress, breath, timeSec) * envelope;
            // 膜が二枚になったぶん、一枚あたりを cs（0.82）より薄くして、線のくっきりさを保つ
            float sum = (dens.x + dens.y) * uMembraneGain + dens.z * 0.18;
            if (sum > 0.0004) {
                vec3 tint = mix(uCool, uWarm, pow(progress, 1.05));
                float gate = max(1.0 - abs(progress - 0.5) * 2.0, 0.0);
                tint += uGate * gate * gate * GATE_TINT;
                // 二枚の膜の色の寄せ（金と白銀）
                vec3 memb = (uGold * dens.x + uSilver * dens.y + vec3(dens.z)) / max(dens.x + dens.y + dens.z, 1e-4);
                tint *= memb;

                float breathLight = 0.86 + 0.3 * breath;
                float weight = sum * breathLight * DENSITY_GAIN * LIGHT_BOOST;
                float stepAlpha = clamp(weight, 0.0, 0.34);

                col += tint * stepAlpha * transmittance;
                transmittance *= (1.0 - stepAlpha);
                if (transmittance < 0.024) break;
            }
        }

        float stepLen = mix(STEP_NEAR, STEP_FAR, 1.0 - envelope);
        // 質量による歪み：光の道を、一歩ごとに軸へ向けて曲げる（軸に近いほど強く）。
        // 重力レンズのように、奥の輪が中心へ引き込まれて詰まって見える
        vec2 toAxis = p.yz;
        float d2 = dot(toAxis, toAxis) + 0.2;
        rd.yz -= toAxis / d2 * (uLens * stepLen);
        rd = normalize(rd);
        p += rd * stepLen;
        t += stepLen;
        if (t > FAR) break;
    }

    float alpha = 1.0 - transmittance;
    alpha = smoothstep(0.0, 0.85, alpha);
    if (alpha < 0.01) discard;

    col = pow(max(col, vec3(0.0)), vec3(PRE_GAMMA));
    col = 1.0 - exp(-col * EXPOSURE);
    float vignette = 1.0 - dot(uv, uv) * 0.01;
    col *= vignette;
    alpha *= vignette;

    alpha *= uDim;
    if (uGlass > 0.5) {
        float lightness = dot(col, vec3(0.2126, 0.7152, 0.0722));
        float warmth = smoothstep(0.015, 0.24, col.r - col.b);
        col = mix(vec3(0.72, 0.54, 0.60), vec3(0.64, 0.62, 0.61), warmth);
        alpha *= 0.60 * smoothstep(0.025, 0.48, lightness);
    }
    if (alpha < 0.012) discard;
    gl_FragColor = vec4(col, min(alpha, 0.96));
}
`;

export function createMembraneUniforms(THREE, width, height, maxSteps) {
    return {
        uTime: { value: 0 },
        uBreath: { value: 0.5 },
        uResolution: { value: new THREE.Vector2(width, height) },
        uViewCenter: { value: new THREE.Vector2(0.5, 0.5) },
        uMaxSteps: { value: maxSteps },
        uYaw: { value: 0 },
        uPitch: { value: 0 },
        uVortex: { value: 1.2 },
        uSplit: { value: 0.42 },
        uShell: { value: 1.0 },
        uJitter: { value: 0.0 },
        uDist: { value: 2.7 },
        uMembraneGain: { value: 0.55 },
        uFall: { value: 0 },
        uLens: { value: 0.1 },
        uDim: { value: 1 },
        uGlass: { value: 0 },
        // cs の色（冷たい青 → 暖かい白、真ん中に金の門）を、tokens の navy・gold・coral の側へ少し寄せた
        uCool: { value: new THREE.Vector3(0.2, 0.24, 0.46) },
        uWarm: { value: new THREE.Vector3(1.0, 0.96, 0.95) },
        uGate: { value: new THREE.Vector3(1.3, 0.82, 0.32) },
        // 二枚の膜の寄せ（1 を中心に、少しだけ）
        uGold: { value: new THREE.Vector3(1.08, 0.98, 0.86) },
        uSilver: { value: new THREE.Vector3(0.9, 0.97, 1.1) },
    };
}

export function createMembraneMesh(THREE, uniforms) {
    const material = new THREE.ShaderMaterial({
        uniforms,
        vertexShader: VERTEX_SHADER,
        fragmentShader: FRAGMENT_SHADER,
        transparent: true,
        depthWrite: false,
        depthTest: false,
    });
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(2, 2), material);
    mesh.frustumCulled = false;
    return mesh;
}
