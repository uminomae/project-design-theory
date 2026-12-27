// HOME の図「同じ言葉が、人によって…」。静止画と同じ形を、輪の中心を貫く点線（円筒の中心）を軸に回す。
// 始まりは静止画と同じ絵。向きは、段階が進む向き（下の出発点から左を通って上へ）にそろえる。字は回さず、位置だけを運ぶ。
import * as THREE from '../../ks/vendor/three@0.183.0/build/three.module.js';
import { STAGES } from './hero-stage-words-data.mjs';
import { createFigure, cam, W, H } from './hero-stage-words-figure.mjs';

const TURN = 16; // 一回りの秒数
const EASE = 1; // 動き出しをなだらかにする秒数
const FONT = 13;
const FONT_FAMILY = "'Noto Sans JP', 'Hiragino Sans', sans-serif";
const TEXT_SCALE = 4; // 字の絵を、枠の単位の何倍で描いておくか

// WebGL の線は太さを変えられないので、画面の上で太さを持つ細い四角にし、縁をぼかす。
const LINE_VERTEX = `
attribute vec3 other;
attribute vec4 tint;
attribute vec3 edge; // x: 線のどちら側か、y: 太さ、z: 線の始めの端なら 1・終わりの端なら -1
uniform vec2 uSize;
uniform float uUnit;
varying vec4 vTint;
varying float vAcross;
varying float vHalf;
void main() {
    vec4 a = projectionMatrix * modelViewMatrix * vec4(position, 1.0);
    vec4 b = projectionMatrix * modelViewMatrix * vec4(other, 1.0);
    vec2 d = (b.xy / b.w - a.xy / a.w) * uSize * edge.z;
    float len = length(d);
    vec2 n = len > 0.0001 ? vec2(-d.y, d.x) / len : vec2(0.0);
    vHalf = edge.y * uUnit * 0.5;
    vAcross = edge.x * (vHalf + 1.0);
    a.xy += n * vAcross * 2.0 / uSize * a.w;
    vTint = tint;
    gl_Position = a;
}`;
const LINE_FRAGMENT = `
varying vec4 vTint;
varying float vAcross;
varying float vHalf;
void main() {
    float d = abs(vAcross);
    float cover = clamp(vHalf + 0.5 - d, 0.0, 1.0) - clamp(0.5 - d - vHalf, 0.0, 1.0);
    gl_FragColor = vec4(vTint.rgb, vTint.a * max(cover, 0.0));
}`;

const rgb = css => [1, 3, 5].map(i => parseInt(css.slice(i, i + 2), 16) / 255);

function createLines(lines, ink, gold, material) {
    const position = [], other = [], tint = [], edge = [], index = [];
    const segment = (a, b, line) => {
        const base = position.length / 3;
        const color = [...(line.gold ? gold : ink), line.a];
        for (const [p, q, side, way] of [[a, b, 1, 1], [a, b, -1, 1], [b, a, 1, -1], [b, a, -1, -1]]) {
            position.push(...p);
            other.push(...q);
            tint.push(...color);
            edge.push(side, line.w, way);
        }
        index.push(base, base + 1, base + 2, base + 2, base + 1, base + 3);
    };
    for (const line of lines) {
        if (line.dash) {
            const [a, b] = line.pts;
            const n = 97;
            const at = t => a.map((v, i) => v + (b[i] - v) * t);
            for (let i = 0; i < n; i += 1) segment(at(i / n), at((i + 4 / 7) / n), line);
        } else {
            for (let i = 1; i < line.pts.length; i += 1) segment(line.pts[i - 1], line.pts[i], line);
        }
    }
    const geometry = new THREE.BufferGeometry();
    geometry.setAttribute('position', new THREE.Float32BufferAttribute(position, 3));
    geometry.setAttribute('other', new THREE.Float32BufferAttribute(other, 3));
    geometry.setAttribute('tint', new THREE.Float32BufferAttribute(tint, 4));
    geometry.setAttribute('edge', new THREE.Float32BufferAttribute(edge, 3));
    geometry.setIndex(index);
    const mesh = new THREE.Mesh(geometry, material);
    mesh.frustumCulled = false;
    return mesh;
}

