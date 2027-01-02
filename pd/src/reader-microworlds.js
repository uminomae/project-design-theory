// Reader Micro-worlds — 触って挙動を直感できる対話的環境（Litt「Micro-worlds」/ CN-011 §2 / pd#128）。
// DESIGN-RULES §0a 準拠: 独自テーマを新造せず、tokens.css の CSS 変数と glow 体系の上にのみ載せる。
// 依存ライブラリなし（vanilla）。各ウィジェットは <div data-microworld="..."> にマウントされる。
// 数理核（Cayley–Dickson 乗算・八元数の合成則・16元数の零因子）は node で機械検証済み（RR-011/§4）。

// 英語版の読み物（<html lang="en">）では図の言葉も英語にする（2026-12-25・three-and-seven の英語版で使う四つの図）
const EN = (document.documentElement.lang || "").slice(0, 2) === "en";
const tr = (ja, en) => (EN ? en : ja);

// ---- palette: tokens.css の確立色のみを使う（新色ハードコード禁止 §0a-4）----
const cssVar = (name, fallback) => {
    try {
        const v = getComputedStyle(document.documentElement).getPropertyValue(name).trim();
        return v || fallback;
    } catch {
        return fallback;
    }
};
const PAL = () => ({
    ink: cssVar('--ink', '#0f172a'),
    mid: cssVar('--mid', '#334155'),
    mute: cssVar('--mute', '#94a3b8'),
    navy: cssVar('--navy', '#2e3a6e'),
    gold: cssVar('--gold', '#8a7040'),
    coral: cssVar('--coral', '#b04050'),
    line: 'rgba(0,0,0,0.10)',
    faint: 'rgba(0,0,0,0.045)',
});

// ---- canvas: devicePixelRatio 対応の 2D 文脈を作る ----
// ResizeObserver で「折りたたみ <details> を開いた」「ウィンドウ幅が変わった」の両方を一律に拾い、
// api.onResize（各ウィジェットが draw を代入）を呼んで再描画する。
function makeCanvas(host, aspect = 0.62) {
    const canvas = document.createElement('canvas');
    canvas.className = 'mw-canvas';
    canvas.setAttribute('role', 'img');
    host.appendChild(canvas);
    const ctx = canvas.getContext('2d');
    let W = 0, H = 0;
    const api = { canvas, ctx, resize, onResize: null, get W() { return W; }, get H() { return H; } };
    // サイズが実際に変わった時だけ canvas.width を再代入する（再代入は canvas をクリアするため）。
    // 変化なしなら no-op（既存の描画を保持）。戻り値 true = リサイズ＝クリアしたので要再描画。
    function resize() {
        // clientWidth は padding を含むので、内側の幅に直す（含めたままだと狭い画面で枠からはみ出す）
        const cs = getComputedStyle(host);
        const pad = (parseFloat(cs.paddingLeft) || 0) + (parseFloat(cs.paddingRight) || 0);
        const raw = (host.clientWidth ? host.clientWidth - pad : 0) || canvas.parentElement?.clientWidth || 0;
        if (raw < 1) return false;                 // 非表示（閉じた details 等）。表示され次第 Observer/toggle が再呼び出し
        const cssW = Math.max(200, raw);
        const cssH = Math.round(cssW * aspect);
        const dpr = Math.min(window.devicePixelRatio || 1, 2);
        const bw = Math.round(cssW * dpr), bh = Math.round(cssH * dpr);
        W = cssW; H = cssH;
        if (canvas.width === bw && canvas.height === bh) return false;  // 変化なし＝クリアしない
        canvas.style.width = cssW + 'px';
        canvas.style.height = cssH + 'px';
        canvas.width = bw; canvas.height = bh;
        ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
        return true;
    }
    resize();
    if (typeof ResizeObserver !== 'undefined') {
        const ro = new ResizeObserver(() => { if (resize() && api.onResize) api.onResize(); });
        ro.observe(host);
    }
    // 折りたたみ <details> 内でマウントされた場合、開いた瞬間に確実に再描画する（ResizeObserver の保険）
    const det = host.closest('details');
    if (det) det.addEventListener('toggle', () => { if (resize() && api.onResize) api.onResize(); });
    return api;
}

// ---- 小物 UI ----
function el(tag, cls, txt) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (txt != null) e.textContent = txt;
    return e;
}
function controls(host) {
    const row = el('div', 'mw-controls');
    host.appendChild(row);
    return row;
}
function button(row, label, onClick) {
    const b = el('button', 'mw-btn', label);
    b.type = 'button';
    b.addEventListener('click', onClick);
    row.appendChild(b);
    return b;
}
function slider(row, { label, min, max, value, step = 1, onInput }) {
    const wrap = el('label', 'mw-slider');
    wrap.appendChild(el('span', 'mw-slider-label', label));
    const input = document.createElement('input');
    input.type = 'range';
    input.min = min; input.max = max; input.step = step; input.value = value;
    input.addEventListener('input', () => onInput(parseFloat(input.value)));
    wrap.appendChild(input);
    row.appendChild(wrap);
    return input;
}
function status(host) {
    const s = el('p', 'mw-status');
    s.setAttribute('aria-live', 'polite');
    host.appendChild(s);
    return s;
}

// ============================================================
// 1) 複素数の掛け算＝平面回転（§2「回る数」）
//    掛けても大きさは変わらず、向きだけ回る（|z·y| = |z|·|y|）。×i で 90°ずつ。
// ============================================================
function mountComplexRotation(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.66);
    const row = controls(host);
    const st = status(host);
    let theta = 90;      // 掛ける回転角（度）
    const inAng = 33;    // 入力点の初期角（度）

    const slInput = slider(row, {
        label: tr('掛ける回転', 'Rotation to multiply by'), min: 0, max: 360, value: theta,
        onInput: v => { theta = v; draw(); },
    });
    button(row, tr('× i（90°）', '× i (90°)'), () => { theta = (theta + 90) % 360; slInput.value = theta; draw(); });
    button(row, tr('リセット', 'Reset'), () => { theta = 0; slInput.value = theta; draw(); });

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const cx = W / 2, cy = H / 2, R = Math.min(W, H) * 0.36;
        // 軸
        ctx.strokeStyle = P.line; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(cx - R * 1.25, cy); ctx.lineTo(cx + R * 1.25, cy);
        ctx.moveTo(cx, cy - R * 1.25); ctx.lineTo(cx, cy + R * 1.25); ctx.stroke();
        // 単位円
        ctx.strokeStyle = P.faint; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        // ラベル 1, i
        ctx.fillStyle = P.mute; ctx.font = '13px sans-serif';
        ctx.textAlign = 'left'; ctx.fillText('1', cx + R * 1.28, cy + 4);
        ctx.textAlign = 'center'; ctx.fillText('i', cx, cy - R * 1.30);
        const rad = a => a * Math.PI / 180;
        const pt = a => [cx + R * Math.cos(rad(a)), cy - R * Math.sin(rad(a))];
        const outAng = inAng + theta;
        // 回転の弧
        ctx.strokeStyle = P.gold; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(cx, cy, R * 0.55, -rad(outAng), -rad(inAng), theta < 0); ctx.stroke();
        // 入力ベクトル（navy）
        drawVec(ctx, cx, cy, pt(inAng), P.navy, tr('入力', 'input'));
        // 出力ベクトル（coral）
        drawVec(ctx, cx, cy, pt(outAng), P.coral, tr('掛けた後', 'after ×'));
        const quarter = theta % 90 === 0 && theta !== 0;
        st.innerHTML = EN
            ? 'Rotation to multiply by: <b>' + Math.round(theta) + '°</b> / the size <b>stays 1</b> (it only turns, neither increasing nor decreasing).'
                + (quarter ? ' = “× i” ' + (theta / 90) + (theta === 90 ? ' time.' : ' times.') : '')
            : '掛ける回転 <b>' + Math.round(theta) + '°</b> ／ 大きさは <b>1 のまま</b>（回るだけ、増えも減りもしない）。'
                + (quarter ? ' ＝ 「× i」を ' + (theta / 90) + ' 回。' : '');
    }
    function drawVec(ctx, cx, cy, [x, y], color, label) {
        ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, y); ctx.stroke();
        ctx.beginPath(); ctx.arc(x, y, 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = '12px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(label, x + (x > cx ? 6 : -6) * 0, y + (y > cy ? 16 : -10));
    }
    view.canvas.setAttribute('aria-label', tr('複素数の掛け算＝回転。掛けても大きさは変わらず向きだけ回る。', 'Multiplication of complex numbers = rotation. Multiplying does not change the size; only the direction turns.'));
    view.onResize = draw;
    draw();
}

// ============================================================
// 2) 四元数の非可換回転（§2「手元で試せます」）
//    同じ2つの90°回転でも、順序を変えると行き先が変わる（i·j = k, j·i = −k）。
//    2つの立方体を左右で「前→右」「右→前」に回し、最終の向きが違うことを見せる。
// ============================================================
function mat3mul(a, b) {
    const r = new Array(9);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++)
        r[i * 3 + j] = a[i * 3] * b[j] + a[i * 3 + 1] * b[3 + j] + a[i * 3 + 2] * b[6 + j];
    return r;
}
const ID3 = [1, 0, 0, 0, 1, 0, 0, 0, 1];
function rotX(deg) { const t = deg * Math.PI / 180, c = Math.cos(t), s = Math.sin(t); return [1, 0, 0, 0, c, -s, 0, s, c]; }
function rotY(deg) { const t = deg * Math.PI / 180, c = Math.cos(t), s = Math.sin(t); return [c, 0, s, 0, 1, 0, -s, 0, c]; }
function apply3(m, v) { return [m[0] * v[0] + m[1] * v[1] + m[2] * v[2], m[3] * v[0] + m[4] * v[1] + m[5] * v[2], m[6] * v[0] + m[7] * v[1] + m[8] * v[2]]; }

function mountQuaternionOrder(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.52);
    const row = controls(host);
    const st = status(host);
    // 立方体: 6面（頂点インデックス・法線・色・ラベル）
    const V = [[-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1], [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1]];
    const faces = [
        { idx: [4, 5, 6, 7], n: [0, 0, 1], c: P.navy, t: tr('前', 'Front') },
        { idx: [1, 0, 3, 2], n: [0, 0, -1], c: P.mute, t: tr('後', 'Back') },
        { idx: [3, 2, 6, 7], n: [0, 1, 0], c: P.gold, t: tr('上', 'Top') },
        { idx: [0, 1, 5, 4], n: [0, -1, 0], c: P.mid, t: tr('下', 'Bottom') },
        { idx: [1, 2, 6, 5], n: [1, 0, 0], c: P.coral, t: tr('右', 'Right') },
        { idx: [0, 4, 7, 3], n: [-1, 0, 0], c: P.ink, t: tr('左', 'Left') },
    ];
    const Vview = mat3mul(rotX(-22), rotY(28)); // 3面が見える固定視点
    // 各立方体: 完了済み向き M0、実行中ステップ列
    function makeCube(steps, title) { return { M0: ID3.slice(), steps, i: 0, p: 0, title, done: false }; }
    let left, right, playing = false, raf = 0;
    reset();

    button(row, tr('▶ 同時に回す', '▶ Turn both at once'), () => { if (!playing) { reset(); play(); } });
    button(row, tr('リセット', 'Reset'), () => { cancelAnimationFrame(raf); playing = false; reset(); draw(); setStatus(); });

    function reset() {
        left = makeCube([{ f: rotX, d: 90, name: '前へ90°' }, { f: rotY, d: 90, name: '右へ90°' }], tr('① 前 → 右', '① forward → right'));
        right = makeCube([{ f: rotY, d: 90, name: '右へ90°' }, { f: rotX, d: 90, name: '前へ90°' }], tr('② 右 → 前', '② right → forward'));
    }
    function curMat(cube) {
        if (cube.i >= cube.steps.length) return cube.M0;
        const s = cube.steps[cube.i];
        return mat3mul(s.f(s.d * cube.p), cube.M0);
    }
    function play() {
        playing = true;
        let last = performance.now();
        const speed = 90 / 900; // 度/ms → 1 ステップ約 1 秒
        function tick(now) {
            const dt = now - last; last = now;
            [left, right].forEach(cube => {
                if (cube.done) return;
                cube.p += (dt * speed) / cube.steps[cube.i].d;
                if (cube.p >= 1) {
                    const s = cube.steps[cube.i];
                    cube.M0 = mat3mul(s.f(s.d), cube.M0);
                    cube.i++; cube.p = 0;
                    if (cube.i >= cube.steps.length) cube.done = true;
                }
            });
            draw(); setStatus();
            if (!left.done || !right.done) raf = requestAnimationFrame(tick);
            else { playing = false; setStatus(true); }
        }
        raf = requestAnimationFrame(tick);
    }
    function drawCube(ctx, ox, oy, scale, M) {
        const MM = mat3mul(Vview, M);
        const proj = v => { const p = apply3(MM, v); return [ox + p[0] * scale, oy - p[1] * scale, p[2]]; };
        const pv = V.map(proj);
        const vis = faces.map(f => {
            const nv = apply3(MM, f.n);
            const depth = f.idx.reduce((s, k) => s + pv[k][2], 0) / 4;
            return { f, front: nv[2] > 0, depth };
        }).sort((a, b) => a.depth - b.depth);
        vis.forEach(({ f, front }) => {
            if (!front) return;
            ctx.beginPath();
            f.idx.forEach((k, n) => { const [x, y] = pv[k]; n ? ctx.lineTo(x, y) : ctx.moveTo(x, y); });
            ctx.closePath();
            ctx.fillStyle = f.c; ctx.globalAlpha = 0.92; ctx.fill(); ctx.globalAlpha = 1;
            ctx.strokeStyle = 'rgba(255,255,255,0.55)'; ctx.lineWidth = 1.2; ctx.stroke();
            // ラベル（面中心）
            const cxp = f.idx.reduce((s, k) => s + pv[k][0], 0) / 4;
            const cyp = f.idx.reduce((s, k) => s + pv[k][1], 0) / 4;
            ctx.fillStyle = '#fff'; ctx.font = tr('600 15px sans-serif', '600 11px sans-serif');
            ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
            ctx.fillText(f.t, cxp, cyp);
        });
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const scale = Math.min(W / 2, H) * 0.24;
        const y = H * 0.46;
        drawCube(ctx, W * 0.27, y, scale, curMat(left));
        drawCube(ctx, W * 0.73, y, scale, curMat(right));
        ctx.strokeStyle = P.faint; ctx.beginPath(); ctx.moveTo(W / 2, 8); ctx.lineTo(W / 2, H - 8); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '600 13px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'alphabetic';
        ctx.fillText(left.title, W * 0.27, H - 8);
        ctx.fillText(right.title, W * 0.73, H - 8);
    }
    function setStatus(finished) {
        if (finished) {
            st.innerHTML = tr('同じ2つの回転を、順序だけ変えました。<b>手前に来る面が違います</b>——順序が効く。'
                + '三次元の回転に、順序が効くことの例です。',
                'The same 2 rotations, with only the order changed. <b>The face that comes to the front is different</b>: the order matters. '
                + 'This is an example of how the order matters in three-dimensional rotation.');
        } else if (playing) {
            st.textContent = tr('回転中…（左は 前→右、右は 右→前）', 'Turning… (left: forward → right; right: right → forward)');
        } else {
            st.innerHTML = tr('「▶ 同時に回す」を押すと、左右が同じ2回転を<b>逆の順序</b>で行います。',
                'Press “▶ Turn both at once”, and the left and right make the same 2 rotations in <b>opposite orders</b>.');
        }
    }
    view.canvas.setAttribute('aria-label', tr('2つの立方体を同じ2つの90°回転で、順序を変えて回す。最終の向きが違う。', 'Two cubes are turned by the same two 90° rotations in different orders. Their final orientations differ.'));
    view.onResize = draw;
    draw(); setStatus();
}

// ============================================================
// 4) 零因子（§4「つむじと零因子」）
//    ℂ・ℍ・𝕆 では |x·y| = |x|·|y|（非ゼロ×非ゼロは絶対にゼロにならない＝割れる）。
//    𝕊(16元数)では、二つとも非ゼロなのに積がゼロになる（割り戻せない）。
//    零因子ペア (e1+e10)(e5+e14)=0 は node で機械検証済み（自規約）。
// ============================================================
const _conj = x => x.map((v, i) => (i === 0 ? v : -v));
function cdMul(x, y) {
    const n = x.length;
    if (n === 1) return [x[0] * y[0]];
    const h = n / 2;
    const a = x.slice(0, h), b = x.slice(h), c = y.slice(0, h), d = y.slice(h);
    const add = (p, q) => p.map((v, i) => v + q[i]);
    const sub = (p, q) => p.map((v, i) => v - q[i]);
    return sub(cdMul(a, c), cdMul(_conj(d), b)).concat(add(cdMul(d, a), cdMul(b, _conj(c))));
}
const _norm = x => Math.sqrt(x.reduce((s, v) => s + v * v, 0));
function basisSum(dim, ...ks) { const v = Array(dim).fill(0); ks.forEach(k => (v[k] = 1)); return v; }

