import * as THREE from 'three';
import { breathConfig, intentConsciousnessParams, intentMotionParams, sceneParams } from './config.js';
import { CAMERA_FOV, CAMERA_NEAR, CAMERA_FAR, CAMERA_LOOK_AT_Z } from './constants.js';
import {
    computeIntentRuntimeTimeline,
    resolveIntentLoopAnchorSec,
    resolveIntentLoopDriftSec,
} from './intent-timeline.js';
import { FRAGMENT_SHADER, VERTEX_SHADER } from './shaders/intent-consciousness.glsl.js';

const INTENT_SHORT_EDGE_BREAKPOINT = 900;

let _scene;
let _camera;
let _renderer;
let _mesh;
let _material;
let _lastPixelRatio = null;

const _forward = new THREE.Vector3();
const _position = new THREE.Vector3();
const _cameraEuler = new THREE.Euler(0, 0, 0, 'YXZ');

function clamp01(value) {
    return Math.min(1.0, Math.max(0.0, value));
}

function finiteOr(value, fallback) {
    return Number.isFinite(value) ? value : fallback;
}

function clamp(value, min, max) {
    return Math.min(max, Math.max(min, value));
}

function detectStepLimit() {
    const mobileSteps = Math.max(8, Math.round(finiteOr(intentConsciousnessParams.maxStepsMobile, 34)));
    const desktopSteps = Math.max(8, Math.round(finiteOr(intentConsciousnessParams.maxStepsDesktop, 52)));
    const shortEdge = Math.min(window.innerWidth || 0, window.innerHeight || 0);
    return shortEdge > 0 && shortEdge < INTENT_SHORT_EDGE_BREAKPOINT ? mobileSteps : desktopSteps;
}

function resolveRenderPixelRatio() {
    const deviceRatio = finiteOr(window.devicePixelRatio, 1.0);
    const ratioCap = clamp(finiteOr(intentConsciousnessParams.renderPixelRatioCap, 1.4), 0.5, 2.0);
    const scale = clamp(finiteOr(intentConsciousnessParams.renderScale, 0.9), 0.5, 1.0);
    return Math.max(0.5, Math.min(deviceRatio, ratioCap) * scale);
}

function syncRendererQuality() {
    if (!_renderer) return;
    const nextPixelRatio = resolveRenderPixelRatio();
    if (_lastPixelRatio !== null && Math.abs(nextPixelRatio - _lastPixelRatio) < 0.001) return;
    _renderer.setPixelRatio(nextPixelRatio);
    _renderer.setSize(window.innerWidth, window.innerHeight);
    _lastPixelRatio = nextPixelRatio;
}

function syncConsciousnessUniforms(uniforms) {
    uniforms.uFar.value = Math.max(0.5, finiteOr(intentConsciousnessParams.far, 12.0));
    uniforms.uDetail.value = Math.max(0.0001, finiteOr(intentConsciousnessParams.detail, 0.0045));
    uniforms.uCsFlowSpeed.value = finiteOr(intentConsciousnessParams.csFlowSpeed, 0.21);
    uniforms.uCsFreqLow.value = finiteOr(intentConsciousnessParams.csFreqLow, 2.5);
    uniforms.uCsFreqHigh.value = finiteOr(intentConsciousnessParams.csFreqHigh, 1.0);
    uniforms.uCsThicknessLow.value = finiteOr(intentConsciousnessParams.csThicknessLow, 0.095);
    uniforms.uCsThicknessHigh.value = finiteOr(intentConsciousnessParams.csThicknessHigh, 0.17);
    uniforms.uCsEnvelopeRadius.value = finiteOr(intentConsciousnessParams.csEnvelopeRadius, 2.44);
    uniforms.uCsDensityGain.value = finiteOr(intentConsciousnessParams.csDensityGain, 0.2);
    uniforms.uCsStepNear.value = finiteOr(intentConsciousnessParams.csStepNear, 0.084);
    uniforms.uCsStepFar.value = finiteOr(intentConsciousnessParams.csStepFar, 0.215);
    uniforms.uCsGateTint.value = finiteOr(intentConsciousnessParams.csGateTint, 0.88);
    uniforms.uCsVignette.value = finiteOr(intentConsciousnessParams.csVignette, 0.01);
    uniforms.uCsMouseParallax.value = finiteOr(intentConsciousnessParams.csMouseParallax, 0.0);
    uniforms.uCsLightBoost.value = finiteOr(intentConsciousnessParams.csLightBoost, 1.55);
    uniforms.uCsPreGamma.value = finiteOr(intentConsciousnessParams.csPreGamma, 2.04);
    uniforms.uCsExposure.value = finiteOr(intentConsciousnessParams.csExposure, 2.45);
    uniforms.uCsCoolR.value = finiteOr(intentConsciousnessParams.csCoolR, 0.12);
    uniforms.uCsCoolG.value = finiteOr(intentConsciousnessParams.csCoolG, 0.2);
    uniforms.uCsCoolB.value = finiteOr(intentConsciousnessParams.csCoolB, 0.68);
    uniforms.uCsWarmR.value = finiteOr(intentConsciousnessParams.csWarmR, 1.0);
    uniforms.uCsWarmG.value = finiteOr(intentConsciousnessParams.csWarmG, 0.96);
    uniforms.uCsWarmB.value = finiteOr(intentConsciousnessParams.csWarmB, 0.96);
    uniforms.uCsGateR.value = finiteOr(intentConsciousnessParams.csGateR, 1.3);
    uniforms.uCsGateG.value = finiteOr(intentConsciousnessParams.csGateG, 0.9);
    uniforms.uCsGateB.value = finiteOr(intentConsciousnessParams.csGateB, 0.2);
}

