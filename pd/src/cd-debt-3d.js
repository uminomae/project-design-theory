import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.183.0/build/three.module.js';

/* 概念ページ「負債とは」（reader/debt.html）の、会計と金融でいう負債の図を立体で見る（cd-debt-figure.js が読み込む）。
   数は本文と同じ B＝100、E＝40。段は三つ：
   ① 会計の視点：貸借対照表（左に投資先＝資産 V、右に集め方＝負債 B と純資産 E）
   ② 金融オプションの視点：右の列を満期の V の軸へ倒し、債務者（手前）と債権者（奥）の損益の面を立てる
   ③ 同じ人なら：二枚を重ね、一本の線 V −（B＋E）にする。合成は紫で示す
   満期の V は自動で往復し、誰が損をしているかを下に書く。利息や手数料などのコストは省く。
   回すのは横のドラッグ（縦のドラッグはページの送りに残す）。字は自前で画面に投影する（importmap を使わないため）。 */

// 英語版（<html lang="en">）のときだけ、英語の字を出す
const EN = document.documentElement.lang === 'en';
const tr = (ja, en) => (EN ? en : ja);
const B = 100, E = 40, VMAX = 200, ZS = 45;
const sh = v => Math.max(0, v - B) - E, cr = v => Math.min(v, B) - B;
const clamp = x => Math.max(0, Math.min(1, x)), ease = t => t * t * (3 - 2 * t);
const sg = x => (x > 0 ? '+' : x < 0 ? '−' : '±') + Math.abs(x);

const STEPS = [
  { t: tr('会計の視点', 'The view of accounting'), at: 0, cam: 'sheet', h: tr('① 会計の視点：集めて投資したことの記録', '① The view of accounting: a record of money raised and invested'),
    p: tr('貸借対照表は、左に会社が何に投資したか（投資先。資産 V）を、右にどこからお金を集めたか（負債 B と純資産 E）を書く表です。V＝B＋E が成り立ちます。負債は、右に積まれた、いつか返す額に見えます。', 'The balance sheet is a table that writes on the left what the company invested in (the uses: assets V), and on the right where the money was gathered from (debt B and equity E). V = B + E holds. Debt looks like an amount stacked on the right, to be paid back some day.') },
  { t: tr('金融オプションの視点', 'The view of financial options'), at: 2, cam: 'side', h: tr('② 金融オプションの視点：同じ B と E を満期の V の上に置き、債権者と債務者の損益を立てる', '② The view of financial options: the same B and E are placed on V at the due date, and the profit and loss of the creditor and the debtor are set upright on it'),
    p: tr('金融では、同じ負債 B と純資産 E を、満期の会社の価値 V の軸の上に置いて見ます。満期には、0 から B までを先に債権者へ払い、残りが債務者（借りた側。会社の株主）の取り分になります。満期の V は、増えることも、減ることもあります。同じ軸の上に、二人の損益を立てます。手前が債務者、奥が債権者です。債務者の損は、出したお金 E で止まり（有限責任）、上は開いています。上に開いた所が梃子で、下の止まりが床です。債権者の利益は利息までで、V が B を下回ると、届かない分を失い、最大で B を失います。V を動かすと、二人の取り分が変わります。', "Finance looks at the same debt B and equity E by placing them on the axis of the company value V at the due date. At the due date, 0 to B is first paid to the creditor, and the rest becomes the share of the debtor (the borrowing side; the company's shareholders). V at the due date may grow, or may shrink. On the same axis, the profit and loss of the two are set upright. The debtor is in front, and the creditor is at the back. The debtor's loss stops at the money put in, E (limited liability), and upward it is open. The part that opens upward is the leverage, and the stop below is the floor. The creditor's gain is limited to the interest; if V falls below B, the creditor loses the amount that falls short, and at most loses B. Moving V changes the shares of the two.") },
  { t: tr('同じ人なら', 'If the same person'), at: 3, cam: 'side', h: tr('③ 債務者と債権者が同じ人なら', '③ If the debtor and the creditor are the same person'),
    p: tr('二人が同じ人なら、二枚の面は重なり、足すと一本の斜めの線 V −（B＋E）になります。損を受け持つ別の人がいないので、増えた分も減った分も、全部その人に戻ります。享受したメリットも、引き受けるリスクも、同じ人が負担する形です。利息は、払う人と受け取る人が同じなので打ち消し合い、段差は残りません。', 'If the two are one and the same person, the two faces overlap, and added together they become one slanting line, V − (B + E). Because there is no other person to take on the loss, everything, both what has grown and what has shrunk, comes back to that person. In this form the same person bears both the merits enjoyed and the risks taken on. Interest cancels out, because the one who pays it and the one who receives it are the same, and no step remains.') },
];