function mountZeroDivisor(host) {
    const P = PAL();
    const worlds = {
        'ℂ (2)': { dim: 2, x: basisSum(2, 1), y0: basisSum(2, 0), y1: basisSum(2, 1) },
        'ℍ (4)': { dim: 4, x: basisSum(4, 1, 2), y0: basisSum(4, 0, 3), y1: basisSum(4, 2, 3) },
        '𝕆 (8)': { dim: 8, x: basisSum(8, 1, 4), y0: basisSum(8, 2, 5), y1: basisSum(8, 3, 6) },
        '𝕊 (16)': { dim: 16, x: basisSum(16, 1, 10), y0: basisSum(16, 2, 7), y1: basisSum(16, 5, 14) },
    };
    let key = 'ℍ (4)', t = 0;
    // DOM 構築順: world ボタン → canvas → スライダー → status
    const wrow = controls(host);
    const view = makeCanvas(host, 0.5);
    const row = controls(host);
    const st = status(host);
    const wbtns = {};
    Object.keys(worlds).forEach(k => { wbtns[k] = button(wrow, k, () => { key = k; t = 0; sl.value = 0; markWorld(); draw(); }); });
    const sl = slider(row, { label: tr('y を、相手に近づける', 'Bring y closer to the partner'), min: 0, max: 100, value: 0, onInput: v => { t = v / 100; draw(); } });
    button(row, tr('リセット', 'Reset'), () => { t = 0; sl.value = 0; draw(); });
    function markWorld() { Object.entries(wbtns).forEach(([k, b]) => b.classList.toggle('is-on', k === key)); }

    function ratioAt(w, tt) {
        const y = w.y0.map((v, i) => (1 - tt) * v + tt * w.y1[i]);
        const ny = _norm(y);
        if (ny < 1e-9) return 0;
        return _norm(cdMul(w.x, y)) / (_norm(w.x) * ny);
    }
    function draw() {
        const w = worlds[key];
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const r = ratioAt(w, t);
        // メーター（|x·y| ÷ |x||y|）
        const mx = W * 0.12, mw = W * 0.76, my = H * 0.30, mh = 20;
        ctx.fillStyle = P.faint; ctx.fillRect(mx, my, mw, mh);
        ctx.fillStyle = r < 0.02 ? P.coral : P.navy;
        ctx.fillRect(mx, my, mw * Math.max(0, Math.min(1, r)), mh);
        ctx.strokeStyle = P.line; ctx.strokeRect(mx, my, mw, mh);
        ctx.fillStyle = P.mid; ctx.font = '12px sans-serif'; ctx.textAlign = 'left';
        ctx.fillText('|x·y| ÷ (|x|·|y|)', mx, my - 8);
        ctx.textAlign = 'right'; ctx.fillText(r.toFixed(2), mx + mw, my - 8);
        // 二人のドット
        const py = H * 0.7, ax = W * 0.3, bx = W * 0.7, rr = 13;
        ctx.fillStyle = P.navy; ctx.beginPath(); ctx.arc(ax, py, rr, 0, 7); ctx.fill();
        ctx.fillStyle = P.gold; ctx.beginPath(); ctx.arc(bx, py, rr, 0, 7); ctx.fill();
        ctx.fillStyle = '#fff'; ctx.font = '600 13px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
        ctx.fillText('x', ax, py); ctx.fillText('y', bx, py); ctx.textBaseline = 'alphabetic';
        ctx.strokeStyle = r < 0.02 ? P.coral : P.mute; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.moveTo(ax + rr, py); ctx.lineTo(bx - rr, py); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '12px sans-serif';
        ctx.fillText(tr('x・y とも非ゼロ（|x|=', 'both x and y are non-zero (|x|=') + _norm(w.x).toFixed(2) + tr('、|y|>0）', ', |y|>0)'), W * 0.5, py + 32);

        const composition = w.dim <= 8;
        if (composition) {
            st.innerHTML = '<b>' + key + '</b>' + tr('：向きをどう近づけても、比は <b>1.00 のまま</b>。'
                + '非ゼロ×非ゼロは<b>絶対にゼロになりません</b>——だから割り戻せます（割れる世界）。',
                ': However close the directions are brought, the ratio <b>stays 1.00</b>. '
                + 'Non-zero × non-zero <b>never becomes zero</b>, so one can divide back (a world that can be divided).');
        } else if (r < 1e-9) {
            st.innerHTML = '<b>' + key + '</b>' + tr('：二人とも非ゼロなのに、積が <b>ゼロ</b>になりました。'
                + '結果のゼロからは元を割り戻せません——<b>零因子</b>（割れない世界）。',
                ': Although both are non-zero, the product has become <b>zero</b>. '
                + 'From the result, zero, one cannot divide back to what was there before: <b>zero divisors</b> (a world that cannot be divided).');
        } else {
            st.innerHTML = '<b>' + key + '</b>' + tr('：<code>y</code> を零因子の相手に近づけると、比が下がっていきます。'
                + 'スライダーを右端まで動かすと…（8 を超えた数の世界だけで起きます）',
                ': As <code>y</code> is brought closer to its zero-divisor partner, the ratio goes down. '
                + 'Move the slider all the way to the right, and… (this happens only in worlds of number beyond 8)');
        }
    }
    markWorld();
    view.canvas.setAttribute('aria-label', tr('ℂ・ℍ・𝕆 では非ゼロの積はゼロにならないが、16元数では零因子が現れる。', 'In ℂ, ℍ and 𝕆 the product of non-zeros does not become zero, but in the 16-dimensional numbers zero divisors appear.'));
    view.onResize = draw;
    draw();
}

// ============================================================
// 4) ファノ平面のホーム三つ組（§4）
//    7点・7線。どの点を選んでも、その点が入る線（ホーム三つ組）はちょうど3本。
//    e₇（中心）も特別扱いでないことを、触って確かめられる。
// ============================================================
function mountFanoHome(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.69);
    const row = controls(host);
    const st = status(host);

    // 正本 MD の静的 SVG（viewBox 680×470 相当）と同じ配置
    const PTS = [
        [340, 70], [245, 235], [150, 400], [435, 235], [530, 400], [340, 400], [340, 290],
    ]; // e1..e7（index 0..6）
    const LINES = [
        { m: [0, 1, 2] },                  // e1-e2-e3（左辺）
        { m: [0, 3, 4] },                  // e1-e4-e5（右辺）
        { m: [2, 5, 4] },                  // e3-e6-e5（下辺）
        { m: [1, 3, 5], circle: true },    // e2-e4-e6（内接円）
        { m: [0, 6, 5] },                  // e1-e7-e6（中線）
        { m: [2, 6, 3] },                  // e3-e7-e4（中線）
        { m: [1, 6, 4] },                  // e2-e7-e5（中線）
    ];
    const SUB = ['e₁', 'e₂', 'e₃', 'e₄', 'e₅', 'e₆', 'e₇'];
    let sel = -1; // 選択中の点（-1 = なし）

    button(row, tr('次の点へ', 'Next point'), () => { sel = (sel + 1) % 7; draw(); });
    button(row, tr('選択解除', 'Clear selection'), () => { sel = -1; draw(); });

    function xy(i) {
        const s = view.W / 680;
        return [PTS[i][0] * s, PTS[i][1] * s];
    }
    function homesOf(i) {
        return LINES.filter(L => L.m.includes(i));
    }
    function strokeLine(ctx, L, color, width) {
        ctx.strokeStyle = color; ctx.lineWidth = width;
        const s = view.W / 680;
        if (L.circle) {
            ctx.beginPath(); ctx.arc(340 * s, 290 * s, 110 * s, 0, Math.PI * 2); ctx.stroke();
        } else {
            const ends = [L.m[0], L.m[L.m.length - 1]];
            const [x1, y1] = xy(ends[0]), [x2, y2] = xy(ends[1]);
            ctx.beginPath(); ctx.moveTo(x1, y1); ctx.lineTo(x2, y2); ctx.stroke();
        }
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const homes = sel >= 0 ? homesOf(sel) : [];
        const hi = [P.navy, P.gold, P.coral];
        // 非選択の線は薄く、選択点のホーム3線は色つきで
        LINES.forEach(L => { if (!homes.includes(L)) strokeLine(ctx, L, sel >= 0 ? P.faint : P.line, 1.2); });
        homes.forEach((L, k) => strokeLine(ctx, L, hi[k], 2.8));
        // 点
        const s = W / 680;
        const r = Math.max(10, 15 * s);
        for (let i = 0; i < 7; i++) {
            const [x, y] = xy(i);
            const isSel = i === sel;
            const inHome = homes.some(L => L.m.includes(i));
            ctx.beginPath(); ctx.arc(x, y, isSel ? r * 1.25 : r, 0, Math.PI * 2);
            ctx.fillStyle = isSel ? P.navy : '#fff';
            ctx.globalAlpha = isSel ? 1 : (sel >= 0 && !inHome ? 0.45 : 1);
            ctx.fill();
            ctx.strokeStyle = isSel ? P.navy : P.mid; ctx.lineWidth = 1;
            ctx.stroke();
            ctx.fillStyle = isSel ? '#fff' : P.ink;
            ctx.font = '13px sans-serif'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
            ctx.fillText(SUB[i], x, y + 1);
            ctx.globalAlpha = 1;
        }
        if (sel < 0) {
            st.innerHTML = tr('点に触れる（タップ）か「次の点へ」で、一人を選んでください。その人が入る<b>3つの三つ組</b>が光ります。',
                'Touch (tap) a point or press “Next point” to choose one person. The <b>3 triples</b> that person is in light up.');
        } else {
            const partners = homesOf(sel).map(L => '(' + L.m.filter(i => i !== sel).sort((a, b) => a - b).map(i => SUB[i]).join(',') + ')').join(tr('・', ', '));
            st.innerHTML = EN
                ? 'The home triples of <b>' + SUB[sel] + '</b> are those with ' + partners + ': <b>exactly 3</b>.'
                    + (sel === 6 ? ' The e₇ at the center is treated the same as the other points.' : ' Whichever point you choose, there are always 3.')
                : '<b>' + SUB[sel] + '</b> のホーム三つ組は ' + partners + ' — <b>ちょうど3つ</b>。'
                    + (sel === 6 ? ' 中心の e₇ も、他の点と同じ扱いです。' : ' どの点を選んでも、必ず3つです。');
        }
    }
    function pick(ev) {
        const rect = view.canvas.getBoundingClientRect();
        const px = ev.clientX - rect.left, py = ev.clientY - rect.top;
        const s = view.W / 680;
        const hitR = Math.max(18, 22 * s);
        for (let i = 0; i < 7; i++) {
            const [x, y] = xy(i);
            if ((px - x) ** 2 + (py - y) ** 2 <= hitR * hitR) return i;
        }
        return -1;
    }
    view.canvas.addEventListener('pointermove', ev => {
        const i = pick(ev);
        view.canvas.style.cursor = i >= 0 ? 'pointer' : 'default';
        if (i >= 0 && i !== sel) { sel = i; draw(); }
    });
    view.canvas.addEventListener('pointerdown', ev => {
        const i = pick(ev);
        if (i !== sel) { sel = i; draw(); }
    });
    view.canvas.setAttribute('aria-label', tr('ファノ平面。どの点もちょうど3本の線に入っている。点を選ぶとその3本が強調される。', 'The Fano plane. Every point is on exactly 3 lines. Choose a point and those 3 lines are highlighted.'));
    view.onResize = draw;
    draw();
}

// ---- 乱数（標準正規・Box–Muller）----
// energy-flow の OU / 蔵本ウィジェット用。RR-042a-microworld-math-check.mjs と同じ更新式で機械検証済み。
function gaussian() {
    let u = 0, v = 0;
    while (u === 0) u = Math.random();
    while (v === 0) v = Math.random();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * v);
}

// ============================================================
// 5) OU 過程＝くぼみのボール（energy-flow §2「くぼみに置かれたボール」＋臨界減速）
//    ポテンシャル井戸 U(x)=½·k·x² を、底へ引き戻す力とランダムな揺れの釣り合いで点が動く。
//    離散化（Euler–Maruyama）: x ← x − k·x·dt + σ·√dt·N(0,1)。
//    定常分散 σ²/(2k)、ラグτ自己相関 exp(−k·τ)、臨界減速＝k→小 で τ=1/k・分散が増大。
//    （数理核は RR-042a-microworld-math-check.mjs で node 検証済み）
// ============================================================
function mountOUWell(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.5);
    const row = controls(host);
    const st = status(host);
    const dt = 0.05;
    const XR = 3.4;                 // 描画に使う x の範囲 ±XR（視覚的クランプ兼用）
    let k = 1.0, kTarget = 1.0, sigma = 0.6, x = 0;
    const trace = [];
    const TRACE_MAX = 260;
    let raf = 0;

    const slK = slider(row, {
        label: '引き戻す力（k）', min: 0.1, max: 3, value: k, step: 0.1,
        onInput: v => { k = v; kTarget = v; },
    });
    slider(row, {
        label: '揺れ（σ）', min: 0, max: 1.5, value: sigma, step: 0.05,
        onInput: v => { sigma = v; },
    });
    button(row, 'くぼみを浅く（臨界減速）', () => { kTarget = 0.15; });
    button(row, 'リセット', () => { k = 1.0; kTarget = 1.0; sigma = 0.6; slK.value = '1'; x = 0; trace.length = 0; });

    function step() {
        // 臨界減速: k を目標値へなめらかに寄せる（井戸がじわりと浅くなる）
        if (Math.abs(k - kTarget) > 1e-3) { k += (kTarget - k) * 0.05; slK.value = k.toFixed(2); }
        // Euler–Maruyama（RR-042a と同一）
        x = x - k * x * dt + sigma * Math.sqrt(dt) * gaussian();
        if (x > XR) x = XR; else if (x < -XR) x = -XR;
        trace.push(x);
        if (trace.length > TRACE_MAX) trace.shift();
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const pad = 12, splitX = W * 0.46, topY = pad + 6, baseY = H - pad - 6;
        // ---- 左: ポテンシャル井戸とボール ----
        const wx0 = pad, wx1 = splitX - pad, wcx = (wx0 + wx1) / 2, wSpan = (wx1 - wx0) / 2;
        const xToPx = xv => wcx + (xv / XR) * wSpan;
        const Umax = 0.5 * 3 * XR * XR;                 // k=3・x=XR を縦スケール基準に
        const Uscale = (baseY - topY) / Umax;
        const yOf = (xv, kk) => baseY - 0.5 * kk * xv * xv * Uscale;
        ctx.strokeStyle = P.navy; ctx.lineWidth = 2; ctx.beginPath();
        for (let i = 0; i <= 60; i++) { const xv = -XR + 2 * XR * i / 60; const px = xToPx(xv), py = yOf(xv, k); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
        ctx.stroke();
        ctx.strokeStyle = P.faint; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(wx0, baseY); ctx.lineTo(wx1, baseY); ctx.stroke();
        const bx = xToPx(x), by = yOf(x, k) - 8;
        ctx.fillStyle = P.coral; ctx.beginPath(); ctx.arc(bx, by, 8, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = P.mute; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('U(x)=½k x²（つつくと転がり、やがて底へ）', wcx, topY);
        // ---- 右: 時系列トレース（横=時間・縦=位置）----
        const tx0 = splitX + pad, tx1 = W - pad, tcy = (topY + baseY) / 2, tSpan = (baseY - topY) / 2;
        const posToPy = xv => tcy - (xv / XR) * tSpan;
        const sd = sigma > 0 && k > 0 ? Math.min(sigma / Math.sqrt(2 * k), XR) : 0;   // 定常標準偏差 σ/√(2k)
        ctx.fillStyle = P.faint; ctx.fillRect(tx0, posToPy(sd), tx1 - tx0, posToPy(-sd) - posToPy(sd));
        ctx.strokeStyle = P.line; ctx.lineWidth = 1; ctx.beginPath(); ctx.moveTo(tx0, tcy); ctx.lineTo(tx1, tcy); ctx.stroke();
        ctx.strokeStyle = P.gold; ctx.lineWidth = 1.6; ctx.beginPath();
        for (let i = 0; i < trace.length; i++) { const px = tx0 + (tx1 - tx0) * i / (TRACE_MAX - 1); const py = posToPy(trace[i]); i ? ctx.lineTo(px, py) : ctx.moveTo(px, py); }
        ctx.stroke();
        ctx.fillStyle = P.mute; ctx.font = '11px sans-serif'; ctx.textAlign = 'left'; ctx.fillText('位置の時系列（時間 →）', tx0, topY);
        ctx.strokeStyle = P.faint; ctx.beginPath(); ctx.moveTo(splitX, topY - 4); ctx.lineTo(splitX, baseY + 4); ctx.stroke();
    }
    function setStatus() {
        const tau = 1 / k, varr = sigma > 0 ? (sigma * sigma) / (2 * k) : 0;
        const note = k < 0.4 ? ' <span class="mw-note">くぼみを浅くすると、戻るのに時間がかかり（τ が伸び）ばらつきが広がります＝臨界減速。</span>' : '';
        st.innerHTML = '戻る速さの目安 <b>τ = 1/k = ' + tau.toFixed(2) + '</b>'
            + ' ／ ばらつき <b>σ²/2k = ' + varr.toFixed(2) + '</b>。'
            + '底へ引き戻す力とつつく揺れの釣り合いで、動き方が決まります。' + note;
    }
    view.canvas.addEventListener('pointerdown', ev => {
        // つつく: 井戸（左半分）をタップすると、その位置へボールを弾く
        const rect = view.canvas.getBoundingClientRect();
        const px = ev.clientX - rect.left, splitX = view.W * 0.46, pad = 12;
        if (px < splitX) {
            const wcx = (pad + (splitX - pad)) / 2, wSpan = (splitX - pad - pad) / 2;
            x = Math.max(-XR, Math.min(XR, ((px - wcx) / wSpan) * XR));
        }
    });
    view.canvas.style.cursor = 'pointer';
    view.canvas.setAttribute('aria-label', 'ポテンシャル井戸（くぼみ）の中のボール。底へ引き戻す力とランダムな揺れで動き、やがて底へ戻る。');
    view.onResize = draw;
    (function loop() { if (host.offsetParent) { step(); draw(); setStatus(); } raf = requestAnimationFrame(loop); })();
}

// ============================================================
// 6) 蔵本モデル＝結合振動子の同期（energy-flow 横串「同じ結合振動子（蔵本モデル）の仲間」）
//    円周上の N 個の位相 φ_i を、結合 K で引き込み合う。
//    更新: dφ_i = (ω_i + (K/N)·Σ_j sin(φ_j − φ_i))·dt。ω_i は固定のばらつき（標準正規×0.6）。
//    秩序変数 r = |(1/N)Σ e^{iφ}|。K を上げると閾値以上で r が単調に増える（RR-042a 検証）。
// ============================================================
function mountKuramotoSync(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.62);
    const row = controls(host);
    const st = status(host);
    const N = 24, dt = 0.05;
    let K = 0, raf = 0;
    const phi = new Array(N), omega = new Array(N);
    for (let i = 0; i < N; i++) omega[i] = gaussian() * 0.6;   // 固有振動数は初期化時に一度だけ
    for (let i = 0; i < N; i++) phi[i] = Math.random() * 2 * Math.PI;

    slider(row, { label: '結合の強さ K', min: 0, max: 4, value: K, step: 0.1, onInput: v => { K = v; } });
    button(row, 'かき混ぜる', () => { for (let i = 0; i < N; i++) phi[i] = Math.random() * 2 * Math.PI; });

    function order() {
        let sx = 0, sy = 0;
        for (let i = 0; i < N; i++) { sx += Math.cos(phi[i]); sy += Math.sin(phi[i]); }
        return { r: Math.hypot(sx / N, sy / N), psi: Math.atan2(sy, sx) };
    }
    function step() {
        const d = new Array(N);
        for (let i = 0; i < N; i++) { let s = 0; for (let j = 0; j < N; j++) s += Math.sin(phi[j] - phi[i]); d[i] = omega[i] + (K / N) * s; }
        for (let i = 0; i < N; i++) phi[i] += d[i] * dt;
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const cx = W * 0.36, cy = H * 0.52, R = Math.min(W * 0.30, H * 0.40);
        ctx.strokeStyle = P.faint; ctx.lineWidth = 1; ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        for (let i = 0; i < N; i++) {
            const px = cx + R * Math.cos(phi[i]), py = cy + R * Math.sin(phi[i]);
            ctx.fillStyle = P.navy; ctx.globalAlpha = 0.85; ctx.beginPath(); ctx.arc(px, py, 5, 0, Math.PI * 2); ctx.fill(); ctx.globalAlpha = 1;
        }
        const { r, psi } = order();
        const ex = cx + R * r * Math.cos(psi), ey = cy + R * r * Math.sin(psi);
        ctx.strokeStyle = P.coral; ctx.lineWidth = 3; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(ex, ey); ctx.stroke();
        ctx.fillStyle = P.coral; ctx.beginPath(); ctx.arc(ex, ey, 5, 0, Math.PI * 2); ctx.fill();
        // r バー
        const bx = W * 0.80, bw = 22, bTop = cy - R, bH = 2 * R;
        ctx.fillStyle = P.faint; ctx.fillRect(bx, bTop, bw, bH);
        ctx.fillStyle = r > 0.7 ? P.coral : P.navy; ctx.fillRect(bx, bTop + bH * (1 - r), bw, bH * r);
        ctx.strokeStyle = P.line; ctx.lineWidth = 1; ctx.strokeRect(bx, bTop, bw, bH);
        ctx.fillStyle = P.mid; ctx.font = '12px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('r', bx + bw / 2, bTop - 8); ctx.fillText(r.toFixed(2), bx + bw / 2, bTop + bH + 16);
        return r;
    }
    function setStatus(r) {
        const label = r < 0.3 ? '<b>バラバラ</b>' : (r < 0.7 ? '<b>揃ってきた</b>' : '<b>揃った</b>');
        st.innerHTML = '秩序 r = <b>' + r.toFixed(2) + '</b>（0〜1）／ ' + label
            + '。K を上げると、ある強さを超えたところから、位相の揃う振り子が増えていきます。';
    }
    view.canvas.setAttribute('aria-label', '円周上の結合振動子。結合 K を上げると位相の揃う振動子が増え、中心の秩序変数ベクトル r が伸びる。');
    view.onResize = draw;
    (function loop() { if (host.offsetParent) { step(); setStatus(draw()); } raf = requestAnimationFrame(loop); })();
}