function createConsciousnessMaterial() {
    return new THREE.ShaderMaterial({
        uniforms: {
            uTime: { value: 0.0 },
            uLoopEnabled: { value: 0.0 },
            uLoopSin: { value: 0.0 },
            uLoopCos: { value: 1.0 },
            uLoopAnchorSec: { value: resolveIntentLoopAnchorSec(intentMotionParams) },
            uLoopDriftSec: { value: resolveIntentLoopDriftSec(intentMotionParams) },
            uBreath: { value: 0.5 },
            uResolution: { value: new THREE.Vector2(window.innerWidth, window.innerHeight) },
            uMaxSteps: { value: detectStepLimit() },
            uFar: { value: finiteOr(intentConsciousnessParams.far, 12.0) },
            uDetail: { value: finiteOr(intentConsciousnessParams.detail, 0.0045) },
            uCamYaw: { value: 0.0 },
            uCamPitch: { value: 0.0 },
            uCsFlowSpeed: { value: finiteOr(intentConsciousnessParams.csFlowSpeed, 0.21) },
            uCsFreqLow: { value: finiteOr(intentConsciousnessParams.csFreqLow, 2.5) },
            uCsFreqHigh: { value: finiteOr(intentConsciousnessParams.csFreqHigh, 1.0) },
            uCsThicknessLow: { value: finiteOr(intentConsciousnessParams.csThicknessLow, 0.095) },
            uCsThicknessHigh: { value: finiteOr(intentConsciousnessParams.csThicknessHigh, 0.17) },
            uCsEnvelopeRadius: { value: finiteOr(intentConsciousnessParams.csEnvelopeRadius, 2.44) },
            uCsDensityGain: { value: finiteOr(intentConsciousnessParams.csDensityGain, 0.2) },
            uCsStepNear: { value: finiteOr(intentConsciousnessParams.csStepNear, 0.084) },
            uCsStepFar: { value: finiteOr(intentConsciousnessParams.csStepFar, 0.215) },
            uCsGateTint: { value: finiteOr(intentConsciousnessParams.csGateTint, 0.88) },
            uCsVignette: { value: finiteOr(intentConsciousnessParams.csVignette, 0.01) },
            uCsMouseParallax: { value: finiteOr(intentConsciousnessParams.csMouseParallax, 0.0) },
            uCsLightBoost: { value: finiteOr(intentConsciousnessParams.csLightBoost, 1.55) },
            uCsPreGamma: { value: finiteOr(intentConsciousnessParams.csPreGamma, 2.04) },
            uCsExposure: { value: finiteOr(intentConsciousnessParams.csExposure, 2.45) },
            uCsCoolR: { value: finiteOr(intentConsciousnessParams.csCoolR, 0.12) },
            uCsCoolG: { value: finiteOr(intentConsciousnessParams.csCoolG, 0.2) },
            uCsCoolB: { value: finiteOr(intentConsciousnessParams.csCoolB, 0.68) },
            uCsWarmR: { value: finiteOr(intentConsciousnessParams.csWarmR, 1.0) },
            uCsWarmG: { value: finiteOr(intentConsciousnessParams.csWarmG, 0.96) },
            uCsWarmB: { value: finiteOr(intentConsciousnessParams.csWarmB, 0.96) },
            uCsGateR: { value: finiteOr(intentConsciousnessParams.csGateR, 1.3) },
            uCsGateG: { value: finiteOr(intentConsciousnessParams.csGateG, 0.9) },
            uCsGateB: { value: finiteOr(intentConsciousnessParams.csGateB, 0.2) },
        },
        vertexShader: VERTEX_SHADER,
        fragmentShader: FRAGMENT_SHADER,
        transparent: true,
        depthWrite: false,
        depthTest: false,
        blending: THREE.NormalBlending,
        side: THREE.DoubleSide,
    });
}

