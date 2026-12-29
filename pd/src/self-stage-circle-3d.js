import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.183.0/build/three.module.js';
import { createTimeline, stageAtAge, DEPTH } from './self-stage-circle-timeline.js';

/* 元の図は0歳の断面。線は同じ z=0 に置く。 */
// 平面図を手前に置き、筒が −1・−i の側（左下）の奥へ伸び、その側の点群が開いて見える向き（2026-12-06）。
const DEFAULT_PITCH = -.32, DEFAULT_YAW = .48;
// 遠近のあるカメラで、奥の輪ほど小さく見せる。正射影では前後の手がかりが無く、奥行きが逆に読めた（2026-12-06）。
const FOV = 44, TAN = Math.tan(FOV * Math.PI / 360);
const SVG_NS = 'http://www.w3.org/2000/svg';
const TEXT_STYLE = [
  'font-family', 'font-size', 'font-weight', 'font-style',
  'fill', 'stroke', 'stroke-width', 'paint-order',
];

async function layerMesh(layer, viewBox, order, scale) {
  /* 3D の板にも、2D の図と同じ語を写す（2026-12-07・付箋の書き足し）。 */
  const shapes = Array.from(layer.children);
  if (!shapes.length) return null;
  /* 実際に使う範囲だけを写す。余白には太い線と文字の縁取りも入る。 */
  const box = layer.getBBox();
  const pad = 20;
  const left = Math.max(viewBox.x, Math.floor(box.x - pad));
  const top = Math.max(viewBox.y, Math.floor(box.y - pad));
  const right = Math.min(viewBox.x + viewBox.width, Math.ceil(box.x + box.width + pad));
  const bottom = Math.min(viewBox.y + viewBox.height, Math.ceil(box.y + box.height + pad));
  const width = right - left, height = bottom - top;
  if (width <= 0 || height <= 0) return null;

  const copy = layer.cloneNode(true);
  const labels = copy.querySelectorAll('text');
  layer.querySelectorAll('text').forEach((text, i) => {
    const css = getComputedStyle(text);
    TEXT_STYLE.forEach(name => labels[i].style.setProperty(name, css.getPropertyValue(name)));
  });
  const source = document.createElementNS(SVG_NS, 'svg');
  source.setAttribute('viewBox', [left, top, width, height].join(' '));
  source.setAttribute('width', Math.ceil(width * scale));
  source.setAttribute('height', Math.ceil(height * scale));
  source.append(copy);
  const xml = new XMLSerializer().serializeToString(source);
  const url = URL.createObjectURL(new Blob([xml], { type: 'image/svg+xml;charset=utf-8' }));
  const image = new Image();
  try {
    image.src = url;
    await image.decode();
    const pixels = document.createElement('canvas');
    pixels.width = image.naturalWidth;
    pixels.height = image.naturalHeight;
    pixels.getContext('2d').drawImage(image, 0, 0);
    const map = new THREE.CanvasTexture(pixels);
    map.colorSpace = THREE.SRGBColorSpace;
    const mesh = new THREE.Mesh(new THREE.PlaneGeometry(width, height), new THREE.MeshBasicMaterial({
      map, transparent: true, depthWrite: false, depthTest: false, toneMapped: false,
      side: THREE.DoubleSide, forceSinglePass: true,
    }));
    // 正面から見た位置と重なり順を SVG とそろえる。
    mesh.position.set(left + width / 2 - viewBox.x - viewBox.width / 2,
      viewBox.y + viewBox.height / 2 - top - height / 2, 0);
    mesh.renderOrder = order;
    // カメラの距離を測るための、線の上の点と語の四隅（板の透明な隅は測らない）。
    const cx = left + width / 2, cy = top + height / 2;
    mesh.userData.outline = shapes.flatMap(node => {
      if (node.getTotalLength) {
        const length = node.getTotalLength();
        return Array.from({ length: 25 }, (_, i) => node.getPointAtLength(length * i / 24));
      }
      const b = node.getBBox();
      return [{ x: b.x, y: b.y }, { x: b.x + b.width, y: b.y }, { x: b.x, y: b.y + b.height }, { x: b.x + b.width, y: b.y + b.height }];
    }).map(({ x, y }) => new THREE.Vector3(x - cx, cy - y, 0));
    return mesh;
  } finally {
    URL.revokeObjectURL(url);
  }
}