// ============================================================
// 7) 数直線の上の矢印を、掛け算で回す（回転の掛け算 §1・§2・#24）
//    §1 neg-rotation: 3 に −1 を掛けると、0 を中心に 180°回って反対を向く。
//    §2 i-rotation:   1 に i を掛けると 90°ずつ回り、2 回で −1 に着く。
//    ひっくり返るのでなく、回る動きで見せる。
// ============================================================
function mountTurnArrow(host, cfg) {
    const P = PAL();
    const view = makeCanvas(host, 0.72);
    const row = controls(host);
    const st = status(host);
    const R = cfg.range;  // 数直線に出す目盛りの範囲（−R〜R）
    let count = 0;        // 掛けた回数
    let ang = 0;          // 矢印の向き（度・0 が右）
    let anim = null;      // { from, to, t0 }
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    button(row, cfg.btn, () => {
        if (anim) return;
        count += 1;
        const from = ang, to = ang + cfg.step;
        if (reduce) { ang = to; draw(); return; }
        anim = { from, to, t0: performance.now() };
        requestAnimationFrame(tick);
    });
    button(row, tr('最初に戻す', 'Back to the start'), () => { anim = null; count = 0; ang = 0; draw(); });

    function tick(now) {
        if (!anim) return;
        const u = Math.min(1, (now - anim.t0) / (cfg.step * 5));
        const e = u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
        ang = anim.from + (anim.to - anim.from) * e;
        draw();
        if (u < 1) requestAnimationFrame(tick);
        else { ang = anim.to; anim = null; draw(); }
    }

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const cx = W / 2, cy = H / 2;
        const unit = Math.min(W / (2 * R + 1.6), H / (2 * cfg.start + 1.2));
        // 数直線と目盛り
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - unit * (R + 0.5), cy); ctx.lineTo(cx + unit * (R + 0.5), cy); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '12px sans-serif'; ctx.textAlign = 'center';
        for (let n = -R; n <= R; n++) {
            const x = cx + n * unit;
            ctx.beginPath(); ctx.moveTo(x, cy - 4); ctx.lineTo(x, cy + 4); ctx.stroke();
            ctx.fillText(n < 0 ? '−' + (-n) : String(n), x, cy + 18);
        }
        // 回る道筋（円）
        ctx.strokeStyle = P.gold; ctx.lineWidth = 1; ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.arc(cx, cy, cfg.start * unit, 0, Math.PI * 2); ctx.stroke();
        ctx.setLineDash([]);
        // 矢印（0 から先端へ）
        const rad = ang * Math.PI / 180;
        const tx = cx + cfg.start * unit * Math.cos(rad), ty = cy - cfg.start * unit * Math.sin(rad);
        ctx.strokeStyle = P.coral; ctx.fillStyle = P.coral; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(tx, ty); ctx.stroke();
        const hl = 11, a = Math.atan2(ty - cy, tx - cx);
        ctx.beginPath(); ctx.moveTo(tx, ty);
        ctx.lineTo(tx - hl * Math.cos(a - 0.4), ty - hl * Math.sin(a - 0.4));
        ctx.lineTo(tx - hl * Math.cos(a + 0.4), ty - hl * Math.sin(a + 0.4));
        ctx.closePath(); ctx.fill();
        // 数直線の外に出た先端には、その数を添える
        const tip = !anim && cfg.tipLabel ? cfg.tipLabel(count) : '';
        if (tip) {
            ctx.font = '14px sans-serif'; ctx.textAlign = 'left';
            ctx.fillText(tip, tx + 10, ty + (Math.sin(rad) > 0 ? 6 : 4));
        }
        // 中心
        ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(cx, cy, 3.5, 0, Math.PI * 2); ctx.fill();
        if (!anim) st.innerHTML = cfg.status(count);
    }
    view.canvas.setAttribute('aria-label', cfg.aria);
    view.onResize = draw;
    draw();
}
const signed = v => (v < 0 ? '−' + (-v) : String(v));
const times = n => (n === 1 ? 'once' : n === 2 ? 'twice' : n + ' times');
function mountNegRotation(host) {
    mountTurnArrow(host, {
        start: 3, step: 180, range: 4, btn: '× (−1)',
        status: n => EN
            ? (n === 0
                ? 'The number is now <b>3</b>. Press “× (−1)” and the arrow turns around 0.'
                : '3 has been multiplied by −1 <b>' + times(n) + '</b>. The number is now <b>' + signed(n % 2 ? -3 : 3) + '</b>. The arrow has turned <b>'
                  + (n * 180) + ' degrees</b>, and its length from 0 is still 3.')
            : n === 0
            ? 'いまの数は <b>3</b> です。「× (−1)」を押すと、矢印が 0 を中心に回ります。'
            : '3 に −1 を <b>' + n + '</b> 回掛けました。いまの数は <b>' + signed(n % 2 ? -3 : 3) + '</b> です。回した角度は <b>'
              + (n * 180) + ' 度</b>で、0 からの長さは 3 のままです。',
        aria: tr('数直線の上の矢印。−1 を掛けると、矢印が 0 を中心に 180 度回って反対を向く。長さは変わらない。', 'An arrow on the number line. Multiplying by −1 turns the arrow 180 degrees around 0 so that it points the opposite way. Its length does not change.'),
    });
}
function mountIRotation(host) {
    const VAL = ['1', 'i', '−1', '−i'];
    mountTurnArrow(host, {
        start: 1, step: 90, range: 2, btn: '× i',
        tipLabel: n => (n % 2 ? VAL[n % 4] : ''),
        status: n => {
            if (EN) {
                if (n === 0) return 'The number is now <b>1</b>. Press “× i” and the arrow turns 90 degrees around 0.';
                return '1 has been multiplied by i <b>' + times(n) + '</b>. The number is now <b>' + VAL[n % 4] + '</b>, '
                    + (n % 2 ? 'outside the number line' : 'back on the number line') + '. The arrow has turned <b>' + (n * 90) + ' degrees</b>.'
                    + (n === 2 ? ' (Multiplying by i twice gives −1.)' : '');
            }
            if (n === 0) return 'いまの数は <b>1</b> です。「× i」を押すと、矢印が 0 を中心に 90 度回ります。';
            const v = VAL[n % 4];
            const where = n % 2 ? '数直線の外にあります。' : '数直線の上に戻りました。';
            return '1 に i を <b>' + n + '</b> 回掛けました。いまの数は <b>' + v + '</b> で、' + where
                + '回した角度は <b>' + (n * 90) + ' 度</b>です。' + (n === 2 ? '（i を 2 回掛けると −1）' : '');
        },
        aria: tr('数直線の上の矢印。i を掛けると、矢印が 0 を中心に 90 度ずつ回る。1 回で数直線の外（0 の真上）、2 回で −1 に着く。', 'An arrow on the number line. Each multiplication by i turns the arrow 90 degrees around 0. Once takes it outside the number line (straight above 0), and twice takes it to −1.'),
    });
}

// ============================================================
// 8) 実軸と虚軸の平面（回転の掛け算 §3・#24）
//    点を置く（クリック・タップ・ドラッグ）と、横（実軸）と縦（虚軸）の値と、その点の数が出る。
//    「× i」で点が 0 を中心に 90°回る（(a, b) → (−b, a)）。
// ============================================================
function mountComplexPlane(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.8);
    const row = controls(host);
    const st = status(host);
    const N = 3;                 // 目盛りの範囲（−3〜3）
    let a = 2, b = 1;            // 点の横と縦の値（整数）
    let anim = null;             // { r, from, t0, to: [a, b] }
    let dragging = false;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    button(row, '× i', () => {
        if (anim || (a === 0 && b === 0)) return;
        const to = [-b, a];
        if (reduce) { [a, b] = to; draw(); return; }
        anim = { r: Math.hypot(a, b), from: Math.atan2(b, a), t0: performance.now(), to };
        requestAnimationFrame(tick);
    });
    button(row, tr('最初に戻す', 'Back to the start'), () => { anim = null; a = 2; b = 1; draw(); });

    function tick(now) {
        if (!anim) return;
        const u = Math.min(1, (now - anim.t0) / 450);
        draw(anim.from + (Math.PI / 2) * (u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2));
        if (u < 1) requestAnimationFrame(tick);
        else { [a, b] = anim.to; anim = null; draw(); }
    }

    function geom() {
        const { W, H } = view;
        const unit = Math.min(W, H) / (2 * N + 1.6);
        return { cx: W / 2, cy: H / 2, unit };
    }
    function place(ev) {
        if (anim) return;
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy, unit } = geom();
        const clamp = v => Math.max(-N, Math.min(N, Math.round(v)));
        a = clamp((ev.clientX - rect.left - cx) / unit);
        b = clamp(-(ev.clientY - rect.top - cy) / unit);
        draw();
    }
    view.canvas.addEventListener('pointerdown', ev => { dragging = true; place(ev); });
    view.canvas.addEventListener('pointermove', ev => { if (dragging) place(ev); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => view.canvas.addEventListener(t, () => { dragging = false; }));
    view.canvas.style.cursor = 'pointer';

    function numText(x, y) {
        if (x === 0 && y === 0) return '0';
        const re = x === 0 ? '' : signed(x);
        let im = '';
        if (y !== 0) {
            const mag = Math.abs(y) === 1 ? 'i' : Math.abs(y) + 'i';
            im = re === '' ? (y < 0 ? '−' + mag : mag) : (y < 0 ? ' − ' : ' + ') + mag;
        }
        return re + im;
    }

    function draw(angle) {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, unit } = geom();
        // 格子
        ctx.strokeStyle = P.faint; ctx.lineWidth = 1;
        for (let n = -N; n <= N; n++) {
            ctx.beginPath(); ctx.moveTo(cx + n * unit, cy - N * unit); ctx.lineTo(cx + n * unit, cy + N * unit); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(cx - N * unit, cy + n * unit); ctx.lineTo(cx + N * unit, cy + n * unit); ctx.stroke();
        }
        // 実軸（横）と虚軸（縦）
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - unit * (N + 0.5), cy); ctx.lineTo(cx + unit * (N + 0.5), cy);
        ctx.moveTo(cx, cy - unit * (N + 0.5)); ctx.lineTo(cx, cy + unit * (N + 0.5)); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif';
        for (let n = -N; n <= N; n++) {
            if (n === 0) continue;
            ctx.textAlign = 'center'; ctx.fillText(signed(n), cx + n * unit, cy + 15);
            ctx.textAlign = 'right'; ctx.fillText(numText(0, n), cx - 6, cy - n * unit + 4);
        }
        ctx.font = '12px sans-serif'; ctx.fillStyle = P.navy;
        ctx.textAlign = 'right'; ctx.fillText(tr('実軸', 'Real axis'), cx + unit * (N + 0.5), cy + tr(-8, 30));
        ctx.textAlign = 'left'; ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, cy - unit * (N + 0.3));

        // 点の位置（回転中は角度で、止まっているときは整数の値で）
        let px, py;
        if (angle != null) { px = anim.r * Math.cos(angle); py = anim.r * Math.sin(angle); }
        else { px = a; py = b; }
        const x = cx + px * unit, y = cy - py * unit;
        if (angle == null) {
            // 横と縦の軸へ下ろした点線
            ctx.strokeStyle = P.gold; ctx.lineWidth = 1.2; ctx.setLineDash([4, 4]);
            ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, cy); ctx.moveTo(x, y); ctx.lineTo(cx, y); ctx.stroke();
            ctx.setLineDash([]);
        }
        // 0 から点への矢印
        ctx.strokeStyle = P.coral; ctx.fillStyle = P.coral; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, y); ctx.stroke();
        ctx.beginPath(); ctx.arc(x, y, 6, 0, Math.PI * 2); ctx.fill();
        if (angle == null) {
            ctx.font = '14px sans-serif'; ctx.textAlign = 'left';
            ctx.fillText(numText(a, b), x + 10, y - 8);
        }
        ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();

        if (angle == null) {
            st.innerHTML = EN
                ? 'The horizontal value (real axis) is <b>' + signed(a) + '</b> and the vertical value (imaginary axis) is <b>' + signed(b)
                    + '</b>. The number of this point is <b>' + numText(a, b) + '</b>. Press anywhere on the plane and the point moves to the nearest grid point.'
                : '横（実軸）の値は <b>' + signed(a) + '</b>、縦（虚軸）の値は <b>' + signed(b) + '</b> です。この点の数は <b>'
                + numText(a, b) + '</b> です。平面のどこかを押すと、点が、その近くの格子点へ移ります。';
        }
    }
    view.canvas.setAttribute('aria-label', tr('実軸（横）と虚軸（縦）の平面。点を置くと、横と縦の値とその点の数が出る。× i で点が 0 を中心に 90 度回る。', 'The plane of the real axis (horizontal) and the imaginary axis (vertical). Placing a point shows its horizontal and vertical values and the number of the point. × i turns the point 90 degrees around 0.'));
    view.onResize = () => draw();
    draw();
}