export function getCreationLinkTargetMeshes() {
    return [];
}

export function createScene(container) {
    const scene = new THREE.Scene();
    _scene = scene;
    scene.fog = null;
    scene.background = new THREE.Color(0x02050d);

    const aspect = window.innerWidth / window.innerHeight;
    const camera = new THREE.PerspectiveCamera(CAMERA_FOV, aspect, CAMERA_NEAR, CAMERA_FAR);
    camera.position.set(sceneParams.camX, sceneParams.camY, sceneParams.camZ);
    camera.lookAt(0, sceneParams.camTargetY, CAMERA_LOOK_AT_Z);
    _camera = camera;

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true });
    _renderer = renderer;
    renderer.setSize(window.innerWidth, window.innerHeight);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    _lastPixelRatio = null;
    syncRendererQuality();
    container.appendChild(renderer.domElement);

    _material = createConsciousnessMaterial();
    _mesh = new THREE.Mesh(new THREE.PlaneGeometry(1, 1, 1, 1), _material);
    _mesh.renderOrder = 1000;
    _mesh.frustumCulled = false;
    _scene.add(_mesh);

    return { scene, camera, renderer };
}

export function updateScene(time) {
    if (!_mesh || !_camera || !_material) return;
    syncRendererQuality();

    const timeline = computeIntentRuntimeTimeline(time, intentMotionParams);
    const {
        angle,
        loopPeriodSec,
        shaderTimeSec,
        seamlessLoopEnabled,
        loopAnchorSec,
        loopDriftSec,
    } = timeline;
    const breathPeriod = Math.max(0.001, finiteOr(breathConfig.period, 8.0));
    const breathCycles = Math.max(1, Math.round(loopPeriodSec / breathPeriod));
    const breath = clamp01(0.5 + 0.5 * Math.sin(angle * breathCycles - (Math.PI / 2.0)));
    const uniforms = _material.uniforms;
    syncConsciousnessUniforms(uniforms);

    uniforms.uTime.value = shaderTimeSec;
    uniforms.uLoopEnabled.value = seamlessLoopEnabled ? 1.0 : 0.0;
    uniforms.uLoopSin.value = timeline.loopSin;
    uniforms.uLoopCos.value = timeline.loopCos;
    uniforms.uLoopAnchorSec.value = loopAnchorSec;
    uniforms.uLoopDriftSec.value = loopDriftSec;
    uniforms.uBreath.value = breath;
    uniforms.uResolution.value.set(window.innerWidth, window.innerHeight);
    uniforms.uMaxSteps.value = detectStepLimit();

    if (!_camera.isPerspectiveCamera) return;
    _cameraEuler.setFromQuaternion(_camera.quaternion, 'YXZ');
    uniforms.uCamYaw.value = _cameraEuler.y;
    uniforms.uCamPitch.value = _cameraEuler.x;

    const overlayDistance = Math.max(0.25, finiteOr(intentConsciousnessParams.overlayDistance, 6.0));
    const coverageScale = Math.max(0.1, finiteOr(intentConsciousnessParams.coverageScale, 1.06));
    const aspect = Math.max(_camera.aspect || 1.0, 0.0001);
    const fovRad = THREE.MathUtils.degToRad(_camera.fov || CAMERA_FOV);
    const viewportHeight = 2.0 * Math.tan(fovRad * 0.5) * overlayDistance;
    const viewportWidth = viewportHeight * aspect;
    const breathScale = 0.995 + clamp01(breath) * 0.02;

    _forward.set(0, 0, -1).applyQuaternion(_camera.quaternion).normalize();
    _position.copy(_camera.position).addScaledVector(_forward, overlayDistance);

    _mesh.position.copy(_position);
    _mesh.quaternion.copy(_camera.quaternion);
    _mesh.scale.set(
        viewportWidth * coverageScale * breathScale,
        viewportHeight * coverageScale * breathScale,
        1.0
    );
}