function html(fig) {
  const el = document.createElement('div');
  el.className = 'cdd';
  el.hidden = true;
  el.innerHTML = `
<div class="cdd__stage"><div class="cdd__lab" aria-hidden="true"></div></div>
<p class="cdd__hint">${tr('横にドラッグすると回ります。', 'Drag sideways to turn it.')}</p>
<div class="cdd__steps" role="group" aria-label="${tr('段', 'Steps')}">${STEPS.map((s, i) => `<button type="button" data-i="${i}" aria-pressed="false">${i + 1}. ${s.t}</button>`).join('')}</div>
<div class="cdd__views"><button type="button" data-cam="front">${tr('正面から', 'From the front')}</button><button type="button" data-cam="side">${tr('斜めから', 'From an angle')}</button></div>
<div class="cdd__cap" aria-live="polite"></div>
<div class="cdd__vbox">
  <div class="cdd__row"><label for="cdd-v">${tr('満期の会社の価値 V', 'Company value V at the due date')}</label><input type="range" id="cdd-v" min="0" max="${VMAX}" step="1" value="160"><span class="cdd__vv"></span></div>
  <div class="cdd__row"><button type="button" class="cdd__play" aria-pressed="false">${tr('再生：企業価値 V を動かす', 'Play: move the company value V')}</button>${[160, 130, 80].map(v => `<button type="button" data-v="${v}">${tr('V＝', 'V = ')}${v}</button>`).join('')}</div>
  <div class="cdd__read"><div class="n"><b>${tr('債権者', 'Creditor')}</b><span data-r="1"></span></div><div class="c"><b>${tr('債務者', 'Debtor')}</b><span data-r="2"></span></div><div class="t"><b>${tr('二人を足すと', 'The two added together')}</b><span data-r="3"></span></div></div>
  <p class="cdd__who" aria-live="polite"></p>
  <p class="cdd__note">${tr('損益は、満期に受け取る額から、はじめに出したお金（債権者は B、債務者は E、二人を足すと B＋E）を引いた額です。図は、簡単のために、利息や手数料などのコストを省いて描いています（債権者の利益は 0 の高さ）。', "Profit and loss is the amount received at the due date minus the money first put in (B for the creditor, E for the debtor, B + E for the two added together). For simplicity, the figure is drawn leaving out costs such as interest and fees (the creditor's gain is at height 0).")}</p>
</div>`;
  fig.insertBefore(el, fig.querySelector('figcaption'));
  return el;
}