// ============================================================
// 9) 地図と山（回転の掛け算 §4・#24）
//    上＝横から見た山、下＝上から見た山（地図）。動かすのは山の高さだけ。
//    横から見た図では高さが変わり、上から見た図は変わらない＝上から見た図では高さはわからない
//    （pjdhiro 2026-11-06「横から見たときは山の高さを変える。上から見た図では高さはわからない」）。
// ============================================================
function mountMapMountain(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.95);
    const row = controls(host);
    const st = status(host);
    let h = 3000;   // 山の高さ（m）
    slider(row, { label: tr('山の高さ', 'Height of the mountain'), min: 500, max: 4000, step: 500, value: h, onInput: v => { h = v; draw(); } });

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const xl = W * 0.06, xr = W * 0.94;                  // 東西の範囲（上下の図で共通）
        const kmToX = km => (xl + xr) / 2 + km * (xr - xl) / 12;
        const px = kmToX(0);
        const R = Math.min((xr - xl) / 12 * 1.6, H * 0.15);  // 山のすその半径（画素）
        // ---- 上: 横から見た山 ----
        const ground = H * 0.44, top = H * 0.10;
        const peak = ground - h * (ground - top) / 4000;
        ctx.font = '12px sans-serif'; ctx.textAlign = 'left';
        ctx.fillStyle = P.mid; ctx.fillText(tr('横から見た山', 'The mountain from the side'), xl, top - 12 > 10 ? top - 12 : 12);
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(xl, ground); ctx.lineTo(xr, ground); ctx.stroke();
        ctx.fillStyle = P.navy; ctx.strokeStyle = P.navy;
        ctx.beginPath(); ctx.moveTo(px - R, ground); ctx.lineTo(px, peak); ctx.lineTo(px + R, ground); ctx.closePath();
        ctx.globalAlpha = 0.12; ctx.fill(); ctx.globalAlpha = 1; ctx.stroke();
        ctx.fillStyle = P.coral; ctx.textAlign = 'center';
        ctx.fillText(tr('高さ ', 'Height ') + h + ' m', px, peak - 8);
        // ---- 下: 上から見た山（地図）----
        const my = H * 0.74, y0 = H * 0.54, y1 = H * 0.94;
        ctx.fillStyle = P.mid; ctx.textAlign = 'left'; ctx.fillText(tr('上から見た山（地図）', 'The mountain from above (a map)'), xl, y0 - 6);
        ctx.strokeStyle = P.line; ctx.lineWidth = 1;
        for (let km = -6; km <= 6; km += 2) {
            const gx = kmToX(km);
            ctx.beginPath(); ctx.moveTo(gx, y0); ctx.lineTo(gx, y1); ctx.stroke();
        }
        for (let i = 0; i <= 4; i++) {
            const gy = y0 + (y1 - y0) * i / 4;
            ctx.beginPath(); ctx.moveTo(xl, gy); ctx.lineTo(xr, gy); ctx.stroke();
        }
        ctx.fillStyle = P.navy; ctx.font = '11px sans-serif';
        ctx.textAlign = 'right'; ctx.fillText(tr('東', 'E'), xr, y1 + 13);
        ctx.textAlign = 'left'; ctx.fillText(tr('西', 'W'), xl, y1 + 13);
        // すそ（円）と、山頂からすそへの尾根
        ctx.strokeStyle = P.navy; ctx.fillStyle = P.navy; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.arc(px, my, R, 0, Math.PI * 2);
        ctx.globalAlpha = 0.12; ctx.fill(); ctx.globalAlpha = 1; ctx.stroke();
        ctx.lineWidth = 0.8;
        for (let t = 0; t < 8; t++) {
            const a = t * Math.PI / 4;
            ctx.beginPath(); ctx.moveTo(px, my); ctx.lineTo(px + R * Math.cos(a), my + R * Math.sin(a)); ctx.stroke();
        }
        // ---- 山頂からまっすぐ下ろした線（上の図から下の図へ）----
        ctx.strokeStyle = P.coral; ctx.lineWidth = 1.5; ctx.setLineDash([4, 3]);
        ctx.beginPath(); ctx.moveTo(px, peak); ctx.lineTo(px, my); ctx.stroke(); ctx.setLineDash([]);
        ctx.fillStyle = P.coral;
        ctx.beginPath(); ctx.arc(px, my, 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = '12px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText(tr('高さはわからない', 'Height cannot be known'), px, my + R + 15 < y1 ? my + R + 15 : y1 - 4);

        st.innerHTML = EN
            ? 'Seen from the side, the height of the mountain is <b>' + h + ' m</b>. The view from above is the same whatever the height, and the height cannot be known from it.'
            : '横から見ると、山の高さは <b>' + h + ' m</b> です。上から見た図は、山をどの高さにしても同じで、高さはわかりません。';
    }
    view.canvas.setAttribute('aria-label', tr('上は横から見た山、下は上から見た山（地図）。山の高さを変えると横から見た図は変わるが、上から見た図は変わらず、高さはわからない。', 'Above, the mountain seen from the side; below, the mountain seen from above (a map). Changing the height changes the view from the side, but the view from above does not change, and the height cannot be known from it.'));
    view.onResize = draw;
    draw();
}

// ============================================================
// 10) 実軸の上で測る（回転の掛け算 §4・#24）
//     長さ 3 の矢印を、実軸から虚軸の向きへ角度スライダーで起こす。
//     実軸の上で測った値（矢印の影）＝長さ × cos（角度）は、真上（90°）で 0 になる（cos 90° = 0 を出す・pjdhiro 2026-11-05）。
// ============================================================
function mountProjectToReal(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.62);
    const row = controls(host);
    const st = status(host);
    const L = 3;
    let deg = 30;
    const sl = slider(row, { label: tr('矢印の角度', 'Angle of the arrow'), min: 0, max: 90, step: 1, value: deg, onInput: v => { deg = v; draw(); } });
    button(row, tr('真上（90 度）', 'Straight up (90 degrees)'), () => { deg = 90; sl.value = 90; draw(); });

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const unit = Math.min(W / 5.2, H / 3.8);
        const cx = W / 2 - unit * 1.4, cy = H - unit * 0.55;
        // 軸と目盛り
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - unit * 0.6, cy); ctx.lineTo(cx + unit * 3.6, cy);
        ctx.moveTo(cx, cy + unit * 0.3); ctx.lineTo(cx, cy - unit * 3.3); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        for (let n = 1; n <= 3; n++) {
            ctx.beginPath(); ctx.moveTo(cx + n * unit, cy - 4); ctx.lineTo(cx + n * unit, cy + 4); ctx.stroke();
            ctx.fillText(String(n), cx + n * unit, cy + 16);
            ctx.textAlign = 'right'; ctx.fillText(n === 1 ? 'i' : n + 'i', cx - 6, cy - n * unit + 4); ctx.textAlign = 'center';
        }
        ctx.font = '12px sans-serif'; ctx.fillStyle = P.navy;
        ctx.textAlign = 'right'; ctx.fillText(tr('実軸', 'Real axis'), cx + unit * 3.6, cy - 8);
        ctx.textAlign = 'left'; ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, Math.max(14, cy - unit * 3.2));
        const r = deg * Math.PI / 180;
        const a = L * Math.cos(r), b = L * Math.sin(r);
        const x = cx + a * unit, y = cy - b * unit;
        // 真上から実軸へ下ろした点線と、実軸の上の影
        ctx.strokeStyle = P.gold; ctx.lineWidth = 1.2; ctx.setLineDash([4, 4]);
        ctx.beginPath(); ctx.moveTo(x, y); ctx.lineTo(x, cy); ctx.stroke(); ctx.setLineDash([]);
        ctx.strokeStyle = P.gold; ctx.lineWidth = 6; ctx.globalAlpha = 0.7;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, cy); ctx.stroke(); ctx.globalAlpha = 1;
        // 矢印
        ctx.strokeStyle = P.coral; ctx.fillStyle = P.coral; ctx.lineWidth = 3;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(x, y); ctx.stroke();
        const hl = 11, ang = Math.atan2(y - cy, x - cx);
        ctx.beginPath(); ctx.moveTo(x, y);
        ctx.lineTo(x - hl * Math.cos(ang - 0.4), y - hl * Math.sin(ang - 0.4));
        ctx.lineTo(x - hl * Math.cos(ang + 0.4), y - hl * Math.sin(ang + 0.4));
        ctx.closePath(); ctx.fill();
        ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();

        const fmt = v => (Math.abs(v) < 0.05 ? '0' : v.toFixed(1));
        st.innerHTML = tr('実軸の上で測った値は 3 × cos ', 'Measured on the real axis, the value is 3 × cos ') + deg + tr(' 度 ', '° ') + (deg === 0 || deg === 60 || deg === 90 ? '=' : '≈') + ' <b>' + fmt(a) + tr('</b> です。', '</b>.')
            + (deg === 90 ? tr('矢印は虚軸の上の 3i で、cos 90 度 = 0 です。', ' The arrow is 3i on the imaginary axis, and cos 90° = 0.') : '');
    }
    view.canvas.setAttribute('aria-label', tr('長さ 3 の矢印を実軸から虚軸の向きへ起こす。実軸の上で測った値は小さくなり、真上の 90 度で 0 になる。', 'An arrow of length 3 is raised from the real axis toward the imaginary axis. The value measured on the real axis gets smaller and becomes 0 at 90 degrees, straight up.'));
    view.onResize = draw;
    draw();
}

// ============================================================
// いろんな引き算（前提知識・欠損駆動思考の引き算の章）
// 虚軸が関わる二つ（根が重なる 0・720 度）は、ひとりでに動き（アニメ）、つまみで自分でも動かせる。
// 大きさの差と差の大きさは、回さない数直線の図（素朴な引き算・pjdhiro 2026-11-12）。
// つまみに触ると止まり、「動かす」でまた動く。動きを減らす設定の環境では、最初から止めておく。
// 画面の外にあるあいだは動かさない（IntersectionObserver）。
// ============================================================
function autoPlay(host, row, { period, onFrame }) {
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    let playing = !reduce, visible = true, t0 = null, phase = 0, raf = 0;
    const btn = button(row, playing ? tr('止める', 'Stop') : tr('動かす', 'Move'), () => { playing ? stop() : play(); });
    function frame(now) {
        raf = 0;
        if (!playing || !visible) return;
        if (t0 == null) t0 = now - phase * period;
        phase = ((now - t0) / period) % 1;
        onFrame(phase);
        raf = requestAnimationFrame(frame);
    }
    function play() { playing = true; t0 = null; btn.textContent = tr('止める', 'Stop'); if (!raf) raf = requestAnimationFrame(frame); }
    function stop() { playing = false; btn.textContent = tr('動かす', 'Move'); }
    if (typeof IntersectionObserver !== 'undefined') {
        new IntersectionObserver(es => {
            visible = es.some(e => e.isIntersecting);
            if (visible && playing && !raf) { t0 = null; raf = requestAnimationFrame(frame); }
        }).observe(host);
    }
    if (playing) raf = requestAnimationFrame(frame);
    return { stop, setPhase(p) { phase = p; } };
}
function drawPlaneAxes(ctx, P, cx, cy, unit, N, labels) {
    ctx.strokeStyle = P.faint; ctx.lineWidth = 1;
    for (let n = -N; n <= N; n++) {
        ctx.beginPath(); ctx.moveTo(cx + n * unit, cy - N * unit); ctx.lineTo(cx + n * unit, cy + N * unit); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx - N * unit, cy + n * unit); ctx.lineTo(cx + N * unit, cy + n * unit); ctx.stroke();
    }
    ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
    ctx.beginPath(); ctx.moveTo(cx - unit * (N + 0.4), cy); ctx.lineTo(cx + unit * (N + 0.4), cy);
    ctx.moveTo(cx, cy - unit * (N + 0.4)); ctx.lineTo(cx, cy + unit * (N + 0.4)); ctx.stroke();
    ctx.fillStyle = P.mid; ctx.font = '11px sans-serif';
    labels.forEach(n => {
        ctx.textAlign = 'center'; ctx.fillText(signed(n), cx + n * unit, cy + 15);
        ctx.textAlign = 'right'; ctx.fillText((n < 0 ? '−' : '') + (Math.abs(n) === 1 ? '' : Math.abs(n)) + 'i', cx - 6, cy - n * unit + 4);
    });
    ctx.font = '12px sans-serif'; ctx.fillStyle = P.navy;
    ctx.textAlign = 'right'; ctx.fillText(tr('実軸', 'Real axis'), cx + unit * (N + 0.4), cy - 8);
    ctx.textAlign = 'left'; ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, cy - unit * (N + 0.2));
}
function drawArrow(ctx, x0, y0, x1, y1, color, w = 2.5) {
    ctx.strokeStyle = color; ctx.fillStyle = color; ctx.lineWidth = w;
    ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); ctx.stroke();
    const len = Math.hypot(x1 - x0, y1 - y0);
    if (len < 4) return;
    const hl = 10, ang = Math.atan2(y1 - y0, x1 - x0);
    ctx.beginPath(); ctx.moveTo(x1, y1);
    ctx.lineTo(x1 - hl * Math.cos(ang - 0.4), y1 - hl * Math.sin(ang - 0.4));
    ctx.lineTo(x1 - hl * Math.cos(ang + 0.4), y1 - hl * Math.sin(ang + 0.4));
    ctx.closePath(); ctx.fill();
}
// 拍（0〜1）を、止まる所のある値の動きに直す。pts は [拍, 値] の並び。間はなめらかにつなぐ
function keyframes(p, pts) {
    for (let k = 1; k < pts.length; k++) {
        const [p0, v0] = pts[k - 1], [p1, v1] = pts[k];
        if (p <= p1) { const u = p1 > p0 ? (p - p0) / (p1 - p0) : 1; const e = u * u * (3 - 2 * u); return v0 + (v1 - v0) * e; }
    }
    return pts[pts.length - 1][1];
}

// 大きさの差と、差の大きさ：右へ 3 の矢印と、0 のまわりを回る長さ 3 の矢印
function mountMagnitudeVsDifference(host) {
    // 数直線の上の素朴な引き算。回さない。右へ 3 の矢印と、もう一本（はじめは左へ 3）を並べ、
    // 「先に大きさにしてから引く」と「先に引いてから大きさにする」を上下に並べて見せる。
    const P = PAL();
    const view = makeCanvas(host, 0.62);
    const row = controls(host);
    const st = status(host);
    let b = -3;
    slider(row, { label: tr('もう一本の矢印の先', 'Tip of the other arrow'), min: -4, max: 4, value: b, onInput: v => { b = v; draw(); } });
    function line(ctx, x0, x1, y, unit, cx) {
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(x0, y); ctx.lineTo(x1, y); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        for (let n = -4; n <= 4; n++) {
            const x = cx + n * unit;
            if (x < x0 - 1 || x > x1 + 1) continue;
            ctx.beginPath(); ctx.moveTo(x, y - 4); ctx.lineTo(x, y + 4); ctx.stroke();
            ctx.fillText(signed(n), x, y + 16);
        }
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const unit = W / 10.5, cx = W / 2;
        const y1 = H * 0.24;
        const big = (t, x, y, c) => { ctx.fillStyle = c; ctx.font = '13px sans-serif'; ctx.textAlign = 'left'; ctx.fillText(t, x, y); };
        // 上：二本の矢印
        line(ctx, cx - 4.4 * unit, cx + 4.4 * unit, y1, unit, cx);
        drawArrow(ctx, cx, y1 - 12, cx + 3 * unit, y1 - 12, P.navy, 3);
        drawArrow(ctx, cx, y1 - 26, cx + b * unit, y1 - 26, P.coral, 3);
        big(tr('二本の矢印：3 と ', 'Two arrows: 3 and ') + signed(b), cx - 4.4 * unit, H * 0.07, P.ink);
        // 中：先に大きさにしてから引く＝0 から測った長さどうしの差（向きは消える）
        const x0 = cx - 4.4 * unit, ym = H * 0.52;
        big(tr('① 先に大きさにしてから引く：3 − ', '① sizes first, then subtract: 3 − ') + Math.abs(b) + ' = ' + (3 - Math.abs(b)), x0, ym - 26, P.ink);
        ctx.strokeStyle = P.navy; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.moveTo(x0, ym - 10); ctx.lineTo(x0 + 3 * unit, ym - 10); ctx.stroke();
        ctx.strokeStyle = P.coral;
        ctx.beginPath(); ctx.moveTo(x0, ym); ctx.lineTo(x0 + Math.abs(b) * unit, ym); ctx.stroke();
        // 下：先に引いてから大きさにする＝数直線の上の、二本の先どうしの距離
        const yb = H * 0.84;
        big(tr('② 先に引いてから大きさにする：|3 − (', '② subtract first, then size: |3 − (') + signed(b) + ')| = ' + Math.abs(3 - b), x0, yb - 30, P.gold);
        line(ctx, cx - 4.4 * unit, cx + 4.4 * unit, yb, unit, cx);
        const lo = Math.min(3, b), hi = Math.max(3, b);
        ctx.strokeStyle = P.gold; ctx.lineWidth = 6; ctx.globalAlpha = 0.8;
        ctx.beginPath(); ctx.moveTo(cx + lo * unit, yb - 10); ctx.lineTo(cx + hi * unit, yb - 10); ctx.stroke(); ctx.globalAlpha = 1;
        let msg = '① 先に大きさにしてから引くと <b>' + (3 - Math.abs(b)) + '</b>、② 先に引いてから大きさにすると <b>' + Math.abs(3 - b) + '</b> です。';
        if (b === -3) msg += '右へ 3 と左へ 3 は、長さが同じなので大きさの差は 0 ですが、向きが反対なので、先どうしは 6 離れています。';
        else if (b === 3) msg += '二本が同じ向き・同じ長さなら、どちらの順でも 0 です。';
        if (EN) {
            msg = '① Turned into sizes first and then subtracted: <b>' + signed(3 - Math.abs(b)) + '</b>. ② Subtracted first and then turned into a size: <b>' + Math.abs(3 - b) + '</b>.';
            if (b === -3) msg += ' 3 to the right and 3 to the left have the same length, so the difference of sizes is 0, but their directions are opposite, so the tips are 6 apart.';
            else if (b === 3) msg += ' When the two have the same direction and the same length, it is 0 in either order.';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('数直線の上に、右へ 3 の矢印ともう一本の矢印を並べる。上の段は二本の矢印、中の段は先に大きさにしてから引いた差（長さどうしの差）、下の段は先に引いてから大きさにした差（二本の先どうしの距離）。右へ 3 と左へ 3 では、中の段が 0、下の段が 6。',
        'On the number line, an arrow of 3 to the right and one other arrow are lined up. The top row is the two arrows; the middle row is the difference when they are turned into sizes first and then subtracted (the difference of the lengths); the bottom row is the difference when they are subtracted first and then turned into a size (the distance between the two tips). For 3 to the right and 3 to the left, the middle row is 0 and the bottom row is 6.'));
    view.onResize = draw;
    draw();
}

// 二乗した姿と根：x が 4 から 0 を通って −4 へ動くとき、2 乗して x になる二つの根の動き
function mountRootsMerge(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.75);
    const row = controls(host);
    const st = status(host);
    const N = 4;
    let x = 4;
    const play = autoPlay(host, row, { period: 8000, onFrame: p => {
        x = Math.round(keyframes(p, [[0, 4], [0.05, 4], [0.22, 0], [0.32, 0], [0.48, -4], [0.55, -4], [0.72, 0], [0.82, 0], [1, 4]]) * 100) / 100; input.value = x; draw();
    } });
    const input = slider(row, { label: 'x', min: -4, max: 4, step: 0.01, value: x, onInput: v => { play.stop(); x = v; draw(); } });
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const unit = Math.min(W, H) / (2 * N + 1.6), cx = W / 2, cy = H / 2;
        drawPlaneAxes(ctx, P, cx, cy, unit, N, [-4, -2, 2, 4]);
        // x（金の四角の枠。根の点に重なっても見えるよう、枠で大きめに描く）
        ctx.strokeStyle = P.gold; ctx.lineWidth = 2.5;
        ctx.strokeRect(cx + x * unit - 11, cy - 11, 22, 22);
        ctx.fillStyle = P.gold; ctx.font = '13px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('x', cx + x * unit, cy + 30);
        // 二つの根
        const s = Math.sqrt(Math.abs(x));
        const roots = x >= 0 ? [[s, 0], [-s, 0]] : [[0, s], [0, -s]];
        ctx.fillStyle = P.coral;
        roots.forEach(([a, b]) => { ctx.beginPath(); ctx.arc(cx + a * unit, cy - b * unit, 7, 0, Math.PI * 2); ctx.fill(); });
        if (Math.abs(x) < 0.005) {   // 二つの根が重なっている印：二重の輪と「×2」（x がちょうど 0 のときだけ）
            ctx.strokeStyle = P.coral; ctx.lineWidth = 1.5;
            ctx.beginPath(); ctx.arc(cx, cy, 15, 0, Math.PI * 2); ctx.stroke();
            ctx.fillStyle = P.coral; ctx.font = 'bold 13px sans-serif'; ctx.textAlign = 'left';
            ctx.fillText(tr('根 ×2', 'root ×2'), cx + 18, cy - 16);
        }
        // x はつまみと同じ 0.01 の細かさで出し、丸めた根には「約」を付ける
        const f2 = v => (v < 0 ? '−' : '') + Math.abs(v).toFixed(2).replace(/\.?0+$/, '');
        const exact = v => Math.abs(Math.round(v * 100) / 100 - v) < 1e-9;
        const re = v => (exact(v) ? '' : tr('約 ', 'about ')) + f2(v);
        const im = v => (exact(v) ? '' : tr('約 ', 'about ')) + (Math.abs(Math.abs(v) - 1) < 1e-9 ? (v < 0 ? '−' : '') : f2(v)) + 'i';
        const xs = f2(x);
        let msg;
        if (Math.abs(x) < 0.005) msg = 'x は 0 です。二つの根は 0 で一つに重なっています（二重根）。二つの根が重なるのは、ここだけです。';
        else if (x > 0) msg = 'x は ' + xs + ' です。2 乗して x になる二つの根は、' + re(s) + ' と ' + re(-s) + ' で、実軸の上にあります。';
        else msg = 'x は ' + xs + ' です。二つの根は ' + im(s) + ' と ' + im(-s) + ' で、虚軸の上にあります。実軸の向きの値は 0 です。';
        if (EN) {
            if (Math.abs(x) < 0.005) msg = 'x is 0. The two roots coincide as one at 0 (a <b>double root</b>). This is the only place where the two roots coincide.';
            else if (x > 0) msg = 'x is ' + xs + '. The two roots that become x when squared are ' + re(s) + ' and ' + re(-s) + ', <b>on the real axis</b>.';
            else msg = 'x is ' + xs + '. The two roots are ' + im(s) + ' and ' + im(-s) + ', <b>on the imaginary axis</b>. Their value in the direction of the real axis is 0.';
        }
        st.innerHTML = msg.replace(/(二重根|実軸の上|虚軸の上)/, '<b>$1</b>');
    }
    view.canvas.setAttribute('aria-label', tr('x（金の四角）が実軸の上を 4 から −4 へ動く。2 乗して x になる二つの根（赤の点）は、x が正なら実軸の上、0 で一つに重なり、負なら虚軸の上に分かれる。',
        'x (the gold square) moves on the real axis from 4 to −4. The two roots that become x when squared (the red points) are on the real axis when x is positive, coincide as one at 0, and move apart on the imaginary axis when x is negative.'));
    view.onResize = draw;
    draw();
}

