// Love駆動開発の背景（`?bg=membrane`）。創造とはの背景（cs/src/scene-intent.js・`cs/?graphic=i`）の作り方を移したもの。
//
// 作り方は cs と同じ：線も粒も置かない。画面いっぱいの板一枚のシェーダーで、画素ごとに奥へ光線を進め、
// 空間に置いた数式の薄い膜に当たったところだけを光らせ、手前から半透明に積む（体積のレイマーチ）。
// 歩幅がほぼ一定なので、膜の断面が細い弧になって何重にも並び、光る繊細な線の束に見える。
// 最初の一歩を画素ごとにずらすと線がざらつくので、ずらさない（uJitter = 0。cs も時刻の値が大きく、ずらしがほぼ効いていない）。
// 色の積み方・2.04 乗・1 − exp(−2.45·色)・呼吸・歩数・膜の周波数と流れは cs の値をそのまま使う。
//
// cs から変えたところ（Love駆動開発のため）：
//   ① 膜を二枚にした。ジャイロイド g = sin x·cos y + sin y·cos z + sin z·cos x の、g = +c と g = −c の二つの面。
//      二枚は決して交わらず、触れず、互いに絡み合ったまま空間を分けている（二重ジャイロイド）。「二つで一つ」。
//      一枚は金へ、もう一枚は白銀へ寄せた色。
//   ② 渦のねじれを、軸に近いほど強くした（回す角度に 1/(a + r²) を足す）。軸そのもの（源）は描かず、
//      周りの膜の巻き方だけが、そこに何かがあることを示す。「見えない源」。
//   ④ カメラを管の中へ少し寄せた（3.5 → 2.7）。輪の線が画面の端まで広がる。色の冷たい側を navy 寄りに落ち着かせた。
//   ③ カメラは管の軸の上から、中央の円の中心を正面に見て、奥へ落ちていく（膜の場をカメラへ送る uFall）。
//      落ちる速さは、読み進めるほど速く、呼吸に合わせて満ち引きする。渦のねじれも一緒に近づくので、螺旋を描いて落ちる。
//   ⑤ 質量による歪み：光の道を一歩ごとに軸へ向けて曲げる（uLens）。重力レンズのように、奥の輪が中心の暗い穴へ
//      引き込まれて詰まって見える。強くすると画面全体が輪で埋まって白く飽和するので、弱く（0.1）。
//
// WebGL（three.js）。動きを減らす設定では一枚を描いて止める。タブが隠れたら止める。`?motion=still` で確かめ用の一枚。

import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.183.0/build/three.module.js';
import { createMembraneMesh, createMembraneUniforms } from './love-membrane-shader.js';

function lerp(a, b, t) {
    return a + (b - a) * t;
}

