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
    const ageLabel = canvas.parentElement.querySelector('[data-gallery-age]');
    let width = 0;
    let height = 0;
    let shownAge = -1;

    return (seconds) => {
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h || renderer.getContext().isContextLost()) return false;
        if (w !== width || h !== height) {
            width = w;
            height = h;
            const ratio = Math.min(devicePixelRatio || 1, 1.75);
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
        const cycle = seconds % 18;
        const age = timeline.endAge * Math.min(cycle / 15, 1);
        rig.rotation.set(0.22, -0.9 + Math.sin(seconds * 0.37) * 0.42, -0.12, 'YXZ');
        timeline.setAge(age);
        if (shownAge !== Math.floor(age)) {
            shownAge = Math.floor(age);
            ageLabel.textContent = String(shownAge);
        }
        renderer.render(scene, camera);
        return true;
    };
}