// 一周しても戻らない：x を 0 のまわりに二周させると、根は一周する（720 度で戻る）
function mountRoot720(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.75);
    const row = controls(host);
    const st = status(host);
    const N = 4;
    let deg = 0, around = true;   // around＝0 を囲む輪
    const play = autoPlay(host, row, { period: 12000, onFrame: p => { deg = Math.round(keyframes(p, [[0, 0], [0.04, 0], [0.4, 360], [0.5, 360], [0.86, 720], [1, 720]])); input.value = deg; draw(); } });
    const input = slider(row, { label: tr('x を 0 のまわりに回した角度（度）', 'Turn of x (°)'), min: 0, max: 720, value: deg, onInput: v => { play.stop(); deg = v; draw(); } });
    const sliderLabel = input.previousSibling;
    const mode = button(row, tr('0 を囲まない輪にする', 'Use a ring that does not enclose 0'), () => {
        around = !around;
        mode.textContent = around ? tr('0 を囲まない輪にする', 'Use a ring that does not enclose 0') : tr('0 を囲む輪にする', 'Use a ring that encloses 0');
        sliderLabel.textContent = around ? tr('x を 0 のまわりに回した角度（度）', 'Turn of x (°)') : tr('x が輪の上を進んだ角度（度）', 'x on the ring (°)');
        draw();
    });
    // x と、2 から出発して追いかけた根
    function at(dg) {
        const t = dg * Math.PI / 180;
        if (around) return { x: [4 * Math.cos(t), 4 * Math.sin(t)], r: [2 * Math.cos(t / 2), 2 * Math.sin(t / 2)] };
        const xr = 3 + 1.5 * Math.cos(t - Math.PI), xi = 1.5 * Math.sin(t - Math.PI);   // 中心 3・半径 1.5（0 を囲まない）。1.5 から出発
        const m = Math.hypot(xr, xi), a = Math.atan2(xi, xr) / 2;                      // 実部が正なので、いつもの √ で途切れない
        return { x: [xr, xi], r: [Math.sqrt(m) * Math.cos(a), Math.sqrt(m) * Math.sin(a)] };
    }
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const unit = Math.min(W, H) / (2 * N + 1.6), cx = W / 2, cy = H / 2;
        drawPlaneAxes(ctx, P, cx, cy, unit, N, [-4, -2, 2, 4]);
        const X = (v) => cx + v[0] * unit, Y = (v) => cy - v[1] * unit;
        // x の輪と、根の跡
        ctx.strokeStyle = P.gold; ctx.globalAlpha = 0.35; ctx.lineWidth = 1.5;
        ctx.beginPath();
        for (let d = 0; d <= 360; d += 4) { const p = at(d).x; d === 0 ? ctx.moveTo(X(p), Y(p)) : ctx.lineTo(X(p), Y(p)); }
        ctx.stroke(); ctx.globalAlpha = 1;
        ctx.strokeStyle = P.coral; ctx.lineWidth = 2.5; ctx.globalAlpha = 0.55;
        ctx.beginPath();
        for (let d = 0; d <= deg; d += 3) { const p = at(d).r; d === 0 ? ctx.moveTo(X(p), Y(p)) : ctx.lineTo(X(p), Y(p)); }
        ctx.stroke(); ctx.globalAlpha = 1;
        const { x, r } = at(deg);
        // もう一方の根（白抜き）と、追いかけた根（塗り）
        ctx.strokeStyle = P.coral; ctx.lineWidth = 2;
        ctx.beginPath(); ctx.arc(X([-r[0], -r[1]]), Y([-r[0], -r[1]]), 7, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = P.coral; ctx.beginPath(); ctx.arc(X(r), Y(r), 7, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = P.gold; ctx.fillRect(X(x) - 6, Y(x) - 6, 12, 12);
        ctx.font = '13px sans-serif'; ctx.textAlign = 'left'; ctx.fillText('x', X(x) + 9, Y(x) - 8);
        ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();
        let msg = around ? 'x（金の四角）を、4 から出発して 0 のまわりに ' + deg + ' 度回しました。' : 'x（金の四角）は 1.5 から出発し、0 を囲まない輪（中心 3・半径 1.5）の上を ' + deg + ' 度進みました。';
        if (around) {
            msg += '追いかけた根（赤の点）は、その半分の ' + (deg / 2) + ' 度だけ回っています。';
            if (deg === 360) msg += '一周したところで、根は 2 でなく <b>−2</b>、もう一方の根になっています。';
            else if (deg === 720) msg += '二周（<b>720 度</b>）で、ようやく 2 に戻りました。';
            else if (deg > 0 && deg < 720) msg += deg < 360 ? '一周すると、どこに着くでしょう。' : '通算 720 度まで回すと、2 に戻ります。';
        } else {
            msg += '追いかけた根（赤の点）は約 1.2 から出て、小さな輪を描きます。' + (deg >= 360 ? '輪の内側に 0 が無いので、<b>一周で元の根に戻ります</b>。' : '輪の内側に 0 が無いので、一周すると元の根に戻ります。');
        }
        if (EN) {
            if (around) {
                msg = 'x (the gold square), started from 4, has been turned ' + deg + (deg === 1 ? ' degree' : ' degrees') + ' around 0. The root being followed (the red point) has turned only half of that, ' + (deg / 2) + (deg === 2 ? ' degree.' : ' degrees.');
                if (deg === 360) msg += ' After one turn the root is not 2 but <b>−2</b>: it has become the other root.';
                else if (deg === 720) msg += ' With two turns (<b>720 degrees</b>) it is at last back at 2.';
                else if (deg > 0 && deg < 720) msg += deg < 360 ? ' Where does it arrive after one turn?' : ' Turned to 720 degrees in all, it comes back to 2.';
            } else {
                msg = 'x (the gold square), started from 1.5, has advanced ' + deg + (deg === 1 ? ' degree' : ' degrees') + ' on a ring that does not enclose 0 (center 3, radius 1.5). The root being followed (the red point) sets out from about 1.2 and draws a small ring. '
                    + (deg >= 360 ? '0 is not inside the ring, so <b>after one turn it is back at the original root</b>.' : '0 is not inside the ring, so after one turn it comes back to the original root.');
            }
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('x（金の四角）を 4 から出発させて 0 のまわりに回すと、2 乗して x になる根（赤の点）は 2 から出発して半分の角度だけ回る。一周で根はもう一方の根 −2 になり、二周（720 度）で 2 に戻る。0 を囲まない輪（中心 3・半径 1.5）では、根は約 1.2 から出て小さな輪を描き、一周で戻る。',
        'When x (the gold square) starts from 4 and is turned around 0, the root that becomes x when squared (the red point) starts from 2 and turns through only half the angle. After one turn the root has become the other root, −2, and after two turns (720 degrees) it is back at 2. On a ring that does not enclose 0 (center 3, radius 1.5), the root sets out from about 1.2, draws a small ring, and comes back after one turn.'));
    view.onResize = draw;
    draw();
}

// ============================================================
// 代数学の基本定理（reader/fundamental-theorem-of-algebra.html・#204）
// 共通：数を「a + bi」の字にする（小数は d 桁まで〔既定 2〕・末尾の 0 を落とす）
// ============================================================
function ftaNum(v, d = 2) {
    const m = Math.pow(10, d);
    const r = Math.round(v * m) / m;
    const t = Math.abs(r) < 1e-9 ? 0 : r;
    return String(t);
}
// 距離などの正の量：丸めて 0 になるときは「0.005 未満」と書き、ちょうど 0 に見せない
function ftaPos(v) {
    if (v > 1e-12 && Math.abs(Math.round(v * 100)) === 0) return tr('0.005 未満', 'under 0.005');
    return ftaNum(v);
}
// 丸めで変わる値には「約」を付ける
function ftaApprox(v, d = 2) {
    const s = ftaNum(v, d);
    return Math.abs(+s - v) > 1e-9 ? tr('約 ', 'about ') + s : s;
}
function ftaSup(n) {
    const d = '⁰¹²³⁴⁵⁶⁷⁸⁹';
    return String(n).split('').map(c => d[+c]).join('');
}
function ftaComplex(re, im, d = 2) {
    const m = Math.pow(10, d);
    const R = Math.round(re * m) / m, I = Math.round(im * m) / m;
    const r0 = Math.abs(R) < 1e-9, i0 = Math.abs(I) < 1e-9;
    if (r0 && i0) return '0';
    const rs = r0 ? '' : signed(+ftaNum(R, d));
    let is = '';
    if (!i0) {
        const mag = Math.abs(I) === 1 ? 'i' : ftaNum(Math.abs(I), d) + 'i';
        is = rs === '' ? (I < 0 ? '−' + mag : mag) : (I < 0 ? ' − ' : ' + ') + mag;
    }
    return rs + is;
}

// 1) x を決めると、x² + 1 がどこに来るか
//    平面をクリックして x（金の四角）を決める（0.25 刻み・±1.5 まで）。x²（白抜き）と x² + 1（赤）を出す。
//    x² + 1 が 0 になるのは x = i と x = −i だけ。「数直線の上を動かす」で x を実軸の上で −1.5 → 1.5 と動かし、
//    x² + 1 が 1〜3.25 の上を行き来して 0 に届かないことを跡で見せる。
function mountFtaSquarePlusOne(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.8);
    const row = controls(host);
    const st = status(host);
    const N = 3.5;           // 描く範囲（−3.5〜3.5）
    const LIM = 1.5;         // x を置ける範囲
    let a = 1, b = 0;        // x = a + bi
    let sweep = null;        // { t0 }
    let trail = [];          // 動かしたときの x² + 1 の跡
    let dragging = false;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    const setX = (re, im) => { sweep = null; trail = []; a = re; b = im; draw(); };
    button(row, 'x = 1', () => setX(1, 0));
    button(row, 'x = i', () => setX(0, 1));
    button(row, 'x = −i', () => setX(0, -1));
    button(row, tr('数直線の上を動かす', 'Move along the number line'), () => {
        trail = [];
        b = 0;
        if (reduce) {
            for (let k = 0; k <= 60; k++) { const t = -LIM + 2 * LIM * k / 60; trail.push([t * t + 1, 0]); }
            a = LIM; draw(); return;
        }
        sweep = { t0: performance.now() };
        requestAnimationFrame(tick);
    });

    function tick(now) {
        if (!sweep) return;
        const u = Math.min(1, (now - sweep.t0) / 3000);
        a = -LIM + 2 * LIM * u;
        b = 0;
        trail.push([a * a + 1, 0]);
        draw();
        if (u < 1) requestAnimationFrame(tick);
        else { sweep = null; a = LIM; draw(); }
    }

    function geom() {
        const { W, H } = view;
        const unit = Math.min(W, H) / (2 * N + 0.6);
        return { cx: W / 2, cy: H / 2, unit };
    }
    function place(ev) {
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy, unit } = geom();
        const snap = v => Math.max(-LIM, Math.min(LIM, Math.round(v * 4) / 4));
        sweep = null; trail = [];
        a = snap((ev.clientX - rect.left - cx) / unit);
        b = snap(-(ev.clientY - rect.top - cy) / unit);
        draw();
    }
    view.canvas.addEventListener('pointerdown', ev => { dragging = true; place(ev); });
    view.canvas.addEventListener('pointermove', ev => { if (dragging) place(ev); });
    ['pointerup', 'pointercancel', 'pointerleave'].forEach(t => view.canvas.addEventListener(t, () => { dragging = false; }));
    view.canvas.style.cursor = 'pointer';

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, unit } = geom();
        const X = p => cx + p[0] * unit, Y = p => cy - p[1] * unit;
        const inView = p => Math.abs(p[0]) <= N && Math.abs(p[1]) <= N;
        // 格子
        ctx.strokeStyle = P.faint; ctx.lineWidth = 1;
        for (let n = -3; n <= 3; n++) {
            ctx.beginPath(); ctx.moveTo(cx + n * unit, cy - N * unit); ctx.lineTo(cx + n * unit, cy + N * unit); ctx.stroke();
            ctx.beginPath(); ctx.moveTo(cx - N * unit, cy + n * unit); ctx.lineTo(cx + N * unit, cy + n * unit); ctx.stroke();
        }
        // 数直線（実軸）は太く、虚軸は細く
        ctx.strokeStyle = P.mid; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(cx - N * unit, cy); ctx.lineTo(cx + N * unit, cy); ctx.stroke();
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(cx, cy - N * unit); ctx.lineTo(cx, cy + N * unit); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif';
        for (let n = -3; n <= 3; n++) {
            if (n === 0) continue;
            ctx.textAlign = 'center'; ctx.fillText(signed(n), cx + n * unit, cy + 15);
            ctx.textAlign = 'right'; ctx.fillText(ftaComplex(0, n), cx - 6, cy - n * unit + 4);
        }
        ctx.font = '12px sans-serif'; ctx.fillStyle = P.navy;
        ctx.textAlign = 'left'; ctx.fillText(tr('数直線（実軸）', 'Number line (real)'), cx - N * unit, cy + 30);
        ctx.textAlign = 'left'; ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, cy - (N - 0.2) * unit);
        // 0 の的
        ctx.strokeStyle = P.ink; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.arc(cx, cy, 9, 0, Math.PI * 2); ctx.stroke();
        // 跡
        if (trail.length > 1) {
            ctx.strokeStyle = P.coral; ctx.globalAlpha = 0.35; ctx.lineWidth = 6; ctx.lineCap = 'round';
            ctx.beginPath(); ctx.moveTo(X(trail[0]), Y(trail[0]));
            trail.forEach(p => ctx.lineTo(X(p), Y(p)));
            ctx.stroke(); ctx.globalAlpha = 1; ctx.lineCap = 'butt';
        }
        const sq = [a * a - b * b, 2 * a * b];
        const v = [sq[0] + 1, sq[1]];
        // x² から x² + 1 へ（右へ 1）
        if (inView(sq) && inView(v)) {
            ctx.strokeStyle = P.coral; ctx.lineWidth = 1.2; ctx.setLineDash([4, 4]);
            ctx.beginPath(); ctx.moveTo(X(sq), Y(sq)); ctx.lineTo(X(v), Y(v)); ctx.stroke(); ctx.setLineDash([]);
        }
        // 図の外へ出た点は、縁に小さな三角で向きを示す
        function edgeMark(p, filled) {
            const k = N / Math.max(Math.abs(p[0]), Math.abs(p[1]));
            const q = [p[0] * k, p[1] * k];
            const ang = Math.atan2(-(p[1]), p[0]);
            const x = X(q), y = Y(q);
            ctx.save(); ctx.translate(x, y); ctx.rotate(ang);
            ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(-11, -6); ctx.lineTo(-11, 6); ctx.closePath();
            ctx.fillStyle = P.coral; ctx.strokeStyle = P.coral; ctx.lineWidth = 1.5;
            if (filled) ctx.fill(); else ctx.stroke();
            ctx.restore();
        }
        ctx.font = '13px sans-serif'; ctx.textAlign = 'left';
        if (inView(sq)) {
            ctx.strokeStyle = P.coral; ctx.lineWidth = 2;
            ctx.beginPath(); ctx.arc(X(sq), Y(sq), 6, 0, Math.PI * 2); ctx.stroke();
            ctx.fillStyle = P.coral; ctx.textAlign = 'right'; ctx.fillText('x²', X(sq) - 8, Y(sq) + 16); ctx.textAlign = 'left';
        } else edgeMark(sq, false);
        if (inView(v)) {
            ctx.fillStyle = P.coral;
            ctx.beginPath(); ctx.arc(X(v), Y(v), 6.5, 0, Math.PI * 2); ctx.fill();
            ctx.fillText('x² + 1', X(v) + 9, Y(v) - 8);
        } else edgeMark(v, true);
        // x
        const xp = [a, b];
        ctx.fillStyle = P.gold; ctx.fillRect(X(xp) - 6, Y(xp) - 6, 12, 12);
        ctx.fillText('x', X(xp) - 16, Y(xp) - 8);

        const xs = ftaComplex(a, b, 4), s2 = ftaComplex(sq[0], sq[1], 4), vs = ftaComplex(v[0], v[1], 4);
        let msg = 'x = <b>' + xs + '</b> のとき、x² = ' + s2 + '、x² + 1 = <b>' + vs + '</b> です。';
        const zero = Math.abs(v[0]) < 1e-9 && Math.abs(v[1]) < 1e-9;
        if (sweep) msg = 'x を数直線の上で動かしています。x² + 1（赤の跡）は 1 より左へ行きません。';
        else if (zero) msg += '<b>0 になりました。x = ' + xs + ' は答えです。</b>';
        else if (b === 0) msg += trail.length ? 'x を数直線の上で −1.5 から 1.5 まで動かしても、x² + 1 は 1 から 3.25 のあいだにあり、0 に届きませんでした。' : 'x が数直線の上にあるあいだは、x² + 1 は 1 以上で、0 に届きません。';
        else msg += '0 からの距離は ' + ftaApprox(Math.hypot(v[0], v[1])) + ' です。';
        if (!sweep) msg += ' 平面をクリックすると、x がその近くの点（横も縦も −1.5 から 1.5 まで・0.25 刻み）へ移ります。';
        if (EN) {
            msg = 'When x = <b>' + xs + '</b>, x² = ' + s2 + ' and x² + 1 = <b>' + vs + '</b>.';
            if (sweep) msg = 'x is being moved on the number line. x² + 1 (the red trail) does not go to the left of 1.';
            else if (zero) msg += ' <b>It has become 0. x = ' + xs + ' is an answer.</b>';
            else if (b === 0) msg += trail.length ? ' Even when x is moved on the number line from −1.5 to 1.5, x² + 1 stays between 1 and 3.25 and did not reach 0.' : ' As long as x is on the number line, x² + 1 is 1 or more and does not reach 0.';
            else msg += ' Its distance from 0 is ' + ftaApprox(Math.hypot(v[0], v[1])) + '.';
            if (!sweep) msg += ' Click the plane, and x moves to a point near there (from −1.5 to 1.5 both horizontally and vertically, in steps of 0.25).';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('平面をクリックして x（金の四角）を決めると、x²（白抜きの赤）と x² + 1（赤の点）が出る。x が数直線の上にあると x² + 1 は 1 以上で 0 に届かない。x = i と x = −i のとき x² + 1 は 0 になる。',
        'Click the plane to choose x (the gold square), and x² (the hollow red ring) and x² + 1 (the red point) appear. When x is on the number line, x² + 1 is 1 or more and does not reach 0. When x = i and when x = −i, x² + 1 becomes 0.'));
    view.onResize = draw;
    draw();
}

