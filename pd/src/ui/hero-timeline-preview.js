import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';
import { createTimeline, DEPTH } from '../self-stage-circle-timeline.js';

export async function loadTimelinePreview() {
    const response = await fetch(new URL('../../reader/self-stage-circle.json', import.meta.url));
    if (!response.ok) throw new Error('Timeline data could not be loaded');
    const { stages, timeline: data } = await response.json();
    return (canvas) => createTimelinePreview(canvas, stages, data);
}

function createTimelinePreview(canvas, stages, data) {
    const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
    const timeline = createTimeline(THREE, 170, 0, 0, stages, data);
    const scene = new THREE.Scene();
    const rig = new THREE.Group();
    const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 1, 3000);
    camera.position.z = 1500;
    timeline.group.position.z = DEPTH / 2;
    rig.add(timeline.group);
    scene.add(rig);

    // Coordinate and age data are the reader's. Only the presentation palette changes.
    const palette = getComputedStyle(canvas);
    const ink = new THREE.Color(palette.getPropertyValue('--navy').trim());
    const gold = new THREE.Color(palette.getPropertyValue('--gold').trim());
    const colors = new Map([[0x6b7672, ink], [0x126a82, ink], [0x43504b, ink], [0x924c37, gold]]);
    const themed = new Set();
    timeline.group.traverse(({ material, isPoints }) => {
        if (!material || themed.has(material)) return;
        themed.add(material);
        if (isPoints) material.uniforms.uInk.value.copy(ink);
        else if (material.color) {
            const color = colors.get(material.color.getHex());
            if (color) material.color.copy(color);
        }
    });
    let width = 0;
    let height = 0;
    let lastFrame = -1;
    // スマートフォン（指で触る画面か、幅 768px 未満）では、描く画素を約 16 万までに抑え、一秒に 30 回だけ描く。
    const coarsePointer = matchMedia('(pointer: coarse)');
    const isSmallScreen = () => coarsePointer.matches || width < 768;

    return (seconds) => {
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h || renderer.getContext().isContextLost()) return false;
        const resized = w !== width || h !== height;
        if (resized) {
            width = w;
            height = h;
            let ratio = Math.min(devicePixelRatio || 1, 1.75);
            if (isSmallScreen()) ratio = Math.min(ratio, Math.sqrt(160000 / (w * h)));
            renderer.setPixelRatio(ratio);
            renderer.setSize(w, h, false);
            timeline.setPixelRatio(ratio);
            const scale = Math.min(w / 850, h / 640);
            camera.left = -w / (2 * scale);
            camera.right = -camera.left;
            camera.top = h / (2 * scale);
            camera.bottom = -camera.top;
            camera.updateProjectionMatrix();
        }
        if (isSmallScreen()) {
            const frame = Math.floor(seconds * 30);
            if (!resized && frame === lastFrame) return true;
            lastFrame = frame;
            seconds = frame / 30;
        }
        const cycle = seconds % 18;
        const age = timeline.endAge * Math.min(cycle / 15, 1);
        rig.rotation.set(0.22, -0.9 + Math.sin(seconds * 0.37) * 0.42, -0.12, 'YXZ');
        timeline.setAge(age);
        renderer.render(scene, camera);
        return true;
    };
}