function start() {
    const container = document.getElementById('webgl-container');
    if (!container) return;

    let stillQuery = false;
    try {
        stillQuery = new URLSearchParams(window.location.search).get('motion') === 'still';
    } catch (_) { /* 既定のまま */ }
    // 確かめ用の上書き（?yaw=&pitch=&vortex=&split=&t=）
    const q = (() => { try { return new URLSearchParams(window.location.search); } catch (_) { return new URLSearchParams(); } })();
    const qn = (k) => { const v = parseFloat(q.get(k)); return Number.isFinite(v) ? v : null; };
    // 色の上書き（?cool=0.12,0.2,0.68 のように三つの数）
    const qv = (k) => {
        const parts = String(q.get(k) || '').split(',').map(Number);
        return parts.length === 3 && parts.every(Number.isFinite) ? parts : null;
    };
    const reduce = stillQuery || (window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches);

    // 描く細かさは、画面の大きさで変える（描く画素の数に上限を置き、小さく描いて画面いっぱいに引き伸ばす）。
    // 重さは描く画素の数にほぼ比例する（1440×900・M4 の測り：cs と同じ細かさ＝1814×1134 で一枚 27〜29ms＝約 35fps、
    // 1361×851 で 18ms、907×567 で 10ms・2026-11-10）。上限は 907×567 ほど（52 万画素）。pjdhiro 2026-11-10「0.5 でも問題ないね。
    // レスポンシブのように画面サイズで変えることはできないの？」。広い画面ほど細かさを下げ、狭い画面（スマートフォン）は上限に届かないので
    // cs と同じ細かさ（画素比 1.4 まで、さらに 0.9 倍）のまま。
    // ?rs=0.5 のように渡すと、上限を使わず、cs と同じ細かさに掛ける（見比べ用）。?px=800000 で上限を上書き。
    const PIXEL_BUDGET = Math.max(qn('px') ?? 520000, 50000);
    const rsOverride = qn('rs');
    const pixelRatioFor = (w, h) => {
        const base = Math.min(window.devicePixelRatio || 1, 1.4) * 0.9;
        if (rsOverride !== null) return Math.max(0.25, base * Math.min(Math.max(rsOverride, 0.25), 1));
        return Math.max(0.25, Math.min(base, Math.sqrt(PIXEL_BUDGET / (w * h))));
    };
    // ?bgc=02050d：地の色の上書き
    let bgc = /^[0-9a-fA-F]{6}$/.test(q.get('bgc') || '') ? parseInt(q.get('bgc'), 16) : 0x02050d;
    // 描く道具（WebGL）が落ちたとき：長く描き続けると、GPU の都合で WebGL が落ち、地の色のまま真っ暗になることがある
    // （pjdhiro 2026-11-10「真っ暗のまま」・一時間ほど開いたあと）。ブラウザが戻すのを少し待ち、戻らなければ描く道具を作り直す。
    let onContextLost = () => {};
    const setupRenderer = (r) => {
        r.setPixelRatio(pixelRatioFor(window.innerWidth, window.innerHeight));
        r.setSize(window.innerWidth, window.innerHeight);
        r.setClearColor(bgc, 1);
        r.domElement.dataset.background = 'love-membrane';
        r.domElement.addEventListener('webglcontextlost', () => onContextLost(r), false);
        return r;
    };
    let renderer = setupRenderer(new THREE.WebGLRenderer({ antialias: false, alpha: false }));
    container.appendChild(renderer.domElement);

    const scene = new THREE.Scene();
    const camera = new THREE.OrthographicCamera(-1, 1, 1, -1, 0, 1);
    const shortEdge = Math.min(window.innerWidth, window.innerHeight);

    const uniforms = createMembraneUniforms(THREE, window.innerWidth, window.innerHeight, shortEdge < 900 ? 34 : 52);
    for (const [key, name] of [['cool', 'uCool'], ['warm', 'uWarm'], ['gate', 'uGate'], ['gold', 'uGold'], ['silver', 'uSilver']]) {
        const v = qv(key);
        if (v) uniforms[name].value.set(v[0], v[1], v[2]);
    }
    scene.add(createMembraneMesh(THREE, uniforms));

    // スクロールと指
    let scrollTarget = 0, scroll = 0, pxTarget = 0, px = 0;
    // 最初の画面（.ldd-intro・背景を全画面で見せるぶん）は、読み進めた量に数えない。
    // 読書欄の上端に着いたところを 0 にする（docs/DESIGN-RULES-LDD.md §1）
    const intro = document.querySelector('.ldd-intro');
    let reading = false;
    const readScroll = () => {
        const off = intro ? intro.offsetHeight : 0;
        const max = document.documentElement.scrollHeight - window.innerHeight - off;
        const readY = window.scrollY - off;
        // 「読み始める」は reader-flow.js で本文の手前 12px に着地する。
        reading = Boolean(intro) && readY >= -13;
        scrollTarget = max > 0 ? Math.min(Math.max(readY / max, 0), 1) : 0;
    };
    readScroll();
    scroll = scrollTarget;

    // 出発点は cs の流れの分（458 秒 × 0.21）。前に整えた見え方から落ち始める
    const FALL0 = qn('fall') ?? -96.18;
    const T0 = qn('t') ?? 458; // cs のループの基準の時刻。最初から膜が育った様子で始める
    let fall = FALL0;
    let t = T0;
    const BREATH_PERIOD = 8.0;
    const OMEGA_B = (Math.PI * 2) / BREATH_PERIOD;
    // 読み始め（スクロール 0）のまま e 秒たったときの落ちた量（呼吸の満ち引きも含めて積分したもの）
    const fallAt = (e) => FALL0 + 0.25 * e - (0.0625 / OMEGA_B) * (Math.sin(OMEGA_B * (T0 + e)) - Math.sin(OMEGA_B * T0));
    // 調整のページ（studio.html）が手で動かすもの。名前が入っている uniform は、自動で動かさない
    // 始める時刻と位置：読み始めのまま e 秒たったときと同じところから。既定は 1:30（pjdhiro 2026-11-10「開始位置は 1:30 のとこがいい」）。
    // ?e=秒 で上書き（調整の板の書き出し）
    const START_E = qn('e') ?? 90;
    t = T0 + START_E;
    fall = fallAt(START_E);
    const manual = new Set();
    let paused = false;
    let speedOverride = qn('speed');
    // 長く動かしたら始めに戻す：時刻と落ちた量は増え続け、数時間で計算の桁が足りず形が粗くなりうる。
    // 一時間ごとに、ゆっくり暗くして始めの値へ戻し、ゆっくり明るくする（pjdhiro 2026-11-10・違和感帳「手当てを入れる」）。
    // ?reset=秒 で間隔を上書き（確かめ用）。
    const RESET_AFTER = qn('reset') ?? 3600;
    const FADE = 2.0;
    let sinceReset = 0;
    let dim = 1;
    let resetting = 0; // 0 ふつう・1 暗くしている・2 明るくしている

    const update = (dt) => {
        if (paused) dt = 0;
        sinceReset += dt;
        if (resetting === 0 && sinceReset > RESET_AFTER && manual.size === 0) resetting = 1;
        if (resetting === 1) {
            dim = Math.max(0, dim - dt / FADE);
            if (dim === 0) { t = T0 + START_E; fall = fallAt(START_E); sinceReset = 0; resetting = 2; }
        } else if (resetting === 2) {
            dim = Math.min(1, dim + dt / FADE);
            if (dim === 1) resetting = 0;
        }
        uniforms.uDim.value = dim;
        t += dt;
        const k = 1 - Math.exp(-dt * 2.0);
        scroll += (scrollTarget - scroll) * k;
        px += (pxTarget - px) * k;
        uniforms.uTime.value = t;
        const breath = 0.5 + 0.5 * Math.sin((t / BREATH_PERIOD) * Math.PI * 2 - Math.PI / 2);
        uniforms.uBreath.value = breath;
        // 落ちる速さ：読み進めるほど速く引き込まれ、呼吸に合わせて引く力が満ち引きする
        const fallSpeed = (speedOverride ?? lerp(0.25, 0.6, scroll)) * (0.75 + 0.5 * breath);
        fall += fallSpeed * dt;
        uniforms.uFall.value = fall;
        // 軸の上から、中央の円の中心を正面に見る。ゆらぎはごく小さく
        // （1〜2 分のあいだでも、左右 −89° 前後・上下 ±1° 未満しか動かない）
        if (!manual.has('uYaw')) uniforms.uYaw.value = qn('yaw') ?? (-Math.PI / 2 + Math.sin(t * 0.013) * 0.03 + px * 0.03);
        if (!manual.has('uPitch')) uniforms.uPitch.value = qn('pitch') ?? (Math.sin(t * 0.011) * 0.02);
        if (!manual.has('uVortex')) uniforms.uVortex.value = qn('vortex') ?? lerp(0.55, 0.3, scroll);
        if (manual.size) return;
        if (qn('split') !== null) uniforms.uSplit.value = qn('split');
        if (qn('shell') !== null) uniforms.uShell.value = qn('shell');
        if (qn('jitter') !== null) uniforms.uJitter.value = qn('jitter');
        if (qn('dist') !== null) uniforms.uDist.value = qn('dist');
        if (qn('mg') !== null) uniforms.uMembraneGain.value = qn('mg');
        if (qn('lens') !== null) uniforms.uLens.value = qn('lens');
    };
    const render = () => renderer.render(scene, camera);
    // ?lose で、10 秒後に WebGL をわざと落とし、戻さない（作り直しの確かめ用）
    onContextLost = (lost) => {
        console.warn('[love-membrane] WebGL context lost');
        setTimeout(() => {
            if (lost !== renderer || !lost.getContext().isContextLost()) return; // ブラウザが戻した
            console.warn('[love-membrane] context not restored; recreating renderer');
            try {
                const next = setupRenderer(new THREE.WebGLRenderer({ antialias: false, alpha: false }));
                lost.domElement.replaceWith(next.domElement);
                try { lost.dispose(); } catch (_) { /* 落ちた道具の片付けは失敗してよい */ }
                renderer = next;
                material.needsUpdate = true;
                if (reduce) still();
            } catch (err) {
                console.warn('[love-membrane] recreate failed', err);
            }
        }, 3000);
    };
    if (q.has('lose')) {
        setTimeout(() => renderer.getContext().getExtension('WEBGL_lose_context')?.loseContext(), 10000);
    }

    // ?fps：左上に、一秒ごとの描いた枚数と一枚あたりの間隔を出す（確かめ用）
    let fpsEl = null, fpsN = 0, fpsT0 = 0, fpsWorst = 0;
    if (q.has('fps')) {
        fpsEl = document.createElement('div');
        fpsEl.style.cssText = 'position:fixed;left:8px;top:8px;z-index:2000;font:12px/1.4 ui-monospace,monospace;color:#e6ebf5;background:rgba(0,0,0,0.6);padding:4px 8px;border-radius:4px;pointer-events:none;white-space:pre';
        fpsEl.textContent = '…';
        document.body.appendChild(fpsEl);
    }
    const countFps = (now, gap) => {
        if (!fpsEl) return;
        if (!fpsT0) fpsT0 = now;
        fpsN++;
        fpsWorst = Math.max(fpsWorst, gap);
        if (now - fpsT0 >= 1000) {
            const c = renderer.domElement;
            fpsEl.textContent = `${Math.round((fpsN * 1000) / (now - fpsT0))} fps  最長 ${Math.round(fpsWorst)}ms\n描く画素 ${c.width}×${c.height}（画素比 ${renderer.getPixelRatio().toFixed(2)}${rsOverride !== null ? '・rs ' + rsOverride : ''}）`;
            fpsN = 0; fpsT0 = now; fpsWorst = 0;
        }
    };

    const READING_FRAME_MS = 1000 / 30;
    let raf = 0, last = 0, nextReadingFrame = null;
    const loop = (now) => {
        raf = requestAnimationFrame(loop);
        // 本文では描画だけを間引く。時間は前回描いた時点から進める。
        if (reading) {
            const due = nextReadingFrame ?? now;
            // リフレッシュ間隔の微小なぶれで一周期余計に待つのを避ける。
            if (now + 0.5 < due) return;
            nextReadingFrame = due + (Math.floor((now + 0.5 - due) / READING_FRAME_MS) + 1) * READING_FRAME_MS;
        } else {
            nextReadingFrame = null;
        }
        const dt = last ? Math.min((now - last) / 1000, 0.1) : 1 / 60;
        if (last) countFps(now, now - last);
        last = now;
        update(dt);
        render();
    };
    const run = () => {
        if (raf || reduce) return;
        last = 0;
        nextReadingFrame = null;
        // 最初の一枚はすぐ描く（次のフレームを待たない）
        update(0);
        render();
        raf = requestAnimationFrame(loop);
    };
    const stop = () => {
        if (raf) cancelAnimationFrame(raf);
        raf = 0;
    };
    const still = () => {
        update(0);
        render();
    };

    window.addEventListener('scroll', () => {
        readScroll();
        if (reduce) { scroll = scrollTarget; still(); }
    }, { passive: true });
    // 調整のページでは、マウスでカメラを動かさない（ドラッグは時刻の送り戻しに使う）
    if (!q.has('studio') && window.matchMedia && window.matchMedia('(pointer: fine)').matches) {
        window.addEventListener('pointermove', (e) => {
            pxTarget = (e.clientX / window.innerWidth) * 2 - 1;
        }, { passive: true });
    }
    let resizeTimer = 0;
    window.addEventListener('resize', () => {
        clearTimeout(resizeTimer);
        resizeTimer = setTimeout(() => {
            renderer.setPixelRatio(pixelRatioFor(window.innerWidth, window.innerHeight));
            renderer.setSize(window.innerWidth, window.innerHeight);
            uniforms.uResolution.value.set(window.innerWidth, window.innerHeight);
            uniforms.uMaxSteps.value = Math.min(window.innerWidth, window.innerHeight) < 900 ? 34 : 52;
            readScroll();
            if (reduce) still();
        }, 120);
    });
    document.addEventListener('visibilitychange', () => {
        if (document.hidden) stop(); else run();
    });

    // 調整の板（membrane-panel.js）から動かすための入口
    {
        window.loveMembrane = {
            uniforms,
            manual,
            T0,
            get elapsed() { return t - T0; },
            get fall() { return fall; },
            get paused() { return paused; },
            set paused(v) { paused = Boolean(v); },
            get speed() { return speedOverride; },
            set speed(v) { speedOverride = v; },
            // 経過秒を指定して、その時刻・その位置へ跳ぶ（読み始めのまま e 秒たったときと同じ見え方）
            seek(e) { t = T0 + e; fall = fallAt(e); still(); },
            setFall(v) { fall = v; still(); },
            get clearHex() { return `#${bgc.toString(16).padStart(6, '0')}`; },
            setClearColor(hex) { bgc = hex; renderer.setClearColor(hex, 1); still(); },
            redraw() { still(); },
        };
        window.dispatchEvent(new Event('love-membrane-ready'));
    }
    // 右端の dev ボタン（調整のページでは板を最初から開くので置かない。見本の iframe の中にも置かない）
    if (!q.has('studio') && window.self === window.top) {
        import('./membrane-panel.js').then((m) => m.mountDevButton()).catch((err) => console.warn('[love-membrane] dev button failed', err));
    }

    if (reduce) still(); else run();
}

start();
