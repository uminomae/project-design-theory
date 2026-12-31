/* reader-flow.js — READER「エネルギーの流れ仮説」ページの目次＋章アコーディオン制御
   参考（pjdhiro 指示 2026-07-14）: pjdhiro garage/index.html の TOC
   （章 details.sec から自動生成。PC=常設サイドバー / モバイル=右下ボタン＋ドロワー、
    スクロール連動ハイライト、タップで該当章を開いてスクロール）。
   スタイルは src/styles/reader-flow.css（body.reader-flow スコープ）。 */

(function () {
  var secs = [].slice.call(document.querySelectorAll('details.sec'));
  if (!secs.length) return;

  /* ---- ハッシュ/ページ内リンクで畳まれた章を開く ----
     注意: このページではブラウザ native の smooth スクロール
     （window.scrollTo / scrollIntoView の behavior:'smooth'）が
     シェーダー背景（reader-app.js の rAF ループ）と干渉して途中停止する。
     自前の短いイージングで確実にスクロールする。 */
  /* 着地の上の余白。画面の幅によっては、右上に固定の Menu（.top-bar）が見出しの右端に重なるので、
     Menu の下に着地させる。重ならない幅では 12px */
  function headGap(el) {
    var bar = document.querySelector('.top-bar');
    if (!bar || getComputedStyle(bar).position !== 'fixed') return 12;
    var b = bar.getBoundingClientRect();
    if (!b.width || !b.height) return 12;
    var box = (el.closest && el.closest('h1,h2,h3,h4,h5,summary,p,li')) || el;
    return box.getBoundingClientRect().right > b.left ? Math.round(b.bottom) + 8 : 12;
  }
  function smoothTo(el, animate) {
    var root = document.scrollingElement || document.documentElement;
    function landing() { return el.getBoundingClientRect().top + root.scrollTop - headGap(el); }
    /* 畳み展開・図版ロード等のリフローで着地がズレるため、最後に必ず位置を取り直す
       （garage と同じ遅延補正。アニメーション自体が失敗しても最終補正で着地する） */
    function settle() { root.scrollTop = Math.max(0, landing()); }
    if (!animate) { settle(); setTimeout(settle, 420); return; }
    var from = root.scrollTop, dist = landing() - from, dur = 320, t0 = null;
    function step(ts) {
      if (t0 === null) t0 = ts;
      var p = Math.min(1, (ts - t0) / dur);
      var ease = 1 - Math.pow(1 - p, 3); /* easeOutCubic */
      root.scrollTop = from + dist * ease;
      if (p < 1) { requestAnimationFrame(step); } else { settle(); setTimeout(settle, 420); }
    }
    requestAnimationFrame(step);
  }
  function jumpTo(id, animate) {
    var el = document.getElementById(id);
    if (!el) return false;
    /* 着地先を隠している祖先の <details> を全て開く。章の details.sec だけでなく
       入れ子の「詳しく」（.acc 等）も含めて開かないと、閉じた要素の中へ
       スクロールして着地が見えない破れが起きる。開いてからリフロー後に着地する。 */
    var d = el.closest ? el.closest('details') : null;
    while (d) {
      d.open = true;
      var p = d.parentNode;
      d = p && p.closest ? p.closest('details') : null;
    }
    var started = false;
    requestAnimationFrame(function () { started = true; smoothTo(el, animate); });
    /* 描画が止まっている（裏のタブなど）と requestAnimationFrame が来ず、着地しない。そのときは動きなしで着地する */
    setTimeout(function () { if (!started) { started = true; smoothTo(el, false); } }, 600);
    /* 一段の中のリンクに着いたとき（「進化的な愛」の一覧「引いている文献の訳」→ 訳文の中のその文献）、
       長い段のどこに着いたかが分かるよう、少しのあいだ色を付ける（2026-11-25） */
    if (el.tagName === 'A') {
      el.classList.remove('jump-hit');
      void el.offsetWidth;
      el.classList.add('jump-hit');
      setTimeout(function () { el.classList.remove('jump-hit'); }, 2600);
    }
    return true;
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a || a.closest('#toc')) return; /* 目次リンクは専用ハンドラが担当 */
    var id = decodeURIComponent(a.getAttribute('href').slice(1));
    if (!id) return;
    if (jumpTo(id, true)) {
      e.preventDefault();
      if (history.replaceState) history.replaceState(null, '', '#' + id);
    }
  });
  /* 章を別ページに分けたとき（2026-12-13）、古いアンカーで来た人を新しいページへ送る。
     表は build-reader-lp.py が <!--MOVED-ANCHORS:先.html--> から作る（script.moved-anchors） */
  var moved = {};
  [].forEach.call(document.querySelectorAll('script.moved-anchors'), function (s) {
    try { var m = JSON.parse(s.textContent); for (var k in m) moved[k] = m[k]; } catch (err) {}
  });
  function sendMoved(id) {
    if (document.getElementById(id) || !moved[id]) return false;
    location.replace(moved[id]);
    return true;
  }
  window.addEventListener('hashchange', function () {
    sendMoved(decodeURIComponent(location.hash.slice(1)));
  });
  if (location.hash) {
    var startId = decodeURIComponent(location.hash.slice(1));
    if (sendMoved(startId)) return;
    jumpTo(startId, false);
  }

  /* ---- 目次を章から自動生成 ---- */
  /* 英語版の読み物（<html lang="en">）では目次の言葉も英語にする（2026-11-14・心理的安全性とはの英語版） */
  var EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var T = EN
    ? { toc: 'Contents', btn: 'On this page', close: 'Close', open: 'Open contents', chapter: 'Chapter ' }
    : { toc: '目次', btn: 'このページの目次', close: '閉じる', open: '目次を開く', chapter: '章' };
  var nav = document.createElement('nav');
  nav.id = 'toc';
  nav.setAttribute('aria-label', T.toc);
  var head = document.createElement('div');
  head.className = 'toc-h';
  head.innerHTML = '<span>' + T.toc + '</span>';
  var xbtn = document.createElement('button');
  xbtn.className = 'toc-x';
  xbtn.setAttribute('aria-label', T.close);
  xbtn.innerHTML = '×';
  head.appendChild(xbtn);
  nav.appendChild(head);
  var ol = document.createElement('ol');
  nav.appendChild(ol);

  /* 見出しを「主タイトル」＋「短いサブタイトル」に分解する（garage と同ロジック） */
  function tocParts(t) {
    var m = t.split(/[―—–：:]/);
    var main = (m[0] || t).trim();
    var sub = m.slice(1).join(' ').replace(/（[^）]*）/g, '').replace(/\([^)]*\)/g, '').trim();
    if (sub) {
      if (sub.length > 7 && /[・/／]/.test(sub)) { sub = sub.split(/[・/／]/)[0].trim(); }
      else if (sub.length > 14) { sub = sub.slice(0, 14) + '…'; }
    }
    return { main: main, sub: sub };
  }

  /* 部の区切り（.reader-part・build-reader-lp.py が <!--PART:--> から作る）は、目次で章の上の行にする */
  /* 部の中の章の束（.reader-lens・<!--LENS:-->）も、目次で章の上の一段下げた行にする */
  var partOf = new Map();
  [].slice.call(document.querySelectorAll('.reader-part, .reader-lens')).forEach(function (pt) {
    var nx = pt.nextElementSibling;
    while (nx && !nx.matches('details.sec, .reader-part-fold')) nx = nx.nextElementSibling;
    if (nx && nx.matches('.reader-part-fold')) nx = nx.querySelector('details.sec');
    if (nx) { if (!partOf.has(nx)) partOf.set(nx, []); partOf.get(nx).push(pt); }
  });

  /* 一番上（第一部の上）に、冒頭の概要へのリンク「概要」を置く。行き先の id="overview" は
     build-reader-lp.py が付ける（pjdhiro 2026-11-16・違和感帳 i20261115225936k9l） */
  var ov = document.getElementById('overview');
  if (ov) {
    var oli = document.createElement('li');
    oli.className = 'toc-part toc-overview';
    var oa = document.createElement('a');
    oa.href = '#overview';
    oa.textContent = EN ? 'Overview' : '概要';
    oa.addEventListener('click', function (e) {
      e.preventDefault();
      document.body.classList.remove('toc-open');
      requestAnimationFrame(function () { smoothTo(ov, true); });
      if (history.replaceState) history.replaceState(null, '', '#overview');
    });
    oli.appendChild(oa);
    ol.appendChild(oli);
  }

  var chNo = 0;
  secs.forEach(function (sec, i) {
    (partOf.get(sec) || []).forEach(function (pt) {
      var isLens = pt.classList.contains('reader-lens');
      var pli = document.createElement('li');
      pli.className = isLens ? 'toc-part toc-lens' : 'toc-part';
      var pa = document.createElement('a');
      pa.href = '#' + pt.id;
      var cls = isLens ? 'reader-lens' : 'reader-part';
      var no = pt.querySelector('.' + cls + '__no'), ti = pt.querySelector('.' + cls + '__title');
      pa.textContent = (no ? no.textContent : '') + (ti ? (EN ? ': ' : '　') + ti.textContent : '');
      pa.addEventListener('click', function (e) {
        e.preventDefault();
        document.body.classList.remove('toc-open');
        requestAnimationFrame(function () { smoothTo(pt, true); });
        if (history.replaceState) history.replaceState(null, '', '#' + pt.id);
      });
      pli.appendChild(pa);
      ol.appendChild(pli);
    });
    var id = sec.id || ('sec-' + (i + 1));
    sec.id = id;
    var sum = sec.querySelector(':scope>summary');
    /* 章題の上に札のある章（joushiki の章の役）は、題だけを data-title から取る */
    var full = sum ? (sum.dataset.title || sum.textContent).replace(/\s+/g, ' ').trim() : (T.chapter + (i + 1));
    var p = tocParts(full);
    if (sum && sum.dataset.sub) { p.sub = sum.dataset.sub; }
    var li = document.createElement('li');
    var a = document.createElement('a');
    a.href = '#' + id;
    a.title = full;
    a.dataset.target = id;
    var mEl = document.createElement('span');
    mEl.className = 'toc-main';
    mEl.textContent = p.main;
    a.appendChild(mEl);
    if (p.sub) {
      var sEl = document.createElement('span');
      sEl.className = 'toc-sub2';
      sEl.textContent = p.sub;
      a.appendChild(sEl);
    }
    li.appendChild(a);
    ol.appendChild(li);
    a.addEventListener('click', function (e) {
      e.preventDefault();
      document.body.classList.remove('toc-open');
      jumpTo(id, true);
      if (history.replaceState) history.replaceState(null, '', '#' + id);
    });
    /* 章の中の節（3-1 のような行）：正本で見出しか畳みの summary の頭に <span class="toc-sec"></span> を置いたものだけを、
       章の行の下に出す。印の無いページは今までどおり章だけ（2026-12-06・付箋。理解負債の読み物の目次が粗すぎた） */
    chNo += 1;
    [].slice.call(sec.querySelectorAll('.toc-sec')).forEach(function (mk, k) {
      var host = mk.closest('summary') ? mk.closest('details') : mk.closest('h2, h3, h4, h5');
      if (!host) return;
      var lab = (mk.closest('summary') || host).textContent.replace(/\s+/g, ' ').trim();
      if (!host.id) host.id = id + '-s' + (k + 1);
      var sli = document.createElement('li');
      sli.className = 'toc-subsec';
      var sa = document.createElement('a');
      sa.href = '#' + host.id;
      sa.title = lab;
      sa.textContent = chNo + '-' + (k + 1) + '\u3000' + lab;
      sa.dataset.sub = host.id;
      sa.dataset.sec = id;
      sa.addEventListener('click', function (e) {
        e.preventDefault();
        document.body.classList.remove('toc-open');
        jumpTo(host.id, true);
        if (history.replaceState) history.replaceState(null, '', '#' + host.id);
      });
      sli.appendChild(sa);
      ol.appendChild(sli);
    });
  });
  document.body.appendChild(nav);

  /* ---- モバイル: 開閉ボタン＋背景 ---- */
  var btn = document.createElement('button');
  btn.id = 'toc-btn';
  btn.setAttribute('aria-label', T.open);
  btn.setAttribute('aria-controls', 'toc');
  btn.setAttribute('aria-expanded', 'false');
  /* ボタンは「このページの目次」。サイト全体の行き先（Menu）と見分ける（pjdhiro 2026-12-04） */
  btn.textContent = '☰ ' + T.btn;
  var bd = document.createElement('div');
  bd.id = 'toc-bd';
  document.body.appendChild(btn);
  document.body.appendChild(bd);
  /* 開くと、目次が Menu・JA/EN より前に出る（toc.css の z-index）。引き出し（狭い幅）のときは、
     フォーカスを目次の中（今いる章の行、無ければ最初の行）へ移し、閉じたら「目次」ボタンへ戻す。
     項目へ跳んだときは、行き先の章題へ移す（2026-12-04） */
  function isOpen() { return document.body.classList.contains('toc-open'); }
  function isDrawer() { return !document.body.classList.contains('toc-fits'); }
  function close(restore) {
    var wasInside = nav.contains(document.activeElement);
    document.body.classList.remove('toc-open');
    btn.setAttribute('aria-expanded', 'false');
    if (restore && wasInside) btn.focus({ preventScroll: true });
  }
  function open() {
    document.body.classList.add('toc-open');
    btn.setAttribute('aria-expanded', 'true');
    requestAnimationFrame(function () {
      var first = ol.querySelector('a.active') || ol.querySelector('a');
      if (first) first.focus({ preventScroll: true });
    });
  }
  btn.addEventListener('click', function () { if (isOpen()) close(true); else open(); });
  bd.addEventListener('click', function () { close(true); });
  xbtn.addEventListener('click', function () { close(true); });
  document.addEventListener('keydown', function (e) {
    if (!isOpen() || !isDrawer()) return;
    if (e.key === 'Escape') { close(true); return; }
    if (e.key !== 'Tab') return;
    /* 開いているあいだは、Tab を目次の中で回す（背景の本文へ抜けない） */
    var items = [].slice.call(nav.querySelectorAll('a[href], button')).filter(function (el) { return el.offsetParent !== null; });
    if (!items.length) return;
    var first = items[0], last = items[items.length - 1];
    if (!nav.contains(document.activeElement)) { e.preventDefault(); first.focus(); }
    else if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); }
    else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
  });
  /* 項目を押したら（各項目の跳ぶ処理のあと）、フォーカスを行き先へ移す。畳みの章は summary へ */
  ol.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if (!a) return;
    btn.setAttribute('aria-expanded', 'false');
    var t = document.getElementById(decodeURIComponent(a.getAttribute('href').slice(1)));
    if (!t) return;
    var f = t.matches('details') ? t.querySelector(':scope>summary') : t;
    if (!f) return;
    if (!f.matches('summary, a, button') && !f.hasAttribute('tabindex')) f.setAttribute('tabindex', '-1');
    f.focus({ preventScroll: true });
  });

  /* ---- スクロール位置に応じて現在地をハイライト ---- */
  var links = [].slice.call(ol.querySelectorAll('a[data-target]'));
  var subLinks = [].slice.call(ol.querySelectorAll('a[data-sub]'));
  var lastSub = null;
  var ticking = false, lastCur = null;
  /* 目次の中を、現在地の行が見えるところまで送る（pjdhiro 2026-11-10・違和感帳「目次がスクロールしない」）。
     行が目次の上下の端に近づいたら、真ん中あたりに来るように送る。smooth はシェーダーと干渉するので直接動かす */
  function revealActive(force) {
    var a = ol.querySelector('a.active');
    if (!a) return;
    var nr = nav.getBoundingClientRect(), ar = a.getBoundingClientRect(), pad = 56;
    if (force || ar.top < nr.top + pad || ar.bottom > nr.bottom - pad) {
      nav.scrollTop += (ar.top - nr.top) - (nav.clientHeight - ar.height) / 2;
    }
  }
  function spy() {
    ticking = false;
    var cur = secs[0].id, best = -1e9;
    secs.forEach(function (s) {
      var t = s.getBoundingClientRect().top;
      if (t <= 140 && t > best) { best = t; cur = s.id; }
    });
    links.forEach(function (l) { l.classList.toggle('active', l.dataset.target === cur); });
    /* 節の行（.toc-subsec）も、今いる節を示す。閉じた畳みの中の節（見えていないもの）は数えない（2026-12-06・付箋「目次が今いる所に合わせて動かない」） */
    var curSub = null, bestSub = -1e9;
    subLinks.forEach(function (l) {
      if (l.dataset.sec !== cur) return;
      var h = document.getElementById(l.dataset.sub);
      if (!h || !h.getClientRects().length) return;
      var t = h.getBoundingClientRect().top;
      if (t <= 140 && t > bestSub) { bestSub = t; curSub = l; }
    });
    subLinks.forEach(function (l) { l.classList.toggle('active', l === curSub); });
    if (curSub) { var key = 'sub:' + curSub.dataset.sub; if (key !== lastSub) { lastSub = key; revealActive(false); } }
    if (cur !== lastCur) { lastCur = cur; revealActive(false); }
  }
  btn.addEventListener('click', function () {
    if (document.body.classList.contains('toc-open')) requestAnimationFrame(function () { revealActive(true); });
  });
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(spy); }
  }, { passive: true });
  spy();

  /* ---- 本文の右に目次が収まるときだけ常設にする（toc.css の .toc-fits・2026-11-08。右へ 2026-11-26） ---- */
  var wrap = document.querySelector('.reader-wrap');
  function fit() {
    /* 右 20px ＋ 幅 206px ＋ 間 16px = 242px。Love駆動開発（html.ldd-dark）は dev ボタンを避けて右 40px なので 262px */
    var need = document.documentElement.classList.contains('ldd-dark') ? 262 : 242;
    var room = wrap ? document.documentElement.clientWidth - wrap.getBoundingClientRect().right : 0;
    document.body.classList.toggle('toc-fits', room >= need);
  }
  window.addEventListener('resize', fit, { passive: true });
  fit();
})();