// 2) zⁿ = 1 の答えは、円を n 等分する
//    n（1〜12）の答えを円の上に出す。円の点をクリックして一つ選び（金）、「n 回掛ける」で 1 にその点を一回ずつ掛けて、
//    同じ角度ずつ回って n 回で 1 に戻るのを見せる。数直線の上に残る答えは、1（n が偶数なら 1 と −1）。
function mountFtaRootsOfUnity(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.8);
    const row = controls(host);
    const st = status(host);
    let n = 3, k = 1;
    let step = -1;           // 掛けた回数（-1 は「まだ掛けていない」）
    let anim = null;         // { from, t0 }
    let timer = null;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;

    function stop() { anim = null; if (timer) { clearTimeout(timer); timer = null; } }
    function reset() { stop(); step = -1; }
    button(row, 'n − 1', () => { if (n > 1) { n--; k = Math.min(k, n - 1); if (n === 1) k = 0; reset(); draw(); } });
    button(row, 'n + 1', () => { if (n < 12) { n++; if (k === 0 && n > 1) k = 1; reset(); draw(); } });
    button(row, tr('n 回掛ける', 'Multiply n times'), () => {
        reset();
        step = 0; draw();
        if (reduce) { step = n; draw(); return; }
        const next = () => {
            if (step >= n) return;
            anim = { from: step, t0: performance.now() };
            requestAnimationFrame(tick);
        };
        timer = setTimeout(next, 350);
        function tick(now) {
            if (!anim) return;
            const u = Math.min(1, (now - anim.t0) / 550);
            draw(anim.from + u);
            if (u < 1) requestAnimationFrame(tick);
            else { step = anim.from + 1; anim = null; draw(); if (step < n) timer = setTimeout(next, 250); }
        }
    });
    button(row, tr('最初に戻す', 'Back to the start'), () => { n = 3; k = 1; reset(); draw(); });

    function geom() {
        const { W, H } = view;
        const R = Math.min(W, H) * 0.36;
        return { cx: W / 2, cy: H / 2, R };
    }
    view.canvas.addEventListener('pointerdown', ev => {
        if (n === 1) return;
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy } = geom();
        const dx = ev.clientX - rect.left - cx, dy = -(ev.clientY - rect.top - cy);
        if (Math.hypot(dx, dy) < 4) return;
        let deg = Math.atan2(dy, dx) * 180 / Math.PI;
        if (deg < 0) deg += 360;
        k = Math.round(deg / (360 / n)) % n;
        reset(); draw();
    });
    view.canvas.style.cursor = 'pointer';

    function draw(pos) {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, R } = geom();
        const th = 360 / n;
        const pt = deg => [cx + R * Math.cos(deg * Math.PI / 180), cy - R * Math.sin(deg * Math.PI / 180)];
        // 軸（横は数直線＝実軸）
        ctx.strokeStyle = P.mid; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(cx - R * 1.35, cy); ctx.lineTo(cx + R * 1.35, cy); ctx.stroke();
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(cx, cy - R * 1.3); ctx.lineTo(cx, cy + R * 1.3); ctx.stroke();
        ctx.fillStyle = P.navy; ctx.font = '12px sans-serif';
        ctx.textAlign = 'left'; ctx.fillText(tr('数直線（実軸）', 'Number line (real)'), cx - R * 1.35, cy + 18);
        ctx.textAlign = 'left'; ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, cy - R * 1.22);
        // 半径 1 の円
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        // 答えの点（白抜き）と、0 からの細い線
        for (let j = 0; j < n; j++) {
            const p = pt(j * th);
            ctx.strokeStyle = P.faint; ctx.lineWidth = 1;
            ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(p[0], p[1]); ctx.stroke();
            ctx.strokeStyle = P.coral; ctx.lineWidth = 2;
            ctx.beginPath(); ctx.arc(p[0], p[1], 7, 0, Math.PI * 2); ctx.stroke();
        }
        ctx.fillStyle = P.mid; ctx.font = '13px sans-serif'; ctx.textAlign = 'left';
        ctx.fillText('1', pt(0)[0] + 10, pt(0)[1] - 8);
        // 選んだ点（金）
        const sel = pt(k * th);
        ctx.fillStyle = P.gold; ctx.beginPath(); ctx.arc(sel[0], sel[1], 7, 0, Math.PI * 2); ctx.fill();
        // 掛けていく跡と、いまの点
        const cur = pos != null ? pos : step;
        if (cur >= 0) {
            const angNow = cur * k * th;
            ctx.strokeStyle = P.ink; ctx.lineWidth = 2.5; ctx.globalAlpha = 0.55;
            // 一周ごとに少し内側へ描いて、何周したかを見せる
            ctx.beginPath();
            for (let d = 0; d <= angNow + 0.01; d += 2) {
                const r2 = R * Math.max(0.2, 0.84 - 0.07 * d / 360);
                const x = cx + r2 * Math.cos(d * Math.PI / 180), y = cy - r2 * Math.sin(d * Math.PI / 180);
                d === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
            }
            ctx.stroke(); ctx.globalAlpha = 1;
            const p = pt(angNow);
            ctx.strokeStyle = P.ink; ctx.lineWidth = 2;
            ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(p[0], p[1]); ctx.stroke();
            ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(p[0], p[1], 5, 0, Math.PI * 2); ctx.fill();
        }
        ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(cx, cy, 3, 0, Math.PI * 2); ctx.fill();

        // 状態の文
        const onLine = n % 2 === 0 ? '1 と −1 ' : '1 だけ';
        const deg = ftaApprox(k * th);
        let msg = '';
        if (n === 1) {
            msg = 'n = 1 のとき、z = 1 の答えは <b>1</b> だけです。「n + 1」をクリックすると、答えが増えます。';
        } else if (step < 0) {
            msg = 'n = <b>' + n + '</b> のとき、z' + ftaSup(n) + ' = 1 の答えは <b>' + n + ' 個</b>で、円を ' + n + ' 等分する点（赤の輪）です。数直線の上にあるのは ' + onLine + 'です。'
                + (k === 0 ? '選んだ点（金）は 1 です。何回掛けても 1 のままです。' : '選んだ点（金）は、1 から <b>' + deg + ' 度</b>回った所です。「n 回掛ける」をクリックすると、1 にこの点を ' + n + ' 回掛けていきます。')
                + ' 円の上の点をクリックすると、ほかの答えを選べます。';
        } else {
            const s = pos != null ? Math.floor(pos) : step;
            const total = s * k * th;
            msg = '1 に選んだ点を <b>' + s + ' 回</b>掛けました。回った角度は、合わせて <b>' + ftaApprox(total) + ' 度</b>です。';
            if (step === n && pos == null) {
                const m = n / gcd(n, k);
                msg = '1 に選んだ点を <b>' + n + ' 回</b>掛けて、合わせて <b>' + ftaApprox(n * k * th) + ' 度</b>（' + k + ' 周）回り、<b>1 に戻りました</b>。';
                if (k !== 0 && m < n) msg += '（' + m + ' 回目で、もう 1 に戻っていました。）';
                if (k === 0) msg = '選んだ点は 1 なので、何回掛けても 1 のままです。';
            }
        }
        if (EN) {
            if (n === 1) {
                msg = 'When n = 1, the only answer of z = 1 is <b>1</b>. Click “n + 1” and the answers increase.';
            } else if (step < 0) {
                msg = 'When n = <b>' + n + '</b>, z' + ftaSup(n) + ' = 1 has <b>' + n + ' answers</b>, the points that divide the circle into ' + n + ' equal parts (the red rings). On the number line there ' + (n % 2 === 0 ? 'are 1 and −1.' : 'is only 1.')
                    + (k === 0 ? ' The chosen point (gold) is 1. However many times one multiplies by it, it stays 1.' : ' The chosen point (gold) is at the place turned <b>' + deg + ' degrees</b> from 1. Click “Multiply n times” and 1 is multiplied by this point ' + times(n) + '.')
                    + ' Click a point on the circle to choose another answer.';
            } else {
                const s = pos != null ? Math.floor(pos) : step;
                msg = '1 has been multiplied by the chosen point <b>' + times(s) + '</b>. The angle turned is <b>' + ftaApprox(s * k * th) + ' degrees</b> in all.';
                if (step === n && pos == null) {
                    const m = n / gcd(n, k);
                    msg = '1 has been multiplied by the chosen point <b>' + times(n) + '</b>, has turned <b>' + ftaApprox(n * k * th) + ' degrees</b> in all (' + k + (k === 1 ? ' turn' : ' turns') + '), and <b>is back at 1</b>.';
                    if (k !== 0 && m < n) msg += ' (It was already back at 1 after being multiplied ' + times(m) + '.)';
                    if (k === 0) msg = 'The chosen point is 1, so however many times one multiplies by it, it stays 1.';
                }
            }
        }
        st.innerHTML = msg;
    }
    function gcd(x, y) { while (y) { [x, y] = [y, x % y]; } return x; }
    view.canvas.setAttribute('aria-label', tr('半径 1 の円の上に、zⁿ = 1 の n 個の答えが、円を n 等分して並ぶ。円の点を選んで「n 回掛ける」と、1 から同じ角度ずつ回って、n 回で 1 に戻る。',
        'On a circle of radius 1, the n answers of zⁿ = 1 are lined up, dividing the circle into n equal parts. Choose a point of the circle and press “Multiply n times”: it turns from 1 by the same angle each time, and at the nth time it is back at 1.'));
    view.onResize = () => draw();
    draw();
}