function createLabel({ text, pos, a, end }, ink) {
    const canvas = document.createElement('canvas');
    const ctx = canvas.getContext('2d');
    const font = `${FONT * TEXT_SCALE}px ${FONT_FAMILY}`;
    ctx.font = font;
    const width = Math.ceil(ctx.measureText(text).width);
    const height = Math.ceil(FONT * TEXT_SCALE * 1.5);
    canvas.width = width;
    canvas.height = height;
    ctx.font = font;
    ctx.fillStyle = ink;
    ctx.fillText(text, 0, height * 0.72);
    const map = new THREE.CanvasTexture(canvas);
    map.colorSpace = THREE.SRGBColorSpace;
    const sprite = new THREE.Sprite(new THREE.SpriteMaterial({ map, opacity: a, transparent: true, depthTest: false }));
    sprite.position.set(...pos);
    sprite.center.set(end ? 1 : 0, 0.28);
    sprite.frustumCulled = false;
    sprite.renderOrder = 1;
    sprite.userData = { width: width / TEXT_SCALE, height: height / TEXT_SCALE };
    return sprite;
}

export function createStageWordsPreview(canvas) {
    const palette = getComputedStyle(canvas);
    const color = (name, fallback) => {
        const value = palette.getPropertyValue(name).trim();
        return /^#[0-9a-f]{6}$/i.test(value) ? value : fallback;
    };
    const ink = color('--ink', '#0f172a');
    const gold = color('--gold', '#8a7040');

    const renderer = new THREE.WebGLRenderer({ canvas, antialias: false, alpha: true });
    const scene = new THREE.Scene();
    const camera = new THREE.PerspectiveCamera();
    const { lines, labels, view } = createFigure(STAGES);
    const uniforms = { uSize: { value: new THREE.Vector2(1, 1) }, uUnit: { value: 1 } };
    const material = new THREE.ShaderMaterial({
        uniforms, vertexShader: LINE_VERTEX, fragmentShader: LINE_FRAGMENT,
        transparent: true, depthWrite: false, depthTest: false, side: THREE.DoubleSide,
    });

    // 静止画の写し方（yaw → pitch → 距離）を、輪の側の置き方に写す。z の回りが円筒の軸。
    const cylinder = new THREE.Group();
    cylinder.position.set(0, 0, -cam.dist);
    const rings = new THREE.Group();
    rings.position.set(-cam.target[0], -cam.target[1], -cam.target[2]);
    rings.add(createLines(lines, rgb(ink), rgb(gold), material));
    const sprites = labels.map(label => createLabel(label, ink));
    rings.add(...sprites);
    cylinder.add(rings);
    scene.add(cylinder);

    // 左右の語は、反対側へ回ったときも輪にかからないよう、字の端を寄せ替える
    const [self, others] = sprites.slice(-2);
    const point = new THREE.Vector3();
    let width = 0;
    let height = 0;
    let lastFrame = -1;

    function resize(w, h) {
        width = w;
        height = h;
        renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
        renderer.setSize(w, h, false);
        renderer.getDrawingBufferSize(uniforms.uSize.value);
        const unit = Math.min(w / W, h / H); // 静止画の object-fit: contain と同じ
        uniforms.uUnit.value = unit * renderer.getPixelRatio();
        const sx = 2 * unit / w, sy = 2 * unit / h;
        const near = 100, far = 4000;
        camera.projectionMatrix.set(
            view.focal * sx, 0, -view.dx * sx, 0,
            0, view.focal * sy, -view.dy * sy, 0,
            0, 0, -(far + near) / (far - near), -2 * far * near / (far - near),
            0, 0, -1, 0,
        );
        camera.projectionMatrixInverse.copy(camera.projectionMatrix).invert();
    }

    // 描画の時間はギャラリーが管理する。別のアニメーションループは作らない。
    return (seconds) => {
        const w = canvas.clientWidth;
        const h = canvas.clientHeight;
        if (!w || !h || renderer.getContext().isContextLost()) return false;
        const resized = w !== width || h !== height;
        if (resized) resize(w, h);
        const frame = Math.floor(seconds * 60);
        if (resized || frame !== lastFrame) {
            lastFrame = frame;
            const moved = seconds < EASE ? seconds * seconds / (2 * EASE) : seconds - EASE / 2;
            const spin = -moved / TURN * Math.PI * 2;
            cylinder.rotation.set(cam.pitch, cam.yaw, spin, 'XYZ');
            cylinder.updateMatrixWorld(true);
            self.center.x = (1 + Math.cos(spin)) / 2;
            others.center.x = (1 - Math.cos(spin)) / 2;
            for (const sprite of sprites) {
                // 字の大きさは、奥でも手前でも静止画と同じにそろえる
                const scale = -sprite.getWorldPosition(point).z / view.focal;
                sprite.scale.set(sprite.userData.width * scale, sprite.userData.height * scale, 1);
            }
            renderer.render(scene, camera);
        }
        return true;
    };
}
