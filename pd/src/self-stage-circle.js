/* 自己と発達段階の円（試し）
   独立ページ reader/self-stage-circle.html と、精神の発達段階とは（reader/developmental-stages.html）の両方で、
   <div class="ssc" data-self-stage-circle></div> の中に図を描く。
   元は pjdhiro と組んだ作業用の図（図 1−17・2026-12-02）。公開にあたって、軸の語（自分／自分以外・内側／外側）を足し、
   端の「内部世界」「外部世界」を外した（pjdhiro 2026-12-02）。
   四つの輪の語の縮めと訳・段階の名の訳・φ・ψ・Being の値・6 の帯を 6.5〜7 の枠まで広げた読み・名の角度は Claude の仮。
   語の出どころは Cook-Greuter 2013（頁は独立ページの出典の段）。 */
(function () {
  'use strict';

  var R = 170;
  /* 段階・四つの輪・円の周りの語・軸の語は reader/self-stage-circle.json から読む（同じデータを誰でも使えるように、ページの横に置いて公開する）。
     JSON の場所は、この js の場所から引く（読み物のどのページに埋め込んでも同じ JSON を読む） */
  var SCRIPT = document.currentScript;
  var DATA_URL = new URL('../reader/self-stage-circle.json', SCRIPT ? SCRIPT.src : location.href).href;
  var STAGES, RINGS, AROUND, AXES, DEFAULT;

  function load(d) {
    /* 段階のボタン：[番号, Loevinger の名, もう一つの名, [φ, ψ, Being の外の端, Being の内の端, 輪の目立たせの番号]] */
    STAGES = d.stages.map(function (g) { return [g.stage, g.loevinger, g.other, [g.phi, g.psi, g.being[0], g.being[1], g.ring]]; });
    RINGS = d.rings.map(function (g) { return [g.name, g.words]; });
    AROUND = d.around.map(function (z) { return [z.angle, z.word]; });
    AXES = d.axes;
    DEFAULT = STAGES.filter(function (g) { return g[0] === d.default_stage; })[0] || STAGES[0];
  }

  function P(t, k) { var a = (-90 - t) * Math.PI / 180; k = k || R; return [k * Math.cos(a), -k * Math.sin(a)]; }
  function f1(v) { return v.toFixed(1); }
  function arc(a, b, k, c, w, d) {
    var p = '', q;
    for (var t = a; t < b; t += 2) { q = P(t, k); p += (p ? 'L' : 'M') + f1(q[0]) + ' ' + f1(q[1]); }
    q = P(b, k); p += (p ? 'L' : 'M') + f1(q[0]) + ' ' + f1(q[1]);
    return '<path d="' + p + '" fill="none" stroke="' + c + '" stroke-width="' + w + '"' + (d || '') + '/>';
  }
  function tx(p, t, n, c, m, extra) {
    return '<text x="' + f1(p[0]) + '" y="' + f1(p[1]) + '" text-anchor="' + n + '"' + (c ? ' style="fill:' + c + '"' : '') +
      (m ? ' class="ssc-m"' : '') + (extra || '') + '>' + t + '</text>';
  }
  /* 矢じりは id で引く marker を使わず、path で描く（小窓の写しで id が外れても消えないように） */
  function head(tip, from, c) {
    var dx = tip[0] - from[0], dy = tip[1] - from[1], L = Math.sqrt(dx * dx + dy * dy) || 1;
    dx /= L; dy /= L;
    var s = 11, w = 6;
    var b1 = [tip[0] - dx * s - dy * w, tip[1] - dy * s + dx * w], b2 = [tip[0] - dx * s + dy * w, tip[1] - dy * s - dx * w];
    return '<path d="M' + f1(b1[0]) + ' ' + f1(b1[1]) + 'L' + f1(tip[0]) + ' ' + f1(tip[1]) + 'L' + f1(b2[0]) + ' ' + f1(b2[1]) +
      '" fill="none" stroke="' + c + '" stroke-width="2"/>';
  }
  function curve(A, C, B, c, w) {
    return '<path d="M' + f1(A[0]) + ' ' + f1(A[1]) + 'Q' + f1(C[0]) + ' ' + f1(C[1]) + ' ' + f1(B[0]) + ' ' + f1(B[1]) +
      '" fill="none" stroke="' + c + '" stroke-width="' + w + '"/>' + head(B, C, c);
  }
  function ev(a, b, t, c, kind) {
    var p = P(a, R - 26), q = P(b, R - 26), m = P((a + b) / 2, R - 92);
    var lp = kind === 'a' ? P((a + b) / 2, R - 84) : P(a + 4, R - 46);
    return curve(p, m, q, c, 2.2) + tx(lp, t, 'middle', c);
  }

  function build(root) {
    var S = DEFAULT[3][4];
    root.innerHTML =
      '<div class="ssc__ctrl">' +
      '<label>φ<input class="ssc-f" type="range" min="-90" max="180" aria-label="境目 φ の角度"><b class="ssc-fo"></b></label>' +
      '<label>ψ<input class="ssc-y" type="range" min="-90" max="180" aria-label="境目 ψ の角度"><b class="ssc-yo"></b></label>' +
      '<label class="ssc__being">Being<input class="ssc-k2" type="range" min="-180" max="-90" aria-label="Being の内の端の角度">〜' +
      '<input class="ssc-k" type="range" min="-90" max="180" aria-label="Being の外の端の角度"><b class="ssc-ko"></b></label>' +
      '</div>' +
      '<div class="ssc__body">' +
      '<svg class="ssc__svg" viewBox="-560 -540 1010 1050" role="img" aria-label="自己と発達段階の円の図"></svg>' +
      '<div class="ssc__stages" role="group" aria-label="段階を選ぶ">' +
      '<p class="ssc__stages-title">段階（Loevinger の名／Cook-Greuter が並べるもう一つの名）</p></div>' +
      '</div>';
    var s = root.querySelector('svg'), r = root.querySelector('.ssc-f'), w = root.querySelector('.ssc-y'),
      k = root.querySelector('.ssc-k'), k2 = root.querySelector('.ssc-k2'), box = root.querySelector('.ssc__stages');
    var buttons = STAGES.map(function (g) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = g[0] + '　' + g[1] + (g[2] ? '／' + g[2] : '');
      b.addEventListener('click', function () {
        var v = g[3];
        r.value = v[0]; w.value = v[1]; k.value = v[2]; k2.value = v[3]; S = v[4];
        draw();
      });
      box.appendChild(b);
      return b;
    });

    function draw() {
      var f = +r.value, y = +w.value, j = +k.value;
      root.querySelector('.ssc-ko').textContent = j + '°';
      root.querySelector('.ssc-yo').textContent = y + '°';
      root.querySelector('.ssc-fo').textContent = f + '°';
      var o = '';
      /* 軸 */
      o += '<path d="M-235 0H235" stroke="#17211f"/>' + head([235, 0], [200, 0], '#17211f');
      o += '<path d="M0 225V-170" stroke="#17211f"/><path d="M0 -170V-235" stroke="#17211f" stroke-dasharray="3 5"/>' + head([0, -235], [0, -200], '#17211f');
      o += '<path d="M-60 -170H60" stroke="#17211f" stroke-width="2"/>';
      AROUND.forEach(function (z) {
        var q = P(z[0], R + 115);
        o += '<text x="' + f1(q[0]) + '" y="' + f1(q[1] + 5) + '" text-anchor="middle" class="ssc-around">' + z[1] + '</text>';
      });
      o += arc(-180, Math.max(f, -180), R, '#c9d1ce', 3) + arc(y, 180, R, '#c9d1ce', 3) + arc(+k2.value, j, R - 16, '#f0b400', 8);
      for (var g = 0; g < 24; g++) {
        var d = (y - f) / 24, g1 = P(f + g * d), g2 = P(f + (g + 1) * d + .15);
        o += '<path d="M' + f1(g1[0]) + ' ' + f1(g1[1]) + 'L' + f1(g2[0]) + ' ' + f1(g2[1]) + '" stroke="#8e2fc9" stroke-width="10" stroke-opacity="' +
          (.15 + .85 * Math.sin(Math.PI * (g + .5) / 24)).toFixed(2) + '"/>';
      }
      o += tx([240, 20], 'ℝ', 'start', 0, 1) + tx([10, -228], 'i', 'start', 0, 1);
      o += tx([68, -178], 'i', 'start') + tx([8, 198], '−i', 'start') + tx([178, -8], '1', 'start') + tx([-178, -8], '−1', 'end');
      /* 軸の語（pjdhiro 2026-12-02：横は自分と自分以外、縦は内側と外側を併記する） */
      var B = ' font-weight="bold"';
      o += tx([-240, 6], AXES.horizontal.left, 'end', 0, 0, B) + tx([262, 6], AXES.horizontal.right, 'start', 0, 0, B);
      o += tx([-8, -250], AXES.vertical.top[0], 'end', 0, 0, B) + tx([-8, -228], AXES.vertical.top[1], 'end', 0, 0, B);
      o += tx([-8, 222], AXES.vertical.bottom[0], 'end', 0, 0, B) + tx([-8, 244], AXES.vertical.bottom[1], 'end', 0, 0, B);
      var q = P(f), l = P(f, R + 18);
      o += '<circle cx="' + f1(q[0]) + '" cy="' + f1(q[1]) + '" r="7" fill="#c05a00"/>' + tx([l[0], l[1] + 5], '境目 φ', l[0] < 0 ? 'end' : 'start', '#c05a00');
      var q2 = P(y), l2 = P(y, R + 18);
      o += '<circle cx="' + f1(q2[0]) + '" cy="' + f1(q2[1]) + '" r="7" fill="#00838f"/>' + tx([l2[0], l2[1] + 5], '境目 ψ', l2[0] < 0 ? 'end' : 'start', '#00838f');
      o += tx([100, -320], '紫の帯：自己（境目 φ から境目 ψ まで）', 'start', '#8e2fc9');
      o += tx([100, -297], '黄の線：Being（対象化できる範囲）', 'start', '#a87b00');
      o += tx([100, -274], '赤の線：Falling。i から自己へ向かう', 'start', '#e00020');
      var sp = y - f;
      o += ev(f + sp * .15, f - 35, '能動＝Doing', '#1a8f3c', 'a') + ev(f - 80, f + sp * .45, '受動', '#1f5fd0', 'p');
      var Bf = P(f + (y - f) * .8, R - 30), A = P(180, R - 6), C = P((f + y) / 2 + 40, R - 150);
      o += curve(A, C, Bf, '#e00020', 3.6);
      o += tx([.25 * A[0] + .5 * C[0] + .25 * Bf[0] - 10, .25 * A[1] + .5 * C[1] + .25 * Bf[1]], 'Falling', 'end', '#e00020');
      /* 四つの輪：−i から i までを十二の枠に割り、1〜6 を 0°〜150° に置く。6 の語は 6.5 の枠の真ん中（Claude の置き方） */
      RINGS.forEach(function (gr, ri) {
        var rr = R + 178 + ri * 40, nn = gr[1].length, NS = 12;
        o += arc(0, 180, rr, '#b9c3bf', 14, ' stroke-opacity="0.35" stroke-linecap="round"');
        o += arc(180 * S / NS, 180 * (S === 9 ? 12 : S + 1) / NS, rr, '#a01c6c', 14, ' stroke-opacity="0.25"');
        gr[1].forEach(function (word, wi) {
          var t = 180 * (wi === 9 ? 10.5 : wi + .5) / NS, p = P(t, rr), rt = t < 90 ? t : t - 180;
          o += '<text x="' + f1(p[0]) + '" y="' + f1(p[1] + 5) + '" text-anchor="middle" class="ssc-ring' + (wi === S ? ' is-on' : '') +
            '" transform="rotate(' + rt + ' ' + f1(p[0]) + ' ' + f1(p[1]) + ')">' + word + '</text>';
        });
        var e = P(180, rr);
        o += tx([e[0] + 12, e[1] + 5], gr[0], 'start', '#6b7672');
      });
      s.innerHTML = o;
      buttons.forEach(function (b, i) {
        var on = STAGES[i][3][4] === S;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
    }

    r.value = DEFAULT[3][0]; w.value = DEFAULT[3][1]; k.value = DEFAULT[3][2]; k2.value = DEFAULT[3][3];
    k2.addEventListener('input', draw);
    k.addEventListener('input', draw);
    r.addEventListener('input', function () { if (+w.value < +r.value) w.value = r.value; draw(); });
    w.addEventListener('input', function () { if (+w.value < +r.value) r.value = w.value; draw(); });
    draw();
  }

  function init() {
    var els = Array.prototype.filter.call(document.querySelectorAll('[data-self-stage-circle]'), function (el) {
      return !el.getAttribute('data-ssc-ready');
    });
    if (!els.length) return;
    els.forEach(function (el) { el.setAttribute('data-ssc-ready', '1'); });
    fetch(DATA_URL).then(function (res) {
      if (!res.ok) throw new Error(res.status);
      return res.json();
    }).then(function (d) {
      load(d);
      els.forEach(build);
    }).catch(function () {
      els.forEach(function (el) { el.textContent = '図のデータ（self-stage-circle.json）を読めませんでした。'; });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
