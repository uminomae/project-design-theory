/* 能動・受動と Falling を、自他と認知の円に置く（試し）
   独立ページ reader/self-stage-circle.html と、自我の発達段階とは（reader/developmental-stages.html）の両方で、
   <div class="ssc" data-self-stage-circle></div> の中に図を描く。
   元は pjdhiro と組んだ作業用の図（図 1−17・2026-12-02）。公開にあたって、軸の語（自分／自分以外・内側／外側）を足し、
   端の「内部世界」「外部世界」を外した（pjdhiro 2026-12-02）。
   四つの輪の語（原典の訳ではなく Claude の言葉）・段階の名の訳・φ・ψ・Being の値・名の角度は Claude の仮。6 の帯を 6.5〜7 の枠まで広げる範囲は pjdhiro の解釈（6.5・7 は pjdhiro の仮説）。
   語の出どころは Cook-Greuter 2013（頁は独立ページの出典の段）。 */
(function () {
  'use strict';

  var R = 170;
  /* 段階・四つの輪・円の周りの語・軸の語は reader/self-stage-circle.json から読む（同じデータを誰でも使えるように、ページの横に置いて公開する）。
     JSON の場所は、この js の場所から引く（読み物のどのページに埋め込んでも同じ JSON を読む） */
  var SCRIPT = document.currentScript;
  var DATA_URL = new URL('../reader/self-stage-circle.json', SCRIPT ? SCRIPT.src : location.href).href;
  var VIEW_3D_URL = new URL('./self-stage-circle-3d.js', SCRIPT ? SCRIPT.src : location.href).href;
  /* 英語のページ（html の lang が en）では、字を self-stage-circle-en.json の対訳で出す（2026-12-29） */
  var WORDS_URL = /^en/i.test(document.documentElement.lang) ? new URL('../reader/self-stage-circle-en.json', DATA_URL).href : '';
  var WORDS = {};
  function T(s) { return Object.prototype.hasOwnProperty.call(WORDS, s) ? WORDS[s] : s; }
  function translate(o) {
    if (typeof o === 'string') return T(o);
    if (Array.isArray(o)) return o.map(translate);
    if (o && typeof o === 'object') { var n = {}; Object.keys(o).forEach(function (k) { n[k] = translate(o[k]); }); return n; }
    return o;
  }
  var STAGES, RINGS, AROUND, AXES, DEFAULT, TIMELINE, LINKS, C, LEGEND, ACT;

  function load(d) {
    STAGES = d.stages;
    TIMELINE = d.timeline;
    RINGS = d.rings.map(function (g) { return [g.name, g.words]; });
    AROUND = d.around.map(function (z) { return [z.angle, z.word]; });
    AXES = d.axes;
    /* 色・凡例・能動と受動と Falling の札も JSON から読む（デザインフローの円に重ねた図と同じ正本にする・2026-12-12） */
    C = d.colors;
    LEGEND = d.legend.map(function (z) { return [z.text, C[z.color]]; });
    ACT = d.actions;
    /* 図の中のリンク（JSON の links）。行き先は JSON の置き場から引き、図を埋めたページ自身は外す（2026-12-09） */
    LINKS = (d.links || []).map(function (k) { return { label: k.label, href: new URL(k.href, DATA_URL).href }; })
      .filter(function (k) { return new URL(k.href).pathname !== location.pathname; });
    DEFAULT = STAGES.filter(function (g) { return g.stage === d.default_stage; })[0] || STAGES[0];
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
  function head(tip, from, c, sw) {
    sw = sw || 2;
    var dx = tip[0] - from[0], dy = tip[1] - from[1], L = Math.sqrt(dx * dx + dy * dy) || 1;
    dx /= L; dy /= L;
    var s = 11 + sw * 1.5, w = 6 + sw;
    var b1 = [tip[0] - dx * s - dy * w, tip[1] - dy * s + dx * w], b2 = [tip[0] - dx * s + dy * w, tip[1] - dy * s - dx * w];
    return '<path d="M' + f1(b1[0]) + ' ' + f1(b1[1]) + 'L' + f1(tip[0]) + ' ' + f1(tip[1]) + 'L' + f1(b2[0]) + ' ' + f1(b2[1]) +
      '" fill="none" stroke="' + c + '" stroke-width="' + sw + '" stroke-linejoin="round"/>';
  }
  function curve(A, C, B, c, w) {
    return '<path d="M' + f1(A[0]) + ' ' + f1(A[1]) + 'Q' + f1(C[0]) + ' ' + f1(C[1]) + ' ' + f1(B[0]) + ' ' + f1(B[1]) +
      '" fill="none" stroke="' + c + '" stroke-width="' + w + '"/>' + head(B, C, c, w > 5 ? w * .7 : 2);
  }
  function ev(a, b, t, c, kind) {
    var p = P(a, R - 26), q = P(b, R - 26), m = P((a + b) / 2, R - 92);
    var lp = kind === 'a' ? P((a + b) / 2, R - 84) : P(a + 4, R - 46);
    return curve(p, m, q, c, 2.2) + tx(lp, t, 'middle', c);
  }

  /* 自己の帯の形（図 1−13 から）：二面・いくつもの声は切れ目、混ざる・流れるは破線で描く */
  var GAPS = { two: [11, 12], several: [7, 8, 15, 16] };
  var DASH = ' stroke-dasharray="2 4"';

  function build(root) {
    var cur = DEFAULT;
    var has3D = root.hasAttribute('data-ssc-3d'), view3D = null;
    var svg = '<svg class="ssc__svg" viewBox="-560 -540 1010 1050" role="img" aria-label="' + T('能動・受動と Falling を自他と認知の円に置いた図') + '"></svg>';
    root.innerHTML =
      '<div class="ssc__bar"><div class="ssc__bar-actions">' + (has3D ?
        '<button type="button" class="ssc__3d-toggle" aria-pressed="false">' + T('3Dで見る') + '</button>' +
        '<button type="button" class="ssc__3d-front" hidden>' + T('正面に戻す') + '</button>' : '') +
      '<button type="button" class="ssc__zoom" aria-expanded="false">' + T('拡大する') + '</button></div>' +
      (has3D ?
        '<div class="ssc__time" role="group" aria-label="' + T('時間と点群') + '" hidden>' +
        '<button type="button" class="ssc__time-play">' + T('再生') + '</button>' +
        '<label class="ssc__time-field"><span>' + T('年齢') + ' <span class="ssc__time-value"></span></span>' +
        '<input class="ssc__time-range" aria-label="' + T('年齢') + '" type="range" min="0" step="1"></label></div>' : '') +
      '</div>' + (has3D ? '<p class="ssc__3d-status" role="status" hidden></p>' : '') +
      '<div class="ssc__body">' +
      (has3D ? '<div class="ssc__figure">' + svg + '<canvas class="ssc__3d-canvas" hidden tabindex="0" ' +
        'aria-label="' + T('0歳の面から奥へ年齢が進み、段階ごとの区画に点が増える図。再生すると、その年齢の段階に切り替わります。ドラッグまたは矢印キーで回転できます。Homeキーで正面に戻ります。') + '"></canvas></div>' : svg) +
      '<div class="ssc__stages" role="group" aria-label="' + T('段階を選ぶ') + '">' +
      '<p class="ssc__stages-title">' + T('段階（Cook-Greuter の名／もう一つの名）') + '</p></div>' +
      '</div>';
    var s = root.querySelector('svg'), box = root.querySelector('.ssc__stages');
    var buttons = STAGES.map(function (g) {
      var b = document.createElement('button');
      b.type = 'button';
      b.textContent = g.stage + '　' + g.name + (g.other ? (WORDS_URL ? ' / ' : '／') + g.other : '');
      /* 1〜4 は原典の年齢の目安、4/5〜6 は p.19 の標本での割合を添える（pjdhiro 2026-12-03） */
      if (g.age) {
        var a = document.createElement('span');
        a.className = 'ssc__age';
        a.textContent = g.age;
        b.appendChild(a);
      }
      b.addEventListener('click', function () {
        /* 手で選んだら再生を止める（止めないと、次の年齢で選び直される） */
        if (view3D) view3D.stop();
        cur = g; draw();
      });
      box.appendChild(b);
      return b;
    });

    function draw() {
      var f = cur.phi, y = cur.psi, j = cur.being[0], S = cur.ring;
      var o = '';
      /* 3D もこの図を使い、まとまりごとの描画順を保つ。 */
      function startLayer(name) { if (has3D) o += '<g data-ssc-layer="' + name + '">'; }
      function endLayer() { if (has3D) o += '</g>'; }
      startLayer('axes');
      /* 軸 */
      o += '<path d="M-235 0H235" stroke="' + C.line + '"/>' + head([235, 0], [200, 0], C.line);
      o += '<path d="M0 225V-170" stroke="' + C.line + '"/><path d="M0 -170V-235" stroke="' + C.line + '" stroke-dasharray="3 5"/>' + head([0, -235], [0, -200], C.line);
      o += '<path d="M-60 -170H60" stroke="' + C.line + '" stroke-width="2"/>';
      AROUND.forEach(function (z) {
        var q = P(z[0], R + 115);
        o += '<text x="' + f1(q[0]) + '" y="' + f1(q[1] + 5) + '" text-anchor="middle" class="ssc-around">' + z[1] + '</text>';
      });
      o += arc(-180, Math.max(f, -180), R, C.quiet, 3) + arc(y, 180, R, C.quiet, 3);
      endLayer();
      /* 前の段階を含む（0 から φ まで）・同一化する相手・持つこと（図 1−13 の値） */
      startLayer('relations');
      if (cur.includes_previous && f > 0) o += arc(0, f, R, C.previous, 5);
      var idn = cur.identify;
      if (idn) o += arc(idn.from, idn.to, R + 12, C.identify, 6, idn.kind === 'bounded' || idn.kind === 'joined' ? '' : DASH);
      var own = cur.own;
      if (own) o += arc(own.from, own.to, R + 24, C.own, 3, own.style === 'non-possessive' ? DASH : '');
      endLayer();
      startLayer('being');
      o += arc(cur.being[1], j, R - 16, C.being, 8);
      endLayer();
      startLayer('self');
      var gaps = GAPS[cur.self_form] || [], dashed = cur.self_form === 'mixed' || cur.self_form === 'flowing';
      for (var g = 0; g < 24; g++) {
        if (gaps.indexOf(g) >= 0 || (dashed && g % 2)) continue;
        var d = (y - f) / 24, g1 = P(f + g * d), g2 = P(f + (g + 1) * d + .15);
        o += '<path d="M' + f1(g1[0]) + ' ' + f1(g1[1]) + 'L' + f1(g2[0]) + ' ' + f1(g2[1]) + '" stroke="' + C.self + '" stroke-width="10" stroke-opacity="' +
          (.15 + .85 * Math.sin(Math.PI * (g + .5) / 24)).toFixed(2) + '"/>';
      }
      endLayer();
      startLayer('labels');
      o += tx([240, 20], 'ℝ', 'start', 0, 1) + tx([10, -228], 'i', 'start', 0, 1);
      o += tx([68, -178], 'i', 'start') + tx([8, 198], '−i', 'start') + tx([178, -8], '1', 'start') + tx([-178, -8], '−1', 'end');
      /* 軸の語（pjdhiro 2026-12-02：横は自分と自分以外、縦は内側と外側を併記する。2026-12-13 に認知の語を足し、問いの印を外した） */
      var B = ' font-weight="bold"';
      o += tx([-240, 6], AXES.horizontal.left, 'end', 0, 0, B) + tx([262, 6], AXES.horizontal.right, 'start', 0, 0, B);
      /* 縦の軸の語は行を積む：上は外から中心へ（最後の行が y −228）、下は中心から外へ（最初の行が y 222）（2026-12-13） */
      var vt = AXES.vertical.top, vb = AXES.vertical.bottom;
      vt.forEach(function (w, k) { o += tx([-8, -228 - 22 * (vt.length - 1 - k)], w, 'end', 0, 0, B); });
      vb.forEach(function (w, k) { o += tx([-8, 222 + 22 * k], w, 'end', 0, 0, B); });
      var q = P(f), l = P(f, R + 18);
      o += '<circle cx="' + f1(q[0]) + '" cy="' + f1(q[1]) + '" r="7" fill="' + C.line + '"/>' + tx([l[0], l[1] + 5], T('境目 φ'), l[0] < 0 ? 'end' : 'start');
      var q2 = P(y), l2 = P(y, R + 18);
      o += '<circle cx="' + f1(q2[0]) + '" cy="' + f1(q2[1]) + '" r="7" fill="' + C.line + '"/>' + tx([l2[0], l2[1] + 5], T('境目 ψ'), l2[0] < 0 ? 'end' : 'start');
      endLayer();
      startLayer('legend');
      LEGEND.forEach(function (z, i) {
        o += tx([80, 300 + i * 22], z[0], 'start', z[1]);
      });
      LINKS.forEach(function (k, i) {
        o += '<a class="ssc__link" href="' + k.href + '">' + tx([80, 466 + i * 26], k.label, 'start', C.link, 0, ' text-decoration="underline" font-weight="700" font-size="19"') + '</a>';
      });
      endLayer();
      var sp = y - f;
      startLayer('action');
      o += ev(f + sp * .15, f - 35, ACT.active.label, C[ACT.active.color], 'a') + ev(f - 80, f + sp * .45, ACT.passive.label, C[ACT.passive.color], 'p');
      endLayer();
      startLayer('falling');
      var Bf = P(f + (y - f) * .8, R - 30), A = P(180, R - 6), Cq = P((f + y) / 2 + 40, R - 150);
      /* Falling はどの線よりも太く（pjdhiro 2026-12-02：3 倍） */
      o += curve(A, Cq, Bf, C[ACT.falling.color], 16);
      o += tx([.25 * A[0] + .5 * Cq[0] + .25 * Bf[0] - 10, .25 * A[1] + .5 * Cq[1] + .25 * Bf[1]], ACT.falling.label, 'end', C[ACT.falling.color]);
      endLayer();
      /* 四つの輪：−i から i までを十二の枠に割り、1〜6 を 0°〜150° に置く。6 の語は 6.5 の枠の真ん中（Claude の置き方） */
      RINGS.forEach(function (gr, ri) {
        startLayer('ring-' + ri);
        var rr = R + 178 + ri * 40, nn = gr[1].length, NS = 12;
        o += arc(0, 180, rr, C.ring, 14, ' stroke-opacity="0.35" stroke-linecap="round"');
        o += arc(180 * S / NS, 180 * (S === 9 ? 12 : S + 1) / NS, rr, C.ring_on, 14, ' stroke-opacity="0.25"');
        gr[1].forEach(function (word, wi) {
          var t = 180 * (wi === 9 ? 10.5 : wi + .5) / NS, p = P(t, rr), rt = t < 90 ? t : t - 180;
          o += '<text x="' + f1(p[0]) + '" y="' + f1(p[1] + 5) + '" text-anchor="middle" class="ssc-ring' + (wi === S ? ' is-on' : '') +
            '" transform="rotate(' + rt + ' ' + f1(p[0]) + ' ' + f1(p[1]) + ')">' + word + '</text>';
        });
        var e = P(180, rr);
        o += tx([e[0] + 12, e[1] + 5], gr[0], 'start', C.ring_name);
        endLayer();
      });
      s.innerHTML = o;
      buttons.forEach(function (b, i) {
        var on = STAGES[i] === cur;
        b.classList.toggle('is-on', on);
        b.setAttribute('aria-pressed', on ? 'true' : 'false');
      });
      if (view3D) view3D.refresh();
    }

    /* 3D の再生・年齢のつまみから、その年齢の段階を選ぶ（2026-12-06） */
    function selectStage(code) {
      if (cur.stage === code) return;
      var g = STAGES.filter(function (x) { return x.stage === code; })[0];
      if (g) { cur = g; draw(); }
    }

    if (has3D) {
      var toggle3D = root.querySelector('.ssc__3d-toggle');
      var status3D = root.querySelector('.ssc__3d-status');
      toggle3D.addEventListener('click', function () {
        if (view3D) { view3D.toggle(); return; }
        toggle3D.disabled = true;
        status3D.hidden = false;
        status3D.textContent = T('3D表示を準備しています。');
        import(VIEW_3D_URL).then(function (module) {
          view3D = module.createView(root, s, R, STAGES, TIMELINE, selectStage, T);
          view3D.toggle();
        }).catch(function () {
          status3D.textContent = T('3Dを表示できないため、元の図を表示しています。');
          toggle3D.disabled = false;
        });
      });
    }

    /* 拡大：図をほぼ画面いっぱいの窓（modal）に出す。もう一度押す・Esc・外側のクリックで戻る */
    var zoom = root.querySelector('.ssc__zoom'), back = null, place = null;
    function close() {
      if (!root.classList.contains('is-modal')) return;
      root.classList.remove('is-modal');
      root.removeAttribute('role'); root.removeAttribute('aria-modal');
      if (back) { back.remove(); back = null; }
      if (place) { place.parentNode.insertBefore(root, place); place.remove(); place = null; }
      document.documentElement.style.overflow = '';
      zoom.textContent = T('拡大する'); zoom.setAttribute('aria-expanded', 'false');
      document.removeEventListener('keydown', onKey);
      zoom.focus();
    }
    function onKey(e) { if (e.key === 'Escape') close(); }
    zoom.addEventListener('click', function () {
      if (root.classList.contains('is-modal')) { close(); return; }
      back = document.createElement('div');
      back.className = 'ssc-backdrop';
      back.addEventListener('click', close);
      document.body.appendChild(back);
      /* 読み物の欄の中では fixed が欄に閉じるので、開くあいだは body の直下へ移す */
      place = document.createComment('ssc');
      root.parentNode.insertBefore(place, root);
      document.body.appendChild(root);
      root.classList.add('is-modal');
      root.setAttribute('role', 'dialog'); root.setAttribute('aria-modal', 'true');
      root.setAttribute('aria-label', T('能動・受動と Falling の円（拡大）'));
      document.documentElement.style.overflow = 'hidden';
      zoom.textContent = T('閉じる'); zoom.setAttribute('aria-expanded', 'true');
      document.addEventListener('keydown', onKey);
      root.scrollTop = 0;
      zoom.focus();
    });
    draw();
  }

  function init() {
    var els = Array.prototype.filter.call(document.querySelectorAll('[data-self-stage-circle]'), function (el) {
      return !el.getAttribute('data-ssc-ready');
    });
    if (!els.length) return;
    els.forEach(function (el) { el.setAttribute('data-ssc-ready', '1'); });
    function get(url) {
      return fetch(url).then(function (res) {
        if (!res.ok) throw new Error(res.status);
        return res.json();
      });
    }
    /* 対訳が読めないときは、日本語の字のまま描く */
    Promise.all([get(DATA_URL), WORDS_URL ? get(WORDS_URL).catch(function () { return { words: {} }; }) : { words: {} }]).then(function (a) {
      WORDS = a[1].words;
      load(translate(a[0]));
      els.forEach(build);
    }).catch(function () {
      els.forEach(function (el) { el.textContent = T('図のデータ（self-stage-circle.json）を読めませんでした。'); });
    });
  }
  /* デザインフローの図の小窓が、あとから置いた図を描かせるときに呼ぶ（pd/src/ui/design-flow.js の FIGURE_PAGES） */
  window.pdSelfStageCircleInit = init;
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init); else init();
})();