// ============================================================
// オイラーの式（reader/euler-formula.html・#204）
// ============================================================
// 1) 同じ数を、1 に掛け続ける
//    平面をクリックして掛ける数 w（金の四角）を決める。円に近い所をクリックすると円の上に乗り、角度は 5 度刻み。
//    「1 回掛ける」「12 回掛ける」で 1, w, w², … を打つ。距離 1 なら円の上を回るだけ、1 より大きいと外へ、小さいと 0 へ。
function mountEulerRepeat(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.8);
    const row = controls(host);
    const N = 2.3;
    const MAXK = 36;
    let w = [Math.cos(Math.PI / 6), Math.sin(Math.PI / 6)];
    let k = 0;
    let timer = null;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const polar = (r, deg) => [r * Math.cos(deg * Math.PI / 180), r * Math.sin(deg * Math.PI / 180)];
    const mul = (p, q) => [p[0] * q[0] - p[1] * q[1], p[0] * q[1] + p[1] * q[0]];
    function stop() { if (timer) { clearInterval(timer); timer = null; } }
    function setW(p) { stop(); w = p; k = 0; draw(); }

    button(row, tr('1 回掛ける', 'Multiply once'), () => { stop(); if (k < MAXK) k++; draw(); });
    button(row, tr('12 回掛ける', 'Multiply 12 times'), () => {
        stop();
        const goal = Math.min(MAXK, k + 12);
        if (reduce) { k = goal; draw(); return; }
        timer = setInterval(() => { if (k >= goal) { stop(); return; } k++; draw(); }, 260);
    });
    button(row, tr('最初に戻す', 'Back to the start'), () => { stop(); k = 0; draw(); });
    const row2 = controls(host);
    button(row2, '2', () => setW([2, 0]));
    button(row2, '−1', () => setW([-1, 0]));
    button(row2, tr('円の上の 30 度', '30° on the circle'), () => setW(polar(1, 30)));
    button(row2, tr('距離 1.1・30 度', 'distance 1.1, 30°'), () => setW(polar(1.1, 30)));
    button(row2, tr('距離 0.9・30 度', 'distance 0.9, 30°'), () => setW(polar(0.9, 30)));
    const st = status(host);

    function geom() {
        const { W, H } = view;
        const unit = Math.min(W, H) / (2 * N + 0.4);
        return { cx: W / 2, cy: H / 2, unit };
    }
    function place(ev) {
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy, unit } = geom();
        let x = (ev.clientX - rect.left - cx) / unit, y = -(ev.clientY - rect.top - cy) / unit;
        let r = Math.hypot(x, y);
        if (r < 0.05) return;
        let deg = Math.round(Math.atan2(y, x) * 180 / Math.PI / 5) * 5;
        r = Math.abs(r - 1) < 0.08 ? 1 : Math.round(r * 20) / 20;
        r = Math.min(r, 2.2);
        setW(polar(r, deg));
    }
    view.canvas.addEventListener('pointerdown', place);
    view.canvas.style.cursor = 'pointer';

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, unit } = geom();
        const X = p => cx + p[0] * unit, Y = p => cy - p[1] * unit;
        const inView = p => Math.abs(p[0]) <= N && Math.abs(p[1]) <= N;
        // 軸
        ctx.strokeStyle = P.mid; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(cx - N * unit, cy); ctx.lineTo(cx + N * unit, cy); ctx.stroke();
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(cx, cy - N * unit); ctx.lineTo(cx, cy + N * unit); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        [-2, -1, 1, 2].forEach(n => ctx.fillText(signed(n), cx + n * unit, cy + 15));
        ctx.fillStyle = P.navy; ctx.font = '12px sans-serif'; ctx.textAlign = 'left';
        ctx.fillText(tr('数直線（実軸）', 'Number line (real)'), cx - N * unit, cy + 30);
        ctx.fillText(tr('虚軸', 'Imaginary axis'), cx + 8, cy - (N - 0.15) * unit);
        // 半径 1 の円
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, unit, 0, Math.PI * 2); ctx.stroke();
        // 1, w, w², … の点と線
        const pts = [[1, 0]];
        for (let j = 1; j <= k; j++) pts.push(mul(pts[j - 1], w));
        ctx.strokeStyle = P.ink; ctx.globalAlpha = 0.45; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(X(pts[0]), Y(pts[0]));
        pts.forEach(p => ctx.lineTo(X(p), Y(p)));
        ctx.stroke(); ctx.globalAlpha = 1;
        pts.forEach((p, j) => {
            if (!inView(p)) return;
            ctx.fillStyle = j === k ? P.coral : P.ink;
            ctx.beginPath(); ctx.arc(X(p), Y(p), j === k ? 6 : 3.5, 0, Math.PI * 2); ctx.fill();
        });
        ctx.fillStyle = P.ink; ctx.font = '13px sans-serif';
        ctx.fillText('1', X([1, 0]) + 6, Y([1, 0]) - 7);
        // 掛ける数 w
        ctx.fillStyle = P.gold; ctx.fillRect(X(w) - 6, Y(w) - 6, 12, 12);
        ctx.fillText(tr('掛ける数', '× this'), X(w) + 9, Y(w) + 4);

        const r = Math.hypot(w[0], w[1]);
        const deg = Math.round(Math.atan2(w[1], w[0]) * 180 / Math.PI);
        const cur = pts[k];
        const rc = Math.hypot(cur[0], cur[1]);
        let msg = '掛ける数（金）は、0 からの距離 <b>' + ftaApprox(r) + '</b>、角度 <b>' + signed(deg) + ' 度</b>です。';
        if (k === 0) msg += '「1 回掛ける」をクリックすると、1 にこの数を掛けていきます。';
        else {
            msg += '1 に <b>' + k + ' 回</b>掛けると、0 からの距離は <b>' + ftaPos(rc) + '</b> です。';
            if (Math.abs(w[1]) < 1e-9) msg += '掛ける数が数直線の上にあるので、点は数直線の上から出ません。';
            else if (Math.abs(r - 1) < 1e-9) msg += '距離が 1 なので、点は円の上を <b>' + Math.abs(deg) + ' 度ずつ</b>回るだけです。';
            else if (r > 1) msg += '距離が 1 より大きいので、点は回りながら外へ広がります。';
            else msg += '距離が 1 より小さいので、点は回りながら 0 へ寄っていきます。';
            if (!inView(cur)) msg += '（いまの点は、図の外に出ています。）';
        }
        msg += ' 平面をクリックすると、掛ける数を選べます。';
        if (EN) {
            msg = 'The number to multiply by (gold) is at distance <b>' + ftaApprox(r) + '</b> from 0 and at an angle of <b>' + signed(deg) + ' degrees</b>.';
            if (k === 0) msg += ' Click “Multiply once” and 1 is multiplied by this number.';
            else {
                msg += ' Multiplying 1 by it <b>' + times(k) + '</b>, the distance from 0 is <b>' + ftaPos(rc) + '</b>.';
                if (Math.abs(w[1]) < 1e-9) msg += ' The number to multiply by is on the number line, so the point does not leave the number line.';
                else if (Math.abs(r - 1) < 1e-9) msg += ' The distance is 1, so the point only turns on the circle, <b>' + Math.abs(deg) + ' degrees at a time</b>.';
                else if (r > 1) msg += ' The distance is greater than 1, so the point spreads outward as it turns.';
                else msg += ' The distance is less than 1, so the point draws in toward 0 as it turns.';
                if (!inView(cur)) msg += ' (The point is now outside the figure.)';
            }
            msg += ' Click the plane to choose the number to multiply by.';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('平面をクリックして掛ける数（金の四角）を決め、1 に何回も掛けていく図。0 からの距離が 1 の数では、点は半径 1 の円の上を同じ角度ずつ回る。距離が 1 より大きいと回りながら外へ、小さいと回りながら 0 へ寄る。',
        'A figure in which one clicks the plane to choose the number to multiply by (the gold square) and goes on multiplying 1 by it. With a number at distance 1 from 0, the point turns on the circle of radius 1 by the same angle each time. When the distance is greater than 1 it goes outward as it turns, and when it is less than 1 it draws in toward 0 as it turns.'));
    view.onResize = draw;
    draw();
}

// 2) 円の上を回る点の影が、波を描く
//    左に半径 1 の円と点、横の軸への影（cos・赤）と縦の軸への影（sin・紺）。右に、回った角度を横にとった二つの波。
//    円をクリックすると、その角度まで回した所を出す。「回す」で 0 から 720 度まで回す。
function mountEulerShadow(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.6);
    const row = controls(host);
    const st = status(host);
    const MAXD = 720;
    let th = 60;          // 度
    let anim = null;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const rad = d => d * Math.PI / 180;

    button(row, tr('回す', 'Turn'), () => {
        if (reduce) { th = MAXD; draw(); return; }
        anim = { t0: performance.now(), from: th >= MAXD ? 0 : th };
        requestAnimationFrame(tick);
    });
    button(row, tr('止める', 'Stop'), () => { anim = null; });
    button(row, tr('0 度に戻す', 'Back to 0°'), () => { anim = null; th = 0; draw(); });
    function tick(now) {
        if (!anim) return;
        th = Math.min(MAXD, anim.from + (now - anim.t0) / 1000 * 90);
        draw();
        if (th < MAXD) requestAnimationFrame(tick); else anim = null;
    }

    function geom() {
        const { W, H } = view;
        const R = Math.min(H * 0.38, W * 0.17);
        const cx = R * 1.35, cy = H / 2;
        const gx0 = cx + R * 1.55, gx1 = W - 8;
        return { cx, cy, R, gx0, gx1 };
    }
    view.canvas.addEventListener('pointerdown', ev => {
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy, R, gx0, gx1 } = geom();
        const x = ev.clientX - rect.left, y = ev.clientY - rect.top;
        anim = null;
        if (x < gx0 - R * 0.2) {
            let d = Math.atan2(-(y - cy), x - cx) * 180 / Math.PI;
            if (d < 0) d += 360;
            th = Math.round(d / 5) * 5;
        } else {
            th = Math.round(Math.max(0, Math.min(1, (x - gx0) / (gx1 - gx0))) * MAXD / 5) * 5;
        }
        draw();
    });
    view.canvas.style.cursor = 'pointer';

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, R, gx0, gx1 } = geom();
        const c = Math.cos(rad(th)), s = Math.sin(rad(th));
        const px = cx + R * c, py = cy - R * s;
        // 軸と円
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - R * 1.25, cy); ctx.lineTo(cx + R * 1.25, cy); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx, cy - R * 1.25); ctx.lineTo(cx, cy + R * 1.25); ctx.stroke();
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1', cx + R + 8, cy + 13); ctx.fillText('i', cx - 8, cy - R - 3);
        // 半径と、影を落とす点線
        ctx.strokeStyle = P.ink; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, py); ctx.stroke();
        ctx.setLineDash([3, 3]); ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, cy); ctx.moveTo(px, py); ctx.lineTo(cx, py); ctx.stroke();
        ctx.setLineDash([]);
        // 影
        ctx.lineWidth = 5; ctx.lineCap = 'round';
        ctx.strokeStyle = P.coral; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, cy); ctx.stroke();
        ctx.strokeStyle = P.navy; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx, py); ctx.stroke();
        ctx.lineCap = 'butt';
        ctx.fillStyle = P.gold; ctx.beginPath(); ctx.arc(px, py, 6, 0, Math.PI * 2); ctx.fill();
        // 波の枠
        const gy = v => cy - v * R;
        const gxp = d => gx0 + (gx1 - gx0) * d / MAXD;
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(gx0, cy); ctx.lineTo(gx1, cy); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(gx0, gy(1.2)); ctx.lineTo(gx0, gy(-1.2)); ctx.stroke();
        ctx.strokeStyle = P.faint;
        [1, -1].forEach(v => { ctx.beginPath(); ctx.moveTo(gx0, gy(v)); ctx.lineTo(gx1, gy(v)); ctx.stroke(); });
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        [180, 360, 540, 720].forEach(d => {
            ctx.textAlign = d === MAXD ? 'right' : 'center';
            if (gx1 - gx0 > 240 || d % 360 === 0) ctx.fillText(d + '°', gxp(d), cy + 13);
            ctx.strokeStyle = P.faint; ctx.beginPath(); ctx.moveTo(gxp(d), gy(1.2)); ctx.lineTo(gxp(d), gy(-1.2)); ctx.stroke();
        });
        ctx.textAlign = 'right'; ctx.fillText('1', gx0 - 4, gy(1) + 4); ctx.fillText('−1', gx0 - 4, gy(-1) + 4);
        // 波（いままで回った所まで）
        const wave = (f, col) => {
            ctx.strokeStyle = col; ctx.lineWidth = 2.2; ctx.beginPath();
            for (let d = 0; d <= th + 0.01; d += 2) {
                const x = gxp(Math.min(d, th)), y = gy(f(rad(Math.min(d, th))));
                d === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
            }
            ctx.stroke();
        };
        wave(Math.cos, P.coral);
        wave(Math.sin, P.navy);
        // いまの所の縦線と、影の高さから波への点線
        const xn = gxp(th);
        ctx.setLineDash([3, 3]); ctx.lineWidth = 1; ctx.strokeStyle = P.mute;
        ctx.beginPath(); ctx.moveTo(cx, py); ctx.lineTo(xn, py); ctx.stroke();
        ctx.setLineDash([]);
        ctx.fillStyle = P.coral; ctx.beginPath(); ctx.arc(xn, gy(c), 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.fillStyle = P.navy; ctx.beginPath(); ctx.arc(xn, gy(s), 4.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = '12px sans-serif'; ctx.textAlign = 'left';
        ctx.fillStyle = P.coral; ctx.fillText(tr('横の影 cos θ', 'horizontal shadow cos θ'), gx0 + 6, gy(1.2) + 2);
        ctx.fillStyle = P.navy; ctx.fillText(tr('縦の影 sin θ', 'vertical shadow sin θ'), gx0 + 6, gy(-1.2) + 8);

        const dn = Math.round(th);
        st.innerHTML = EN
            ? 'The point is at the place turned <b>' + dn + (dn === 1 ? ' degree' : ' degrees') + '</b> from 1'
                + (dn === 360 ? ' (one turn)' : dn === 720 ? ' (two turns)' : dn > 360 ? ' (one turn and ' + (dn - 360) + (dn === 361 ? ' degree' : ' degrees') + ' more)' : '')
                + '. The horizontal shadow (red) is cos θ = <b>' + signed(+ftaNum(c)) + '</b>, and the vertical shadow (navy) is sin θ = <b>' + signed(+ftaNum(s)) + '</b>.'
                + ' Click the circle or the waves to see the place turned to that angle.'
            : '点は、1 から <b>' + dn + ' 度</b>回った所です'
            + (dn === 360 ? '（一周）' : dn === 720 ? '（二周）' : dn > 360 ? '（一周して、さらに ' + (dn - 360) + ' 度）' : '')
            + '。横の影（赤）は cos θ = <b>' + signed(+ftaNum(c)) + '</b>、縦の影（紺）は sin θ = <b>' + signed(+ftaNum(s)) + '</b> です。'
            + ' 円か波の上をクリックすると、その角度まで回した所が出ます。';
    }
    view.canvas.setAttribute('aria-label', tr('左に半径 1 の円の上の点と、横の軸への影（cos θ、赤）と縦の軸への影（sin θ、紺）。右に、回った角度を横にとって二つの影の長さを並べた波。点が回り続けると、影は 1 と −1 のあいだを行き来し、二つの波になる。',
        'On the left, a point on a circle of radius 1, its shadow on the horizontal axis (cos θ, red) and its shadow on the vertical axis (sin θ, navy). On the right, waves that put the angle turned on the horizontal axis and line up the lengths of the two shadows along it. As the point goes on turning, the shadows go back and forth between 1 and −1 and become two waves.'));
    view.onResize = draw;
    draw();
}

// 3) 1 + iθ/n を n 回掛けると、円の上の道のり θ の点に近づく
//    円をクリックして θ（1 から円の上を歩いた道のり）を決める。n はスライダ（1〜200）とボタン。
//    1, (1 + iθ/n), (1 + iθ/n)², … を線でつなぎ、行き着く先と、目当ての e^{iθ}（金の輪）を出す。
function mountEulerCompound(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.8);
    const row = controls(host);
    const N = 2.4;
    let th = Math.PI;
    let n = 8;
    const PI = Math.PI;
    const thName = t => {
        const q = Math.round(t / PI * 12);
        if (Math.abs(t - q * PI / 12) > 1e-9) return ftaNum(t);
        const g = (a, b) => (b ? g(b, a % b) : a);
        if (q === 0) return '0';
        const d = g(q, 12), num = q / d, den = 12 / d;
        return (num === 1 ? '' : num) + 'π' + (den === 1 ? '' : '/' + den);
    };
    button(row, 'θ = π/2', () => { th = PI / 2; draw(); });
    button(row, 'θ = π', () => { th = PI; draw(); });
    button(row, 'θ = 2π', () => { th = 2 * PI; draw(); });
    const row2 = controls(host);
    const sl = slider(row2, { label: 'n', min: 1, max: 200, value: n, step: 1, onInput: v => { n = v; draw(); } });
    button(row2, 'n = 1', () => { n = 1; sl.value = n; draw(); });
    button(row2, 'n × 2', () => { n = Math.min(200, n * 2); sl.value = n; draw(); });
    button(row2, 'n = 200', () => { n = 200; sl.value = n; draw(); });
    const st = status(host);

    function geom() {
        const { W, H } = view;
        const unit = Math.min(W, H) / (2 * N + 0.4);
        return { cx: W / 2, cy: H / 2, unit };
    }
    view.canvas.addEventListener('pointerdown', ev => {
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy } = geom();
        const x = ev.clientX - rect.left - cx, y = -(ev.clientY - rect.top - cy);
        if (Math.hypot(x, y) < 4) return;
        let a = Math.atan2(y, x);
        if (a < 0) a += 2 * PI;
        let q = Math.round(a / (PI / 12));
        if (q === 0) q = 24;     // 1 の所は一周（2π）として扱う
        th = q * PI / 12;
        draw();
    });
    view.canvas.style.cursor = 'pointer';

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, unit } = geom();
        const X = p => cx + p[0] * unit, Y = p => cy - p[1] * unit;
        // 軸と円
        ctx.strokeStyle = P.mid; ctx.lineWidth = 2.2;
        ctx.beginPath(); ctx.moveTo(cx - N * unit, cy); ctx.lineTo(cx + N * unit, cy); ctx.stroke();
        ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(cx, cy - N * unit); ctx.lineTo(cx, cy + N * unit); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        [-2, -1, 1, 2].forEach(v => ctx.fillText(signed(v), cx + v * unit, cy + 15));
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, unit, 0, Math.PI * 2); ctx.stroke();
        // 1 から道のり θ の弧
        ctx.strokeStyle = P.gold; ctx.globalAlpha = 0.45; ctx.lineWidth = 5;
        ctx.beginPath(); ctx.arc(cx, cy, unit, 0, -th, true); ctx.stroke(); ctx.globalAlpha = 1;
        // 1, f, f², …
        const f = [1, th / n];
        const pts = [[1, 0]];
        for (let j = 1; j <= n; j++) {
            const p = pts[j - 1];
            pts.push([p[0] * f[0] - p[1] * f[1], p[0] * f[1] + p[1] * f[0]]);
        }
        ctx.strokeStyle = P.ink; ctx.lineWidth = 1.6;
        ctx.beginPath(); ctx.moveTo(X(pts[0]), Y(pts[0]));
        pts.forEach(p => ctx.lineTo(X(p), Y(p)));
        ctx.stroke();
        if (n <= 40) pts.forEach(p => { ctx.fillStyle = P.ink; ctx.beginPath(); ctx.arc(X(p), Y(p), 2.8, 0, Math.PI * 2); ctx.fill(); });
        // 目当ての e^{iθ}
        const tgt = [Math.cos(th), Math.sin(th)];
        ctx.strokeStyle = P.gold; ctx.lineWidth = 2.5;
        ctx.beginPath(); ctx.arc(X(tgt), Y(tgt), 9, 0, Math.PI * 2); ctx.stroke();
        // 行き着く先
        const end = pts[n];
        const inV = Math.abs(end[0]) <= N && Math.abs(end[1]) <= N;
        if (inV) { ctx.fillStyle = P.coral; ctx.beginPath(); ctx.arc(X(end), Y(end), 6, 0, Math.PI * 2); ctx.fill(); }
        ctx.fillStyle = P.ink; ctx.font = '13px sans-serif'; ctx.textAlign = 'left';
        ctx.fillText('1', X([1, 0]) + 6, Y([1, 0]) - 7);

        const name = thName(th);
        const ends = ftaComplex(end[0], end[1]);
        const dist = Math.hypot(end[0] - tgt[0], end[1] - tgt[1]);
        let msg = 'θ = <b>' + name + '</b>、n = <b>' + n + '</b> です。1 に 1 + iθ/n を ' + n + ' 回掛けた行き着く先（赤）は <b>' + ends + '</b>'
            + (inV ? '' : '（図の外）') + ' で、0 からの距離は ' + ftaPos(Math.hypot(end[0], end[1])) + ' です（数は小数第 2 位までの概数）。';
        msg += '円の上の、道のり θ の点（金の輪）e<sup>iθ</sup> = ' + ftaComplex(tgt[0], tgt[1]) + ' まで、あと ' + ftaPos(dist) + ' です。';
        if (n < 200) msg += ' 途中で遠ざかることもありますが、n を十分大きくすると、行き着く先は金の輪に近づきます。';
        msg += ' 円の上をクリックすると、θ を選べます。';
        if (EN) {
            msg = 'θ = <b>' + name + '</b>, n = <b>' + n + '</b>. The place arrived at (red) when 1 is multiplied by 1 + iθ/n ' + times(n) + ' is <b>' + ends + '</b>'
                + (inV ? '' : ' (outside the figure)') + ', and its distance from 0 is ' + ftaPos(Math.hypot(end[0], end[1])) + ' (numbers are rounded to two decimal places).';
            msg += ' It is ' + ftaPos(dist) + ' away from the point at distance θ along the circle (the gold ring), e<sup>iθ</sup> = ' + ftaComplex(tgt[0], tgt[1]) + '.';
            if (n < 200) msg += ' It sometimes moves away on the way, but when n is made large enough, the place arrived at draws near to the gold ring.';
            msg += ' Click the circle to choose θ.';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('1 に 1 + iθ/n を n 回掛けた点を線でつないだ図。円の上の、1 から道のり θ の点（金の輪）が e の iθ 乗。n を大きくすると、行き着く先が金の輪に近づく。θ = π なら −1。',
        'A figure that connects with lines the points made by multiplying 1 by 1 + iθ/n n times. The point on the circle at distance θ from 1 (the gold ring) is e to the power iθ. As n is made larger, the place arrived at draws near to the gold ring. When θ = π it is −1.'));
    view.onResize = draw;
    draw();
}