function dispose(mesh) {
  mesh.geometry.dispose();
  mesh.material.map.dispose();
  mesh.material.dispose();
}

export function createView(root, svg, radius, stages, data, selectStage, t = (s) => s) {
  const canvas = root.querySelector('.ssc__3d-canvas');
  const figure = canvas.parentElement;
  const toggleButton = root.querySelector('.ssc__3d-toggle');
  const front = root.querySelector('.ssc__3d-front');
  const status = root.querySelector('.ssc__3d-status');
  const timeControls = root.querySelector('.ssc__time');
  const playButton = root.querySelector('.ssc__time-play');
  const range = root.querySelector('.ssc__time-range');
  const timeValue = root.querySelector('.ssc__time-value');
  const viewBox = svg.viewBox.baseVal;
  const renderer = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: true });
  const camera = new THREE.PerspectiveCamera(FOV, viewBox.width / viewBox.height, 10, 20000);
  const scene = new THREE.Scene();
  const rig = new THREE.Group();
  const model = new THREE.Group();
  model.position.z = DEPTH / 2;
  const layers = new THREE.Group();
  const timeline = createTimeline(THREE, radius, -viewBox.x - viewBox.width / 2, viewBox.y + viewBox.height / 2, stages, data);
  const { endAge } = timeline;
  range.max = endAge;
  model.add(timeline.group, layers);
  rig.add(model);
  scene.add(rig);
  const bounds = new THREE.Box3(), vertex = new THREE.Vector3();
  const fitted = { quaternion: new THREE.Quaternion(), aspect: 0, layers: null, x: 0, y: 0, distance: 0 };
  // 板の四隅と筒の線・点の全部が画面に入る、いちばん近いカメラの距離。
  function fit() {
    rig.updateMatrixWorld(true);
    const points = [];
    for (const mesh of layers.children) {
      for (const point of mesh.userData.outline) points.push(point.clone().applyMatrix4(mesh.matrixWorld));
    }
    timeline.group.traverse(node => {
      const position = node.geometry?.attributes.position;
      if (!position) return;
      for (let i = 0; i < position.count; i++) points.push(vertex.fromBufferAttribute(position, i).applyMatrix4(node.matrixWorld).clone());
    });
    bounds.setFromPoints(points);
    const x = (bounds.max.x + bounds.min.x) / 2, y = (bounds.max.y + bounds.min.y) / 2;
    let distance = 0;
    for (const point of points) {
      distance = Math.max(distance, point.z + Math.abs(point.y - y) / TAN,
        point.z + Math.abs(point.x - x) / (TAN * aspect));
    }
    Object.assign(fitted, { aspect, layers: layers.children[0], x, y, distance: distance * 1.04 });
    fitted.quaternion.copy(rig.quaternion);
  }
  let aspect = viewBox.width / viewBox.height;
  const frontRotation = new THREE.Quaternion();
  const defaultRotation = new THREE.Quaternion().setFromEuler(new THREE.Euler(DEFAULT_PITCH, DEFAULT_YAW, 0, 'YXZ'));
  const turn = new THREE.Quaternion(), axis = new THREE.Vector3();
  rig.quaternion.copy(defaultRotation);
  let open = false, revision = 0, pointer = null;
  let age = endAge, animation = null, previousFrame = null;

  function clearLayers() {
    layers.children.slice().forEach(mesh => { layers.remove(mesh); dispose(mesh); });
  }

  function render() {
    if (canvas.hidden) return;
    const oblique = rig.quaternion.angleTo(frontRotation) > .045;
    timeline.group.visible = oblique;
    let x = 0, y = 0, distance;
    if (oblique) {
      // 円筒と元の図の両方を、スクロールせずに見渡せる距離に引く。向き・幅・板が変わったときだけ測り直す。
      if (!fitted.quaternion.equals(rig.quaternion) || fitted.aspect !== aspect || fitted.layers !== layers.children[0]) fit();
      ({ x, y, distance } = fitted);
    } else {
      // 正面では、元の図と同じ範囲を同じ大きさで見せる。
      distance = DEPTH / 2 + Math.max(viewBox.height / 2, viewBox.width / (2 * aspect)) / TAN;
    }
    camera.aspect = aspect;
    camera.position.set(x, y, distance);
    timeline.setViewDepth(distance);
    camera.updateProjectionMatrix();
    camera.updateMatrixWorld();
    renderer.render(scene, camera);
  }

  const chrome = [root.querySelector('.ssc__bar'), status, root.querySelector('.ssc__stages')];
  function resize() {
    if (canvas.hidden) return;
    const limit = root.classList.contains('is-modal') ?
      Math.max(220, Math.floor(root.clientHeight - chrome.reduce((sum, node) => sum + node.offsetHeight, 0) - 36)) + 'px' : '';
    if (figure.style.getPropertyValue('--ssc-3d-figure-height') !== limit) {
      figure.style.setProperty('--ssc-3d-figure-height', limit);
    }
    const bounds = canvas.getBoundingClientRect();
    if (!bounds.width || !bounds.height) return;
    aspect = bounds.width / bounds.height;
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(bounds.width, bounds.height, false);
    timeline.setPixelRatio(renderer.getPixelRatio());
    render();
  }

  function setAge(value) {
    age = Math.max(0, Math.min(endAge, value));
    const shown = Math.floor(age);
    if (range.value !== String(shown)) range.value = shown;
    if (timeValue.textContent !== shown + t('歳')) {
      timeValue.textContent = shown + t('歳');
      range.setAttribute('aria-valuetext', shown + t('歳'));
    }
    timeline.setAge(age);
    // 段階のボタンと平面図も、その年齢の点群の中心に近い段階にそろえる。
    if (selectStage) selectStage(stageAtAge(data, age));
    render();
  }

  function stop() {
    if (animation !== null) cancelAnimationFrame(animation);
    animation = previousFrame = null;
    playButton.textContent = t('再生');
  }

  function tick(now) {
    if (previousFrame !== null) setAge(age + Math.min(now - previousFrame, 100) * .002);
    previousFrame = now;
    if (age >= endAge) stop();
    else animation = requestAnimationFrame(tick);
  }

  function revealTimeAxis() {
    if (timeline.group.visible) return;
    rig.quaternion.copy(defaultRotation);
    render();
  }

  function play() {
    revealTimeAxis();
    if (age >= endAge) setAge(0);
    playButton.textContent = t('一時停止');
    animation = requestAnimationFrame(tick);
  }
  playButton.addEventListener('click', () => {
    if (animation !== null) { stop(); return; }
    play();
  });
  // 「3Dで見る」を押して開いたときは、時間の再生から始める（動きを減らす設定では始めない。2026-12-06）
  let playOnOpen = false;
  const reduceMotion = matchMedia('(prefers-reduced-motion: reduce)').matches;
  range.addEventListener('input', () => {
    stop();
    revealTimeAxis();
    setAge(Number(range.value));
  });
  setAge(endAge);

  function message(text) {
    status.textContent = text;
    status.hidden = !text;
  }

  function close(error) {
    open = false;
    playOnOpen = false;
    revision++;
    stop();
    clearLayers();
    root.classList.remove('ssc--3d');
    canvas.hidden = true;
    front.hidden = true;
    timeControls.hidden = true;
    toggleButton.disabled = false;
    toggleButton.textContent = t('3Dで見る');
    toggleButton.setAttribute('aria-pressed', 'false');
    message(error ? t('3Dを表示できないため、元の図を表示しています。') : '');
  }

  async function refresh() {
    if (!open) return;
    const request = ++revision;
    // 鮮明さは保ちつつ、図を拡大した場合のテクスチャ量も抑える。
    const scale = 1.5;
    const snapshots = await Promise.allSettled(Array.from(svg.children,
      (layer, i) => layerMesh(layer, viewBox, i, scale)));
    const meshes = snapshots.flatMap(item => item.status === 'fulfilled' && item.value ? [item.value] : []);
    if (revision !== request) {
      meshes.forEach(dispose);
      return;
    }
    if (snapshots.some(item => item.status === 'rejected') || !meshes.length) {
      meshes.forEach(dispose);
      close(true);
      return;
    }
    clearLayers();
    layers.add(...meshes);
    root.classList.add('ssc--3d');
    canvas.hidden = false;
    front.hidden = false;
    timeControls.hidden = false;
    toggleButton.disabled = false;
    toggleButton.textContent = t('2Dに戻す');
    toggleButton.setAttribute('aria-pressed', 'true');
    message(t('ドラッグで裏側まで自由に回転できます。'));
    resize();
    if (playOnOpen) {
      playOnOpen = false;
      if (!reduceMotion && animation === null) play();
    }
  }

  function toggle() {
    if (open) { close(false); return; }
    if (renderer.getContext().isContextLost()) { close(true); return; }
    open = true;
    playOnOpen = true;
    toggleButton.disabled = true;
    message(t('3D表示を準備しています。'));
    // ウェブフォントの寸法が確定してから、現在の段階の図を写す。
    const request = ++revision;
    (document.fonts?.ready || Promise.resolve()).then(() => {
      if (revision === request) refresh();
    });
  }

  function faceFront() { rig.quaternion.copy(frontRotation); render(); }
  function rotate(dx, dy, roll) {
    const distance = roll ? Math.abs(roll) : Math.hypot(dx, dy);
    if (!distance) return;
    if (roll) axis.set(0, 0, Math.sign(roll));
    else axis.set(dy / distance, dx / distance, 0);
    // 画面の軸まわりの回転を積み重ねる。角度を制限しない。
    rig.quaternion.premultiply(turn.setFromAxisAngle(axis, distance)).normalize();
    render();
  }
  front.addEventListener('click', faceFront);
  canvas.addEventListener('pointerdown', event => {
    if (event.button !== 0 || pointer) return;
    pointer = { id: event.pointerId, x: event.clientX, y: event.clientY };
    canvas.setPointerCapture(event.pointerId);
  });
  canvas.addEventListener('pointermove', event => {
    if (pointer?.id !== event.pointerId) return;
    const dx = (event.clientX - pointer.x) * .007, dy = (event.clientY - pointer.y) * .007;
    pointer.x = event.clientX;
    pointer.y = event.clientY;
    rotate(dx, dy, event.shiftKey ? dx : 0);
  });
  ['pointerup', 'pointercancel', 'lostpointercapture'].forEach(type => {
    canvas.addEventListener(type, event => {
      if (pointer?.id === event.pointerId) pointer = null;
    });
  });
  canvas.addEventListener('keydown', event => {
    switch (event.key) {
      case 'ArrowLeft': rotate(-.12, 0, event.shiftKey ? -.12 : 0); break;
      case 'ArrowRight': rotate(.12, 0, event.shiftKey ? .12 : 0); break;
      case 'ArrowUp': rotate(0, -.12, 0); break;
      case 'ArrowDown': rotate(0, .12, 0); break;
      case 'Home': faceFront(); break;
      default: return;
    }
    event.preventDefault();
  });
  canvas.addEventListener('webglcontextlost', () => close(true));
  const observer = new ResizeObserver(resize);
  [root, figure, ...chrome].forEach(node => observer.observe(node));
  return { toggle, refresh, stop };
}
