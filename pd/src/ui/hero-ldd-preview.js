import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';
import { createMembraneMesh, createMembraneUniforms } from '../backgrounds/love-membrane-shader.js';

export function createLddPreview(canvas) {
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true });
    const scene = new THREE.Scene();
    const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const uniforms = createMembraneUniforms(THREE, 1, 1, 34);
    uniforms.uVortex.value = 0.55;
    uniforms.uGlass.value = 1;
    scene.add(createMembraneMesh(THREE, uniforms));

    // 読み物と同じ開始位置から、スライダーでは少しゆっくり落ちる。
    const startTime = 548;
    const startFall = -73.60;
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
            // HOME の背景と同時に動くので、描く画素を読み物より少なくする。
            renderer.setPixelRatio(Math.min(1, Math.sqrt(80000 / (w * h))));
            renderer.setSize(w, h, false);
            uniforms.uResolution.value.set(w, h);
            uniforms.uViewCenter.value.set(0.5, 0.52);
        }
        const frame = Math.floor(seconds * 24);
        if (resized || frame !== lastFrame) {
            lastFrame = frame;
            const t = startTime + frame / 24 * 0.72;
            uniforms.uTime.value = t;
            uniforms.uFall.value = startFall + (t - startTime) * 0.25;
            uniforms.uBreath.value = 0.5 - 0.5 * Math.cos(t / 8 * Math.PI * 2);
            uniforms.uYaw.value = -Math.PI / 2 + Math.sin(t * 0.013) * 0.03;
            uniforms.uPitch.value = Math.sin(t * 0.011) * 0.02;
            renderer.render(scene, camera);
        }
        return true;
    };
}