// ---- ディスパッチ ----
// ============================================================
// 角度は、回転を扱うためのもの（reader/angle-rotation.html）
// ============================================================
// 数を「−」付きで、小数第 2 位まで
function arNum(v) {
    const r = Math.round(v * 100) / 100;
    const t = Math.abs(r) < 1e-9 ? 0 : r;
    return (t < 0 ? '−' : '') + String(Math.abs(t));
}
// 度を、π の分数で（15 度刻みのときだけ）。420 → 7π/3
function arPi(deg) {
    if (deg === 0) return '0';
    if (Math.round(deg) !== deg || deg % 15 !== 0) return null;
    const g = (a, b) => (b ? g(b, a % b) : a);
    let p = Math.abs(deg), q = 180;
    const d = g(p, q); p /= d; q /= d;
    const sgn = deg < 0 ? '−' : '';
    const num = p === 1 ? 'π' : p + 'π';
    return sgn + (q === 1 ? num : num + '/' + q);
}
function arTurns(deg) {
    const a = Math.abs(deg);
    const k = Math.floor(a / 360 + 1e-9), rest = Math.round(a - k * 360);
    if (EN) {
        if (a === 0) return 'not turned';
        const parts = [];
        if (k) parts.push(k === 1 ? 'one full rotation' : k + ' full rotations');
        if (rest) parts.push(rest + '°');
        return 'turned ' + parts.join(' and ') + (deg < 0 ? ' the other way' : '');
    }
    const dir = deg < 0 ? '逆向きに' : '';
    if (a === 0) return '回っていない';
    if (k === 0) return dir + rest + '° 回った';
    const ks = k === 1 ? '一回転' : k + ' 回転';
    return dir + ks + (rest ? 'と ' + rest + '°' : '') + ' 回った';
}

// 1) 一つの回転の、五つの顔
//    θ（度）を −360〜720 で決めると、長さ 1 の棒の先が単位円の上に来る。
//    同じ θ を、度・道のり（ラジアン）・横と縦（cos・sin）・複素数（cos θ + i sin θ）で並べて出す。
//    真ん中の渦巻き（回った量の印）は、一回転ごとに少し外へずらして、何周したかを見せる。
function mountAngleFaces(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.62);
    const row = controls(host);
    const row2 = controls(host);
    const st = status(host);
    let th = 60;
    let anim = null;
    const reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    const rad = d => d * Math.PI / 180;
    const sl = slider(row, { label: tr('回った量 θ（度）', 'Turned by θ (°)'), min: -360, max: 720, value: th, step: 5, onInput: v => { anim = null; th = v; draw(); } });
    [-90, 30, 90, 180, 360, 420].forEach(d => button(row2, (d < 0 ? '−' + (-d) : d) + '°', () => { anim = null; th = d; sl.value = d; draw(); }));
    button(row2, tr('回し続ける', 'Keep turning'), () => {
        if (reduce) { th = 720; sl.value = th; draw(); return; }
        anim = { t0: performance.now(), from: th >= 720 ? 0 : th };
        requestAnimationFrame(tick);
    });
    function tick(now) {
        if (!anim) return;
        th = Math.min(720, Math.round((anim.from + (now - anim.t0) / 1000 * 90) / 5) * 5);
        sl.value = th; draw();
        if (th < 720) requestAnimationFrame(tick); else anim = null;
    }
    function geom() {
        const { W, H } = view;
        const R = Math.min(H * 0.36, W * 0.3);
        return { cx: W / 2, cy: H / 2, R };
    }
    view.canvas.addEventListener('pointerdown', ev => {
        const rect = view.canvas.getBoundingClientRect();
        const { cx, cy } = geom();
        let d = Math.atan2(-(ev.clientY - rect.top - cy), ev.clientX - rect.left - cx) * 180 / Math.PI;
        if (d < 0) d += 360;
        anim = null;
        th = Math.round(d / 5) * 5; sl.value = th; draw();
    });
    view.canvas.style.cursor = 'pointer';

    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const { cx, cy, R } = geom();
        const c = Math.cos(rad(th)), s = Math.sin(rad(th));
        const px = cx + R * c, py = cy - R * s;
        // 軸と円
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - R * 1.3, cy); ctx.lineTo(cx + R * 1.3, cy); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx, cy - R * 1.25); ctx.lineTo(cx, cy + R * 1.25); ctx.stroke();
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1', cx + R + 8, cy + 13); ctx.fillText('−1', cx - R - 10, cy + 13);
        ctx.fillText('i', cx - 8, cy - R - 3); ctx.fillText('−i', cx - 10, cy + R + 12);
        // 円の上の道のり（1 から回った所まで。何周もしたら、そのぶん重ねて濃く）
        ctx.strokeStyle = P.gold; ctx.lineWidth = 4; ctx.globalAlpha = 0.55;
        const a0 = 0, a1 = -rad(th);
        ctx.beginPath(); ctx.arc(cx, cy, R, a0, a1, th > 0); ctx.stroke();
        ctx.globalAlpha = 1;
        // 回った量の印（渦巻き。一回転ごとに外へずらす）
        ctx.strokeStyle = P.coral; ctx.lineWidth = 1.6;
        ctx.beginPath();
        const steps = Math.max(2, Math.ceil(Math.abs(th) / 3));
        for (let k = 0; k <= steps; k++) {
            const d = th * k / steps;
            const r = R * (0.16 + 0.07 * Math.abs(d) / 360);
            const x = cx + r * Math.cos(rad(d)), y = cy - r * Math.sin(rad(d));
            k === 0 ? ctx.moveTo(x, y) : ctx.lineTo(x, y);
        }
        ctx.stroke();
        // 横と縦
        ctx.setLineDash([3, 3]); ctx.strokeStyle = P.mid; ctx.lineWidth = 1;
        ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(px, cy); ctx.moveTo(px, py); ctx.lineTo(cx, py); ctx.stroke();
        ctx.setLineDash([]);
        ctx.lineWidth = 5; ctx.lineCap = 'round';
        ctx.strokeStyle = P.coral; ctx.globalAlpha = 0.8; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(px, cy); ctx.stroke();
        ctx.strokeStyle = P.navy; ctx.beginPath(); ctx.moveTo(cx, cy); ctx.lineTo(cx, py); ctx.stroke();
        ctx.globalAlpha = 1; ctx.lineCap = 'butt';
        // 棒
        drawArrow(ctx, cx, cy, px, py, P.ink, 2);
        ctx.fillStyle = P.gold; ctx.beginPath(); ctx.arc(px, py, 5.5, 0, Math.PI * 2); ctx.fill();
        ctx.font = '11px sans-serif';
        if (Math.abs(c) > 0.2) { ctx.fillStyle = P.coral; ctx.textAlign = 'center'; ctx.fillText(tr('横 cos θ', 'horiz. cos θ'), cx + R * c / 2, cy + (s >= 0 ? 15 : -8)); }
        if (Math.abs(s) > 0.2) { ctx.fillStyle = P.navy; ctx.textAlign = c >= 0 ? 'right' : 'left'; ctx.fillText(tr('縦 sin θ', 'vert. sin θ'), cx + (c >= 0 ? -6 : 6), cy - R * s / 2); }

        const pi = arPi(th);
        let msg = '回った量：<b>' + (th < 0 ? '−' + (-th) : th) + '°</b>（' + arTurns(th) + '）。';
        msg += '回った向きを付けた、円の上の道のり（弧度法。右回りはマイナス）：<b>' + (pi ? pi + ' ≈ ' : '') + arNum(rad(th)) + '</b>。';
        msg += '棒の先の横 cos θ ≈ <b>' + arNum(c) + '</b>、縦 sin θ ≈ <b>' + arNum(s) + '</b>。';
        msg += '複素数で書くと、およそ <b>' + ftaComplex(c, s) + '</b>（cos θ + i sin θ = e<sup>iθ</sup>）。';
        msg += ' 円をクリックするか、つまみで θ を選べます。';
        if (EN) {
            msg = 'Amount turned: <b>' + (th < 0 ? '−' + (-th) : th) + '°</b> (' + arTurns(th) + ').';
            msg += ' The distance along the circle, with the direction of turning attached (radian measure; clockwise is minus): <b>' + (pi ? pi + ' ≈ ' : '') + arNum(rad(th)) + '</b>.';
            msg += ' The tip of the rod: horizontal cos θ ≈ <b>' + arNum(c) + '</b>, vertical sin θ ≈ <b>' + arNum(s) + '</b>.';
            msg += ' Written as a complex number, about <b>' + ftaComplex(c, s) + '</b> (cos θ + i sin θ = e<sup>iθ</sup>).';
            msg += ' Click the circle or use the slider to choose θ.';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('半径 1 の円と、0 から伸びる長さ 1 の棒。棒の先の横の位置（赤・cos θ）と縦の位置（紺・sin θ）、1 から棒の先まで円の上を進んだ道のり（金）、真ん中に回った量の印（赤い渦巻き。一回転ごとに外へずれる）を描く。',
        'A circle of radius 1 and a rod of length 1 extending from 0. It draws the horizontal position of the tip of the rod (red, cos θ) and its vertical position (navy, sin θ), the distance advanced along the circle from 1 to the tip of the rod (gold), and in the middle a mark of the amount turned (a red spiral that shifts outward with each full rotation).'));
    view.onResize = draw;
    draw();
}

// 2) 回して、また回すと、角度が足される（加法定理）
//    角度 a の点（紺）に、角度 b の点（灰）を掛けると、角度 a + b の点（金）に行く。
//    横は cos a cos b − sin a sin b、縦は sin a cos b + cos a sin b と計算でき、cos(a + b)・sin(a + b) と同じになる。
function mountAngleAdd(host) {
    const P = PAL();
    const view = makeCanvas(host, 0.62);
    const row = controls(host);
    const st = status(host);
    let a = 30, b = 45;
    const rad = d => d * Math.PI / 180;
    slider(row, { label: tr('角度 a（度）', 'Angle a (degrees)'), min: 0, max: 360, value: a, step: 5, onInput: v => { a = v; draw(); } });
    slider(row, { label: tr('角度 b（度）', 'Angle b (degrees)'), min: 0, max: 360, value: b, step: 5, onInput: v => { b = v; draw(); } });
    function draw() {
        const { ctx, W, H } = view;
        ctx.clearRect(0, 0, W, H);
        const R = Math.min(H * 0.38, W * 0.32), cx = W / 2, cy = H / 2;
        ctx.strokeStyle = P.mid; ctx.lineWidth = 1.2;
        ctx.beginPath(); ctx.moveTo(cx - R * 1.3, cy); ctx.lineTo(cx + R * 1.3, cy); ctx.stroke();
        ctx.beginPath(); ctx.moveTo(cx, cy - R * 1.25); ctx.lineTo(cx, cy + R * 1.25); ctx.stroke();
        ctx.strokeStyle = P.line; ctx.lineWidth = 1.5;
        ctx.beginPath(); ctx.arc(cx, cy, R, 0, Math.PI * 2); ctx.stroke();
        ctx.fillStyle = P.mid; ctx.font = '11px sans-serif'; ctx.textAlign = 'center';
        ctx.fillText('1', cx + R + 8, cy + 13); ctx.fillText('i', cx - 8, cy - R - 3);
        const pt = d => [cx + R * Math.cos(rad(d)), cy - R * Math.sin(rad(d))];
        // a から a + b へ回る弧
        ctx.strokeStyle = P.gold; ctx.lineWidth = 4; ctx.globalAlpha = 0.5;
        ctx.beginPath(); ctx.arc(cx, cy, R, -rad(a), -rad(a + b), true); ctx.stroke();
        ctx.globalAlpha = 1;
        ctx.strokeStyle = P.navy; ctx.lineWidth = 1.4;
        ctx.beginPath(); ctx.arc(cx, cy, R * 0.18, 0, -rad(a), true); ctx.stroke();
        const [bx, by] = pt(b), [ax, ay] = pt(a), [sx, sy] = pt(a + b);
        drawArrow(ctx, cx, cy, bx, by, P.mute, 1.8);
        drawArrow(ctx, cx, cy, ax, ay, P.navy, 2.2);
        drawArrow(ctx, cx, cy, sx, sy, P.gold, 2.6);
        ctx.font = '12px sans-serif';
        const lab = (x, y, t, col) => { ctx.fillStyle = col; ctx.textAlign = x >= cx ? 'left' : 'right'; ctx.fillText(t, x + (x >= cx ? 7 : -7), y + (y >= cy ? 14 : -6)); };
        lab(bx, by, 'b', P.mid); lab(ax, ay, 'a', P.navy); lab(sx, sy, 'a + b', P.gold);
        const ca = Math.cos(rad(a)), sa = Math.sin(rad(a)), cb = Math.cos(rad(b)), sb = Math.sin(rad(b));
        const re = ca * cb - sa * sb, im = sa * cb + ca * sb;
        let msg = '角度 a = <b>' + a + '°</b> の点に、角度 b = <b>' + b + '°</b> の点を掛けると、角度 a + b = <b>' + (a + b) + '°</b> の点（金）に行きます。';
        msg += '横：cos a cos b − sin a sin b ≈ <b>' + arNum(re) + '</b>、cos(a + b) ≈ <b>' + arNum(Math.cos(rad(a + b))) + '</b>。';
        msg += '縦：sin a cos b + cos a sin b ≈ <b>' + arNum(im) + '</b>、sin(a + b) ≈ <b>' + arNum(Math.sin(rad(a + b))) + '</b>。';
        if (EN) {
            msg = 'When the point at angle a = <b>' + a + '°</b> is multiplied by the point at angle b = <b>' + b + '°</b>, it goes to the point at angle a + b = <b>' + (a + b) + '°</b> (gold).';
            msg += ' Horizontal: cos a cos b − sin a sin b ≈ <b>' + arNum(re) + '</b>, cos(a + b) ≈ <b>' + arNum(Math.cos(rad(a + b))) + '</b>.';
            msg += ' Vertical: sin a cos b + cos a sin b ≈ <b>' + arNum(im) + '</b>, sin(a + b) ≈ <b>' + arNum(Math.sin(rad(a + b))) + '</b>.';
        }
        st.innerHTML = msg;
    }
    view.canvas.setAttribute('aria-label', tr('半径 1 の円の上に、角度 a の点（紺）、角度 b の点（灰）、二つを掛けた角度 a + b の点（金）と、a から a + b へ回る弧を描く。',
        'On a circle of radius 1 it draws the point at angle a (navy), the point at angle b (gray), the point at angle a + b made by multiplying the two (gold), and the arc that turns from a to a + b.'));
    view.onResize = draw;
    draw();
}

const MOUNTS = {
    'angle-faces': mountAngleFaces,
    'angle-add': mountAngleAdd,
    'fta-square-plus-one': mountFtaSquarePlusOne,
    'fta-roots-of-unity': mountFtaRootsOfUnity,
    'euler-repeat': mountEulerRepeat,
    'euler-shadow': mountEulerShadow,
    'euler-compound': mountEulerCompound,
    'magnitude-vs-difference': mountMagnitudeVsDifference,
    'roots-merge': mountRootsMerge,
    'root-720': mountRoot720,
    'neg-rotation': mountNegRotation,
    'i-rotation': mountIRotation,
    'complex-plane': mountComplexPlane,
    'map-mountain': mountMapMountain,
    'project-to-real': mountProjectToReal,
    'complex-rotation': mountComplexRotation,
    'quaternion-order': mountQuaternionOrder,
    'zero-divisor': mountZeroDivisor,
    'fano-home': mountFanoHome,
    'ou-well': mountOUWell,
    'kuramoto-sync': mountKuramotoSync,
};
function init() {
    document.querySelectorAll('[data-microworld]').forEach(host => {
        const kind = host.getAttribute('data-microworld');
        const mount = MOUNTS[kind];
        if (!mount) return;
        try {
            mount(host);
            host.classList.add('mw-ready');
        } catch (err) {
            host.classList.remove('mw-ready');
            console.warn('micro-world mount failed:', kind, err);
        }
    });
}
if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
else init();
