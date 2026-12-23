// 創造の現状分析フレームワークの一枚（HOME のスライダー）。「創造とは」（cs/）のトップの three.js の場面「意」を、
// 開いて数分後の、横から見える所から動かす。シェーダーは cs と同じものを読み、値は cs/src/scene-presets.js の INTENT_PRESET に合わせる。
// HOME の頭は白い地なので、最後に、黒い地を透明へ、光の線を濃い線へ置き換える（形と、金・青の色みは場面のまま）。
import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';
import { FRAGMENT_SHADER, VERTEX_SHADER } from '../../cs/src/shaders/intent-consciousness.glsl.js';

const START = 7657; // cs の時計（開いた時が 7500）。約 2 分 40 秒後
const LOOP = 480; // カメラが一周する秒数
const CAMERA_DEG = 220;
const PITCH = -Math.atan2(4 + 2.6, 24); // カメラの高さ 4・見る所の高さ -2.6・距離 24
const ZOOM = 1.4; // 図の欄は cs の画面より低いので、寄せて見せる
const PARAMS = {
    uFar: 12, uDetail: 0.0045, uMaxSteps: 52,
    uCsFlowSpeed: 0.21, uCsFreqLow: 2.5, uCsFreqHigh: 1, uCsThicknessLow: 0.095, uCsThicknessHigh: 0.17,
    uCsEnvelopeRadius: 2.44, uCsDensityGain: 0.2, uCsStepNear: 0.084, uCsStepFar: 0.215,
    uCsGateTint: 0.88, uCsVignette: 0.01, uCsMouseParallax: 0, uCsLightBoost: 1.55, uCsPreGamma: 2.04, uCsExposure: 2.45,
    uCsCoolR: 0.12, uCsCoolG: 0.2, uCsCoolB: 0.68, uCsWarmR: 1, uCsWarmG: 0.96, uCsWarmB: 0.96,
    uCsGateR: 1.3, uCsGateG: 0.9, uCsGateB: 0.2,
    uLoopEnabled: 0, uLoopSin: 0, uLoopCos: 1, uLoopAnchorSec: 0, uLoopDriftSec: 0,
    uTime: START, uBreath: 0.5, uCamYaw: 0, uCamPitch: PITCH,
};
const LIGHT_FRAGMENT_SHADER = `${FRAGMENT_SHADER.replace('void main()', 'void drawScene()')}
void main() {
    drawScene();
    vec3 v = gl_FragColor.rgb * gl_FragColor.a;
    float hi = max(v.r, max(v.g, v.b));
    float lo = min(v.r, min(v.g, v.b));
    float tint = hi > 0.0 ? min(1.0, (hi - lo) / hi * 2.2) : 0.0;
    vec3 color = mix(vec3(0.059, 0.09, 0.165), v / max(hi, 0.0001) * 0.59, tint);
    // 0.78 は、上に重なる問いの字が読める濃さ
    gl_FragColor = vec4(color, pow(min(1.0, hi / 0.843), 0.8) * 0.78);
}
`;

export function createCreationPreview(canvas) {
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true });
    const scene = new THREE.Scene();
    const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const uniforms = Object.fromEntries(Object.entries(PARAMS).map(([name, value]) => [name, { value }]));
    uniforms.uResolution = { value: new THREE.Vector2(1, 1) };
    const plane = new THREE.PlaneGeometry(2, 2);
    const uv = plane.attributes.uv;
    for (let i = 0; i < uv.count; i += 1) uv.setXY(i, 0.5 + (uv.getX(i) - 0.5) / ZOOM, 0.5 + (uv.getY(i) - 0.5) / ZOOM);
    scene.add(new THREE.Mesh(plane, new THREE.ShaderMaterial({
        uniforms, vertexShader: VERTEX_SHADER, fragmentShader: LIGHT_FRAGMENT_SHADER,
        transparent: true, depthWrite: false, depthTest: false,
    })));
    let width = 0;
    let height = 0;
    let lastFrame = -1;

    // 描画の時間はギャラリーが管理する。別のアニメーションループは作らない。
    return (seconds) => {
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h || renderer.getContext().isContextLost()) return false;
        const resized = w !== width || h !== height;
        if (resized) {
            width = w;
            height = h;
            // HOME の背景と同時に動くので、描く画素の数に上限を置く。
            renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, Math.sqrt(320000 / (w * h))));
            renderer.setSize(w, h, false);
            uniforms.uResolution.value.set(w, h);
        }
        const frame = Math.floor(seconds * 24);
        if (resized || frame !== lastFrame) {
            lastFrame = frame;
            const t = START + frame / 24;
            uniforms.uTime.value = t;
            uniforms.uCamYaw.value = THREE.MathUtils.degToRad(CAMERA_DEG) + (t % LOOP) / LOOP * Math.PI * 2;
            uniforms.uBreath.value = 0.5 - 0.5 * Math.cos(t / 8 * Math.PI * 2);
            renderer.render(scene, camera);
        }
        return true;
    };
}