export function createView(fig) {
  const flat = fig.querySelector(':scope > div:not(.cdd-bar):not(.cdd)');
  const flatDisplay = flat ? flat.style.display : ''; // 平らな図は style に display:flex を持つので、hidden では隠れない。戻すときはこの値に戻す
  const root = html(fig);
  const stage = root.querySelector('.cdd__stage'), labRoot = root.querySelector('.cdd__lab');
  const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

  const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); // 使えなければ投げ、平らな図のまま
  renderer.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  stage.prepend(renderer.domElement);
  const probe = document.createElement('i'); probe.style.display = 'none'; root.append(probe);
  const col = n => { probe.style.color = `var(${n})`; const m = getComputedStyle(probe).color.match(/[\d.]+/g) || [136, 136, 136]; return new THREE.Color(m[0] / 255, m[1] / 255, m[2] / 255).convertSRGBToLinear(); };
  const INK = col('--cdd-ink'), MID = col('--cdd-mid'), NAVY = col('--cdd-cred'), CORAL = col('--cdd-debt'), VCOL = col('--cdd-v'), PURPLE = col('--cdd-both');

  const scene = new THREE.Scene();
  const camera = new THREE.PerspectiveCamera(32, 1, 1, 4000);
  const target = new THREE.Vector3();

  // 字：要素を画面の位置へ動かす
  const labels = [];
  function label(text, cls, pos, parent = scene) {
    const o = new THREE.Object3D(); o.position.set(...pos); parent.add(o);
    const d = document.createElement('div'); d.className = 'cdd__lb ' + (cls || ''); d.textContent = text; labRoot.append(d);
    o.userData.el = d; labels.push(o); return o;
  }
  const shown = o => { for (let p = o; p; p = p.parent) if (!p.visible) return false; return true; };
  const v3 = new THREE.Vector3();
  function placeLabels(w, h) {
    for (const o of labels) {
      const d = o.userData.el;
      if (!shown(o)) { d.style.display = 'none'; continue; }
      o.getWorldPosition(v3).project(camera);
      if (v3.z > 1) { d.style.display = 'none'; continue; }
      d.style.display = '';
      d.style.transform = `translate(-50%,-50%) translate(${(v3.x * .5 + .5) * w}px,${(-v3.y * .5 + .5) * h}px)`;
    }
  }

  const mat = (c, o = 1) => new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: o, side: THREE.DoubleSide, depthWrite: false });
  const lineMat = (c, dashed) => dashed ? new THREE.LineDashedMaterial({ color: c, dashSize: 4, gapSize: 3, transparent: true }) : new THREE.LineBasicMaterial({ color: c, transparent: true });
  function line(pts, c, dashed) { const g = new THREE.BufferGeometry().setFromPoints(pts.map(p => new THREE.Vector3(...p))); const l = new THREE.Line(g, lineMat(c, dashed)); if (dashed) l.computeLineDistances(); return l; }
  function tube(pts, c, r = 1.4) { const path = new THREE.CurvePath(); for (let i = 1; i < pts.length; i++) path.add(new THREE.LineCurve3(new THREE.Vector3(...pts[i - 1]), new THREE.Vector3(...pts[i]))); return new THREE.Mesh(new THREE.TubeGeometry(path, 64, r, 8, false), new THREE.MeshBasicMaterial({ color: c, transparent: true })); }
  function shape(pts, c, o) { const s = new THREE.Shape(pts.map(([x, y]) => new THREE.Vector2(x, y))); return new THREE.Mesh(new THREE.ShapeGeometry(s), mat(c, o)); }
  function box(w, h, d, c, o) { const g = new THREE.BoxGeometry(w, h, d); const m = new THREE.Mesh(g, mat(c, o)); m.add(new THREE.LineSegments(new THREE.EdgesGeometry(g), new THREE.LineBasicMaterial({ color: c, transparent: true }))); return m; }
  const fade = (obj, a) => { obj.traverse(o => { if (o.material) { o.material.userData.base ??= o.material.opacity; o.material.opacity = o.material.userData.base * a; } if (o.userData.el) o.userData.el.style.opacity = a; }); obj.visible = a > 0.01; };
  // 同じ人なら、青と朱を紫へ寄せる（合成を色で示す）。灰の線は寄せない
  const tint = (obj, k) => obj.traverse(o => { const m = o.material; if (!m || !m.color) return; m.userData.c0 ??= m.color.clone(); if (m.userData.c0.equals(MID)) return; m.color.lerpColors(m.userData.c0, PURPLE, k); });

  /* ① 貸借対照表 */
  const W = 40, D = 16, TH = .12;
  const sheet = new THREE.Group(); scene.add(sheet);
  const vCol = box(W, B + E, D, INK, .06); vCol.position.set(-60 - W / 2, (B + E) / 2, 0); sheet.add(vCol);
  label(tr('V＝資産', 'V = assets'), '', [0, 12, 0], vCol); label(tr('＝B＋E', '= B + E'), 'm', [0, -4, 0], vCol);
  label(tr('貸借対照表', 'Balance sheet'), 't', [-60, B + E + 30, 0], sheet); label(tr('左：投資先', 'Left: uses'), 'm', [-60 - W / 2, B + E + 12, 0], sheet); label(tr('右：集め方', 'Right: sources'), 'm', [-60 + W / 2, B + E + 12, 0], sheet);
  const right = new THREE.Group(); scene.add(right);
  const bBox = box(W, B, D, NAVY, .22); bBox.position.y = (B + E) / 2 - B / 2; right.add(bBox);
  const eBox = box(W, E, D, CORAL, .3); eBox.position.y = -(B + E) / 2 + E / 2; right.add(eBox);
  const boxLabs = [label(tr('B＝負債', 'B = debt'), 'n', [0, 0, 0], bBox), label(tr('E＝純資産', 'E = equity'), 'c', [0, 0, 0], eBox)];
  const R0 = { p: new THREE.Vector3(-60 + W / 2, (B + E) / 2, 0), q: new THREE.Quaternion() };
  const R1 = { p: new THREE.Vector3((B + E) / 2, -W * TH / 2 - 1, 0), q: new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 0, 1), Math.PI / 2) };

  /* ② V の軸と、二人の損益の面 */
  const axis = new THREE.Group(); scene.add(axis);
  axis.add(tube([[0, 0, 0], [VMAX + 8, 0, 0]], MID, .6));
  const head = new THREE.Mesh(new THREE.ConeGeometry(3, 8, 12), new THREE.MeshBasicMaterial({ color: MID, transparent: true })); head.rotation.z = -Math.PI / 2; head.position.set(VMAX + 12, 0, 0); axis.add(head);
  label(tr('満期の会社の価値 V', 'V at the due date'), 'm', [VMAX - 10, -38, 0], axis);
  label('0', 'm', [0, -36, 0], axis); label('B', 'n', [B, -36, 0], axis); label(tr('B＋E', 'B + E'), 'c', [B + E, -36, 0], axis);
  axis.add(line([[B + E, -26, 0], [VMAX, -26, 0]], MID, true));
  label(tr('増えることも、減ることもある', 'may grow, or may shrink'), 'm', [170, -48, 0], axis);

  const op = run => run.some(([, y]) => y < -0.01) ? .38 : .12; // 損の側を濃く、得の側を薄く
  function payoffWall(f, z, c, kinks) {
    const g = new THREE.Group(); g.position.z = z;
    const xs = [0, ...kinks, VMAX];
    const pts = []; for (let i = 0; i < xs.length; i++) { pts.push([xs[i], f(xs[i])]); if (i < xs.length - 1) { const a = f(xs[i]), b = f(xs[i + 1]); if (a * b < 0) pts.push([xs[i] + (xs[i + 1] - xs[i]) * (-a / (b - a)), 0]); } }
    let run = [[pts[0][0], 0]];
    for (const p of pts) { run.push(p); if (p[1] === 0 && run.length > 2) { g.add(shape(run, c, op(run))); run = [p]; } }
    run.push([pts[pts.length - 1][0], 0]); if (run.length > 3) g.add(shape(run, c, op(run)));
    g.add(tube(pts.map(([x, y]) => [x, y, 0]), c, 1.5));
    g.add(line([[0, 0, 0], [VMAX, 0, 0]], MID, true));
    return g;
  }
  const wallS = payoffWall(sh, ZS, CORAL, [B, B + E]); scene.add(wallS);
  const wallC = payoffWall(cr, -ZS, NAVY, [B]); scene.add(wallC);
  const labS = [label(tr('債務者＝コールの買いの形', 'Debtor: shape of buying a call'), 'c', [12, 22, 0], wallS), label(tr('上は開く', 'Open upward'), 'c', [182, 66, 0], wallS), label(tr('損は E で止まる（有限責任）', 'Loss stops at E (limited liability)'), 'c', [40, -54, 0], wallS)];
  const labC = [label(tr('債権者＝プットの売りの形', 'Creditor: shape of selling a put'), 'n', [150, 14, 0], wallC), label(tr('利益は利息まで（図では 0 の高さ）', 'Gain: up to interest (drawn at height 0)'), 'n', [150, -2, 0], wallC), label(tr('損は最大で B', 'Loss: at most B'), 'n', [6, -108, 0], wallC)];
  const kink = new THREE.Group(); scene.add(kink);
  const rect = x => [[x, -105, -ZS - 10], [x, 70, -ZS - 10], [x, 70, ZS + 10], [x, -105, ZS + 10], [x, -105, -ZS - 10]];
  kink.add(line(rect(B), NAVY, true)); kink.add(line(rect(B + E), CORAL, true));
  const kTxt = [
    [label('', 'n', [B, 80, ZS + 10], kink), tr('V＝B：ここより左は、債権者も損', 'V = B: left of here, creditor loses too'), tr('V＝B：債権者への返済の線（同じ人なら、自分に返す）', 'V = B: repayment line to the creditor (same person: repays oneself)')],
    [label('', 'c', [B + E + 4, 94, ZS + 10], kink), tr('V＝B＋E：債務者の損益分岐点', "V = B + E: debtor's break-even point"), tr('V＝B＋E：同じ人の損益分岐点', "V = B + E: same person's break-even point")],
  ];
  const zones = [label(tr('0〜B：二人とも損', '0 to B: both lose'), 'z', [B / 2, 96, -ZS], kink), label(tr('B〜B＋E：債務者だけが損', 'B to B + E: only debtor loses'), 'z', [B + E / 2, 112, -ZS], kink), label(tr('B＋E〜：誰も損をしない', 'From B + E: no one loses'), 'z', [(B + E + VMAX) / 2, 96, -ZS], kink)];

  /* ③ 同じ人なら一本 */
  const sum = tube([[0, -B - E, 0], [VMAX, VMAX - B - E, 0]], PURPLE, 1.8); scene.add(sum);
  const labSum = label(tr('同じ人なら一本：V −（B＋E）', 'Same person, one line: V − (B + E)'), 'p t', [190, 72, 0]);

  /* 満期の V の印と、その V での損益の柱 */
  const vMark = new THREE.Group(); scene.add(vMark);
  const dot = c => { const m = new THREE.Mesh(new THREE.SphereGeometry(3.2, 16, 12), new THREE.MeshBasicMaterial({ color: c, transparent: true })); vMark.add(m); return m; };
  const dotS = dot(CORAL), dotC = dot(NAVY), dotT = dot(PURPLE);
  const vLine = line([[0, -110, -ZS], [0, -110, ZS], [0, 70, ZS], [0, 70, -ZS], [0, -110, -ZS]], VCOL, true); vMark.add(vLine);
  const vLab = label(tr('いまの V', 'V now'), 'v', [0, -122, ZS], vMark);
  const bar = c => { const m = new THREE.Mesh(new THREE.BoxGeometry(5, 1, 5), new THREE.MeshBasicMaterial({ color: c, transparent: true, opacity: .9 })); vMark.add(m); return m; };
  const barS = bar(CORAL), barC = bar(NAVY), barT = bar(PURPLE);
  const setBar = (m, x, y, z) => { m.scale.y = Math.max(.01, Math.abs(y)); m.position.set(x, y / 2, z); };

  /* 段・見る向き */
  const stepsEl = root.querySelector('.cdd__steps'), capEl = root.querySelector('.cdd__cap'), vbox = root.querySelector('.cdd__vbox');
  const CAMS = { sheet: [new THREE.Vector3(-40, 70, 460), new THREE.Vector3(-40, 70, 0)], front: [new THREE.Vector3(50, 40, 520), new THREE.Vector3(50, 30, 0)], side: [new THREE.Vector3(-170, 150, 360), new THREE.Vector3(80, -10, 0)] };
  let cur = 0, goal = 0, prog = 0, camFrom = null, camTo = null, camT = 1;
  function moveCam(name) { camFrom = [camera.position.clone(), target.clone()]; camTo = CAMS[name]; camT = reduce ? 1 : 0; if (reduce) { camera.position.copy(camTo[0]); target.copy(camTo[1]); } }
  function go(i) {
    cur = Math.max(0, Math.min(STEPS.length - 1, i)); goal = STEPS[cur].at; if (reduce) prog = goal;
    stepsEl.querySelectorAll('button').forEach((b, j) => b.setAttribute('aria-pressed', j === cur ? 'true' : 'false'));
    capEl.innerHTML = `<b>${STEPS[cur].h}</b><span>${STEPS[cur].p}</span>`;
    root.classList.toggle('is-merged', cur === 2);
    vbox.classList.toggle('is-dim', cur === 0);
    moveCam(STEPS[cur].cam); setV();
    setPlay(cur >= 1 && !reduce);
  }
  stepsEl.addEventListener('click', e => { const b = e.target.closest('button[data-i]'); if (b) go(+b.dataset.i); });
  root.querySelector('.cdd__views').addEventListener('click', e => { const b = e.target.closest('button[data-cam]'); if (b) moveCam(b.dataset.cam); });

  /* V */
  const vIn = root.querySelector('#cdd-v'), vv = root.querySelector('.cdd__vv'), who = root.querySelector('.cdd__who');
  const r = n => root.querySelector(`[data-r="${n}"]`);
  function setV() {
    const v = +vIn.value; vv.textContent = tr('V＝', 'V = ') + v;
    r(1).textContent = tr(`満期に受け取る ${Math.min(v, B)}／損益 ${sg(cr(v))}`, `Receives ${Math.min(v, B)} at the due date / profit and loss ${sg(cr(v))}`);
    r(2).textContent = tr(`満期に受け取る ${Math.max(0, v - B)}／損益 ${sg(sh(v))}`, `Receives ${Math.max(0, v - B)} at the due date / profit and loss ${sg(sh(v))}`);
    r(3).textContent = tr(`満期に受け取る ${v}／損益 ${sg(v - B - E)}`, `Receives ${v} at the due date / profit and loss ${sg(v - B - E)}`);
    const lc = -cr(v), ls = Math.max(0, -sh(v));
    who.innerHTML = cur === 2 ? tr(`同じ人なら（紫）、損も得も全部その人に戻る（損益 ${sg(v - B - E)}）。ほかに損を受け持つ人はいない`, `If the same person (purple), all the loss and all the gain come back to that person (profit and loss ${sg(v - B - E)}). There is no other person to take on the loss`)
      : (lc > 0 && ls > 0) ? tr(`損をしているのは、<span class="c">債務者（${ls}）</span>と<span class="n">債権者（${lc}）</span>。債務者の損は E で止まり、残りは債権者が受け持つ`, `Those losing are <span class="c">the debtor (${ls})</span> and <span class="n">the creditor (${lc})</span>. The debtor's loss stops at E, and the creditor takes on the rest`)
      : ls > 0 ? tr(`損をしているのは、<span class="c">債務者だけ（${ls}）</span>。債権者は B を全額受け取る`, `The one losing is <span class="c">only the debtor (${ls})</span>. The creditor receives all of B`)
      : tr(`誰も損をしていない。増えた分は<span class="c">債務者</span>のもの（+${v - B - E}）`, `No one is losing. What has grown belongs to <span class="c">the debtor</span> (+${v - B - E})`);
    dotS.position.set(v, sh(v), 0); dotC.position.set(v, cr(v), 0); dotT.position.set(v, v - B - E, 0);
    vLine.position.x = v; vLab.position.x = v; vLab.userData.el.textContent = tr('いまの V＝', 'V now = ') + v;
    const zi = v < B ? 0 : v < B + E ? 1 : 2; zones.forEach((l, i) => l.userData.el.classList.toggle('on', i === zi));
  }
  vIn.addEventListener('input', setV);
  const playBtn = root.querySelector('.cdd__play');
  let playing = false, vPos = 160, vDir = -1, lastStep = 0;
  function setPlay(on) { if (on === playing) return; playing = on; vPos = +vIn.value; playBtn.textContent = on ? tr('止める', 'Stop') : tr('再生：企業価値 V を動かす', 'Play: move the company value V'); playBtn.setAttribute('aria-pressed', on ? 'true' : 'false'); if (on && cur === 0) go(1); }
  playBtn.addEventListener('click', () => setPlay(!playing));
  vIn.addEventListener('pointerdown', () => setPlay(false));
  vbox.addEventListener('click', e => { const b = e.target.closest('button[data-v]'); if (b) { setPlay(false); vIn.value = b.dataset.v; setV(); } });

  /* 横のドラッグで回す（縦はページの送りに残す） */
  const canvas = renderer.domElement;
  let drag = null;
  canvas.addEventListener('pointerdown', e => { drag = { x: e.clientX, y: e.clientY }; camT = 1; canvas.setPointerCapture(e.pointerId); });
  canvas.addEventListener('pointermove', e => {
    if (!drag) return;
    const dx = e.clientX - drag.x, dy = e.pointerType === 'mouse' ? e.clientY - drag.y : 0; drag = { x: e.clientX, y: e.clientY };
    const off = camera.position.clone().sub(target), s = new THREE.Spherical().setFromVector3(off);
    s.theta -= dx * .006; s.phi = Math.max(.2, Math.min(Math.PI / 2 + .3, s.phi - dy * .006));
    camera.position.copy(target).add(off.setFromSpherical(s));
  });
  const endDrag = () => { drag = null; };
  canvas.addEventListener('pointerup', endDrag); canvas.addEventListener('pointercancel', endDrag);

  /* 毎フレーム：進み具合 prog（0〜3）から、各部品の形と濃さを決める */
  function apply() {
    const fall = ease(clamp(prog)), rise = ease(clamp(prog - 1)), merge = ease(clamp(prog - 2)), m2 = merge > .5;
    fade(sheet, 1 - fall);
    right.position.lerpVectors(R0.p, R1.p, fall); right.quaternion.slerpQuaternions(R0.q, R1.q, fall);
    right.scale.set(1 + (TH - 1) * fall, 1, 1 + ((2 * ZS + 24) / D - 1) * rise * (1 - merge));
    fade(axis, fall);
    const z = ZS * (1 - merge);
    for (const [w, s, labs] of [[wallS, 1, labS], [wallC, -1, labC]]) { w.position.z = s * z; w.scale.y = Math.max(.001, rise); fade(w, rise * (1 - .55 * merge)); labs.forEach(l => { l.userData.el.style.opacity = rise * (1 - merge); }); }
    fade(kink, rise); tint(kink, merge); tint(wallS, merge); tint(wallC, merge); tint(right, merge);
    kTxt.forEach(([l, a, b]) => { l.userData.el.textContent = m2 ? b : a; l.userData.el.classList.toggle('p', m2); });
    boxLabs.concat(labS, labC).forEach(l => l.userData.el.classList.toggle('p', m2));
    zones.forEach(l => { l.userData.el.style.opacity = rise * (1 - merge) * (l.userData.el.classList.contains('on') ? 1 : .35); });
    fade(sum, merge); labSum.userData.el.style.opacity = merge; labSum.visible = merge > .01;
    vMark.visible = rise > .5; dotS.position.z = z; dotC.position.z = -z;
    dotS.visible = dotC.visible = !m2; dotT.visible = m2;
    const v = +vIn.value; setBar(barS, v, sh(v), z); setBar(barC, v, cr(v), -z); setBar(barT, v, v - B - E, 0);
    barS.visible = barC.visible = !m2; barT.visible = m2;
  }

  let w0 = 0, h0 = 0;
  function resize() { const w = stage.clientWidth, h = stage.clientHeight; if (!w || !h || (w === w0 && h === h0)) return; w0 = w; h0 = h; renderer.setSize(w, h, false); camera.aspect = w / h;
    // 狭い幅では、横の見える範囲をおおよそ保つよう、縦の視野を広げる
    camera.fov = camera.aspect >= 1.25 ? 32 : 2 * Math.atan(Math.tan(16 * Math.PI / 180) * 1.25 / camera.aspect) * 180 / Math.PI;
    camera.updateProjectionMatrix(); }
  let last = performance.now(), on = false, onScreen = true;
  function frame(now) {
    const dt = Math.min(.1, (now - last) / 1000); last = now;
    resize();
    if (playing) {
      if (reduce) { if (now - lastStep > 700) { vPos += vDir * 20; lastStep = now; } } else vPos += vDir * dt * 45;
      if (vPos <= 0) { vPos = 0; vDir = 1; } if (vPos >= VMAX) { vPos = VMAX; vDir = -1; }
      const n = Math.round(vPos); if (+vIn.value !== n) { vIn.value = n; setV(); }
    }
    if (prog !== goal) { const d = goal - prog, s = dt / 1.1; prog = Math.abs(d) <= s ? goal : prog + Math.sign(d) * s; }
    if (camT < 1 && camTo) { camT = Math.min(1, camT + dt / 1.2); const k = ease(camT); camera.position.lerpVectors(camFrom[0], camTo[0], k); target.lerpVectors(camFrom[1], camTo[1], k); }
    camera.lookAt(target);
    apply(); renderer.render(scene, camera); placeLabels(w0, h0);
  }
  const loop = () => renderer.setAnimationLoop(on && onScreen ? frame : null);
  new IntersectionObserver(es => { onScreen = es[es.length - 1].isIntersecting; last = performance.now(); loop(); }).observe(stage);
  canvas.addEventListener('webglcontextlost', () => { on = false; loop(); root.hidden = true; if (flat) flat.style.display = flatDisplay; });

  camera.position.copy(CAMS.sheet[0]); target.copy(CAMS.sheet[1]);
  setV(); go(0); prog = 0;

  return {
    toggle() {
      on = !on;
      root.hidden = !on; if (flat) flat.style.display = on ? 'none' : flatDisplay;
      if (!on) setPlay(false);
      last = performance.now(); loop();
      return on;
    },
  };
}
