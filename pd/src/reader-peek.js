/* reader-peek.js — 読み物のページ内リンクを、戻ってこれる形にする（2026-11-20・起業家の漸化式と、ジュリア集合）
 *
 * pjdhiro「ページ内は戻ってこれないリンクが多いので読み続けるのがしんどい。なるべく入れたくない。
 * でも、重複コンテンツは困る。modalで呼び出すなり何か考えないといけないと思う。」
 *
 * 二つのことをする。読み物ごとにテンプレートで読み込む（reader-flow.js の後）。
 * 1. 小窓：跳び先に data-peek が付いた要素（用語の説明など）へのリンクは、跳ばずに小窓（<dialog>）で開く。
 *    中身は跳び先を写して見せるので、説明は正本の一か所だけに書けばよい。
 *    - 跳び先が <details> なら、summary を題に、残りを中身にする。
 *    - 跳び先が小見出しの段（<p id><b>…</b></p>）なら、次の小見出しの段・見出しの手前までを中身にする。
 *    - 跳び先が図（<figure>）なら、写さずに図そのものを小窓へ移し、閉じたら元の場所へ戻す（canvas の絵と
 *      ボタンの働きを保つため）。題は図の .jp-fig__title か、data-peek-title（2026-11-20・付箋 i20261120122123gig）。
 *    閉じる（×・Esc・小窓の外を押す）と、開いたリンクにフォーカスを戻す。
 *    data-peek-dock="<字>" も付いた説明は、右下の棚のボタンから、どこを読んでいても開ける（2026-11-20）。
 *    data-peek-dock は図（<figure>）にも付けられる（ボタンは字だけ。2026-11-21・付箋 i202611210239561it）。
 *    棚だけから開く図は hidden の <figure> に置いてよく、小窓の中でだけ見せる。ボタンの絵は data-peek-thumb（2026-11-21・付箋 i20261121043634uo3）。
 * 1b. 章の頭の小窓：跳び先が段落の頭の印（中身の無い <a id>）なら、跳ばずに、その段落から続く数段
 *    （図・畳み・見出しの手前まで）を小窓で見せる。題は、その段の章の題。小窓の下の「この章へ移る」で跳べる
 *    （2026-11-21・付箋 i202611210239561it「ページ内リンクでスクロールされないようにmodalにしてます。
 *    他のmodalもこのようにすべきではないか？」。本文中のページ内リンクを、どれも、まず小窓で開く形にそろえた）。
 *    印に data-peek="section" を付けると、数段でなく、その節の全部（次の同じ段の見出しの手前まで。小見出し・表・箇条を含む）を、
 *    節の題で見せる（2026-12-28。やり方を見ている間は、移動もスクロールもさせずに読めるようにする）。
 * 1e. 小窓の中のリンクで次の小窓を開いたときは、題の左の「←」で、一つ前の小窓へ戻れる（2026-12-28）。
 * 1d. 小窓へのリンク：小窓の題の横の「リンク」ボタンで、その小窓を開いた形のページの URL（?peek=跳び先）を写す。
 *    その URL を開くと、ページを読み込んだあとに同じ小窓を開く（2026-12-05・構想とはの「心の状態で誤解される言葉の目次」の小窓）。
 * 2. 戻るボタン：それ以外のページ内リンク（目次を除く）で跳んだら、左下に「元の所へ戻る」を出す。
 *    押すと、跳ぶ前のリンクの所へ戻る。跳ぶのは reader-flow.js の jumpTo（閉じた畳みを開いて着地する）。
 *    小窓の中のリンクで跳んだときは、小窓を開いたリンクの所へ戻る。
 */
(function () {
  'use strict';
  if (typeof document === 'undefined') return;

  var EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  /* 1e. ほかのページの小窓だけを使うページ（<script … data-peek-mode="remote">。Love駆動開発・2026-12-07）。
     ページ内リンクの跳び方（章の頭の小窓・戻るボタン・棚）はそのページのままにし、data-peek-remote のリンクだけを小窓で開く */
  var REMOTE_ONLY = !!(document.currentScript && document.currentScript.getAttribute('data-peek-mode') === 'remote');
  var T = EN
    ? { close: 'Close', prev: 'Back to the previous window', back: 'Back to where you were', dismiss: 'Hide', go: 'Go to this section',
        src: 'Source: ', look: 'Figure: ', from: 'From: ',
        linkLabel: 'Copy a link that opens this window', copied: 'Copied' }
    : { close: '閉じる', prev: '一つ前の小窓へ戻る', back: '元の所へ戻る', dismiss: '隠す', go: 'この章へ移る',
        src: '参照元：', look: '図表：', from: '図表のもと：',
        linkLabel: 'この小窓を開くリンクをコピーする', copied: 'コピーしました' };
  /* スマートフォンの共有の画面で「リンクをコピー」に使われる鎖の印と、写した後のチェックの印。文字は出さず、印だけにする（2026-12-27）。読み上げと、重ねたときの説明は aria-label と title が持つ */
  var ICON_LINK = '<svg class="peek__link-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 13a5 5 0 0 0 7.07 0l3-3a5 5 0 0 0-7.07-7.07l-1.5 1.5"/><path d="M14 11a5 5 0 0 0-7.07 0l-3 3a5 5 0 0 0 7.07 7.07l1.5-1.5"/></svg>';
  var ICON_DONE = '<svg class="peek__link-icon" viewBox="0 0 24 24" width="16" height="16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
  function linkFace(done) { return done ? ICON_DONE : ICON_LINK; }
  function linkState(done) {
    var label = done ? T.copied : T.linkLabel;
    linkBtn.innerHTML = linkFace(done);
    linkBtn.setAttribute('aria-label', label);
    linkBtn.title = label;
  }

  var host = document.querySelector('.reader-article') || document.body;

  function targetOf(a) {
    var href = a.getAttribute('href') || '';
    if (href.charAt(0) !== '#' || href.length < 2) return null;
    return document.getElementById(decodeURIComponent(href.slice(1)));
  }

  /* ---------- 1. 小窓 ---------- */
  var dlg = document.createElement('dialog');
  dlg.className = 'peek';
  dlg.setAttribute('aria-labelledby', 'peek-title');
  dlg.innerHTML =
    '<div class="peek__head"><button type="button" class="peek__prev" hidden aria-label="' + T.prev + '" title="' + T.prev + '">←</button>' +
    '<p class="peek__title" id="peek-title"></p>' +
    '<button type="button" class="peek__link" hidden aria-label="' + T.linkLabel + '" title="' + T.linkLabel + '">' + linkFace(false) + '</button>' +
    '<button type="button" class="peek__close" aria-label="' + T.close + '">×</button></div>' +
    '<div class="peek__body"></div>' +
    '<div class="peek__foot" hidden><button type="button" class="peek__go">' + T.go + ' →</button><p class="peek__src" hidden>' + T.src + '<a></a></p></div>';
  host.appendChild(dlg);
  var titleEl = dlg.querySelector('.peek__title');
  var bodyEl = dlg.querySelector('.peek__body');
  var footEl = dlg.querySelector('.peek__foot');
  var opener = null, leadTarget = null;
  /* 小窓の下の帯：ページの中の段なら「この章へ移る」、ほかのページのものなら参照元（2026-12-28）。
     参照元を押すと、そのページの概要を小窓で重ねて開く。ページへ移るボタンは、その概要の小窓にある（src/ui/page-summary.js） */
  var goBtn = dlg.querySelector('.peek__go'), srcEl = dlg.querySelector('.peek__src'), srcLink = srcEl.querySelector('a');
  /* more のとき：参照元の代わりに、写した中身の続き（data-peek-more。もとにした見方など）を、同じ小窓で開くリンクを出す（2026-12-29） */
  function setSource(href, name, more) {
    srcLink.textContent = href ? name : '';
    srcEl.firstChild.textContent = more ? '' : T.src;
    srcLink.removeAttribute('data-peek-remote');
    srcLink.removeAttribute('data-peek-page');
    if (href) srcLink.setAttribute('href', href); else srcLink.removeAttribute('href');
    if (more) {
      srcLink.setAttribute('data-peek-remote', '');
      srcLink.classList.add('peek-link');
      srcLink.setAttribute('aria-haspopup', 'dialog');
    } else if (href) markPages(srcEl);
    srcEl.hidden = !href;
    goBtn.hidden = !!href;
    footEl.hidden = !href && !leadTarget;
  }

  /* 小窓の中の、ほかのページへのリンクは、ページを移らずに、そのページの概要を小窓で開く（2026-12-28） */
  function siteHtml(a) {
    var u;
    try { u = new URL(a.getAttribute('href'), location.href); } catch (e) { return false; }
    return u.origin === location.origin && /\.html$/.test(u.pathname) && u.pathname !== location.pathname;
  }
  function markPages(root) {
    Array.prototype.forEach.call(root.querySelectorAll('a[href]:not([data-peek-remote])'), function (a) {
      if (a.closest('svg') || a.target === '_blank' || !siteHtml(a)) return;
      a.setAttribute('data-peek-page', '');
      a.classList.add('peek-link');
      a.setAttribute('aria-haspopup', 'dialog');
    });
  }
  function openPage(a) {
    import('./ui/page-summary.js').then(function (m) {
      return m.openPageSummary({ href: a.href, opener: a, title: a.textContent.trim() });
    }).catch(function () { location.href = a.href; });
  }

  /* 1d. 小窓へのリンク：今開いている小窓の跳び先（'#id' か 'ページ.html#id'）を覚え、URL にして写す */
  var linkBtn = dlg.querySelector('.peek__link');
  var peekKey = null;
  function setKey(k) { peekKey = k; linkBtn.hidden = !k; linkState(false); }
  function peekUrl(k) {
    var u = new URL(location.href);
    u.hash = '';
    u.searchParams.set('peek', k);
    return u.href;
  }
  linkBtn.addEventListener('click', function () {
    if (!peekKey) return;
    var url = peekUrl(peekKey);
    var done = function () {
      linkState(true);
      setTimeout(function () { linkState(false); }, 1600);
    };
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(url).then(done, function () { window.prompt(T.linkLabel, url); });
    } else {
      window.prompt(T.linkLabel, url);
    }
  });

  /* 1e. 小窓の中から次の小窓を開くとき、今の中身を覚えておき、「←」で戻す。図を移して見せている小窓は覚えない（図は元の場所へ返すため） */
  var prevBtn = dlg.querySelector('.peek__prev');
  var trail = [];
  function keepPrev() {
    if (!dlg.open) trail = [];
    else if (moved) trail = [];
    else {
      var s = { title: titleEl.textContent, key: peekKey, lead: leadTarget, src: srcLink.getAttribute('href'), name: srcLink.textContent, more: srcLink.hasAttribute('data-peek-remote'), top: bodyEl.scrollTop, frag: document.createDocumentFragment() };
      while (bodyEl.firstChild) s.frag.appendChild(bodyEl.firstChild);
      trail.push(s);
    }
    prevBtn.hidden = !trail.length;
  }
  prevBtn.addEventListener('click', function () {
    var s = trail.pop();
    if (!s) return;
    restoreMoved();
    setKey(s.key);
    titleEl.textContent = s.title;
    leadTarget = s.lead;
    setSource(s.src, s.name, s.more);
    bodyEl.innerHTML = '';
    bodyEl.appendChild(s.frag);
    bodyEl.scrollTop = s.top;
    prevBtn.hidden = !trail.length;
    dlg.querySelector(trail.length ? '.peek__prev' : '.peek__close').focus();
  });

  /* 段落の頭の印（中身の無い <a id>）か */
  function isLeadMark(el) {
    return el && el.tagName === 'A' && !el.hasAttribute('href') && !el.textContent.trim() &&
      el.parentElement && el.parentElement.tagName === 'P' && el.closest('.reader-article');
  }
  /* 印の段落から、図・畳み・見出しの手前まで（多くて四段）。題は、その段の章の題 */
  function collectLead(el) {
    if (el.getAttribute('data-peek') === 'section') return collectSection(el);
    var sec = el.closest('details.sec');
    var sum = sec && sec.querySelector(':scope > summary');
    var nodes = [], n = el.parentElement;
    var start = n.parentElement && n.parentElement.tagName === 'BLOCKQUOTE' ? n.parentElement : n;
    n = start;
    while (n && nodes.length < 4 && /^(P|BLOCKQUOTE|UL|OL)$/.test(n.tagName) && !(nodes.length && isSubhead(n))) {
      nodes.push(n); n = n.nextElementSibling;
    }
    var title = sum ? sum.textContent.trim() : '';
    /* 章でなく、部の頭の文（.reader-part__lead）の印なら、題は部の番号と題（2026-11-22） */
    var part = !sum && el.closest('.reader-part');
    if (part) {
      title = Array.prototype.map.call(part.querySelectorAll('.reader-part__no, .reader-part__title'),
        function (x) { return x.textContent.trim(); }).join(' ');
    }
    return { title: title, nodes: nodes };
  }

  /* 印のある節の全部：印の前の見出しを題にし、同じ段か上の段の見出しの手前まで */
  function collectSection(el) {
    var n = el.parentElement, h = n, nodes = [];
    while (h && !/^H[2-6]$/.test(h.tagName)) h = h.previousElementSibling;
    var lv = h ? +h.tagName.charAt(1) : 2;
    while (n && !(/^H[1-6]$/.test(n.tagName) && +n.tagName.charAt(1) <= lv)) { nodes.push(n); n = n.nextElementSibling; }
    return { title: h ? h.textContent.trim() : '', nodes: nodes };
  }

  function isSubhead(n) {
    if (!n || n.nodeType !== 1) return false;
    if (/^H[1-6]$/.test(n.tagName)) return true;
    return n.tagName === 'P' && n.children.length === 1 && n.children[0].tagName === 'B' &&
      n.textContent.trim() === n.children[0].textContent.trim();
  }

  function collect(el) {
    var title, nodes = [];
    if (el.tagName === 'DETAILS') {
      var sum = el.querySelector(':scope > summary');
      title = el.hasAttribute('data-peek-more') && el.getAttribute('data-peek-title') || (sum ? sum.textContent : '').replace(/^詳しく\s*[—–-]\s*/, '');
      Array.prototype.forEach.call(el.children, function (c) { if (c !== sum) nodes.push(c); });
    } else {
      /* 見出しの題は data-peek-title があればそれを使う（仮定・仮説の小窓に「このページの仮説」を付ける・2026-12-13） */
      title = el.getAttribute('data-peek-title') || el.textContent.trim();
      var n = el.nextElementSibling;
      while (n && !isSubhead(n)) { nodes.push(n); n = n.nextElementSibling; }
    }
    return { title: title, nodes: nodes };
  }

  /* 図は写さずに移す。moved は今小窓にある図と、元の場所の印 */
  var moved = null;
  function restoreMoved() {
    if (!moved) return;
    moved.mark.parentNode.insertBefore(moved.el, moved.mark);
    moved.mark.parentNode.removeChild(moved.mark);
    if (moved.hid) moved.el.hidden = true;
    moved = null;
  }

  function openPeek(el, a) {
    keepPrev();
    restoreMoved();
    setKey(el.id ? '#' + el.id : null);
    bodyEl.innerHTML = '';
    leadTarget = isLeadMark(el) ? el : null;
    setSource(null);
    if (el.tagName === 'FIGURE') {
      var t = el.getAttribute('data-peek-title') || (el.querySelector('.jp-fig__title') || {}).textContent || '';
      titleEl.textContent = t.trim();
      var mark = document.createComment('peek');
      el.parentNode.insertBefore(mark, el);
      /* 本文に置かず棚からだけ開く図（hidden の <figure>）は、小窓の中でだけ見せる（2026-11-21・付箋 i20261121043634uo3） */
      moved = { el: el, mark: mark, hid: el.hidden };
      el.hidden = false;
      bodyEl.appendChild(el);
      opener = a;
      if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
      document.documentElement.classList.add('peek-open');
      bodyEl.scrollTop = 0;
      dlg.querySelector('.peek__close').focus();
      return;
    }
    var c = leadTarget ? collectLead(el) : collect(el);
    titleEl.textContent = c.title;
    c.nodes.forEach(function (n) {
      var k = n.cloneNode(true);
      /* 同じ id が二つにならないよう、写しからは id を外す */
      if (k.removeAttribute) k.removeAttribute('id');
      Array.prototype.forEach.call(k.querySelectorAll ? k.querySelectorAll('[id]') : [], function (x) { x.removeAttribute('id'); });
      bodyEl.appendChild(k);
    });
    markPages(bodyEl);
    var next = el.getAttribute('data-peek-more') && document.getElementById(el.getAttribute('data-peek-more').slice(1));
    if (next) setSource(location.pathname.split('/').pop() + '#' + next.id, next.querySelector('summary').textContent.trim(), true);
    opener = a;
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    document.documentElement.classList.add('peek-open');
    bodyEl.scrollTop = 0;
    dlg.querySelector('.peek__close').focus();
  }

  function closePeek(keepOpener) {
    if (typeof dlg.close === 'function' && dlg.open) dlg.close(); else dlg.removeAttribute('open');
    restoreMoved();
    document.documentElement.classList.remove('peek-open');
    if (!keepOpener && opener && opener.focus) opener.focus({ preventScroll: true });
  }
  dlg.addEventListener('close', function () { document.documentElement.classList.remove('peek-open'); restoreMoved(); });
  dlg.querySelector('.peek__close').addEventListener('click', function () { closePeek(false); });
  /* 小窓の外（背景）を押したら閉じる */
  dlg.addEventListener('click', function (e) { if (e.target === dlg) closePeek(false); });
  dlg.addEventListener('cancel', function (e) { e.preventDefault(); closePeek(false); });

  /* 小窓で開くか：data-peek の付いた跳び先か、段落の頭の印 */
  function peekable(el) { return !REMOTE_ONLY && el && (el.hasAttribute('data-peek') || isLeadMark(el)); }

  /* 小窓で開くリンクに印（淡い地と窓の印。DESIGN-RULES §13）を付ける */
  Array.prototype.forEach.call(document.querySelectorAll('a[href^="#"]'), function (a) {
    var el = targetOf(a);
    if (peekable(el) && !a.closest('#toc')) { a.classList.add('peek-link'); a.setAttribute('aria-haspopup', 'dialog'); }
  });

  /* 呼び出しの棚：data-peek-dock="<ボタンの字>" が付いた説明は、右下（目次のボタンの上）にボタンを置き、
     どこを読んでいても、スクロールせずに小窓で開けるようにする（2026-11-20・付箋 i20261120135227pg5
     「野中とジュリア集合はmodalにして、どこからでも呼び出せるのがいい。スクロール無しに読みたいものだから」）。
     説明の本体は、本文に畳みとして見せず hidden の <details> に置いてよい。 */
  var dockEls = document.querySelectorAll('[data-peek][data-peek-dock]');
  if (dockEls.length && !REMOTE_ONLY) {
    var dock = document.createElement('div');
    dock.className = 'peek-dock';
    dock.setAttribute('role', 'group');
    dock.setAttribute('aria-label', EN ? 'Explanations' : '解説を開く');
    Array.prototype.forEach.call(dockEls, function (el) {
      var b = document.createElement('button');
      b.type = 'button';
      b.className = 'peek-dock__btn';
      /* 棚のボタンの小さな絵：畳みなら見出しの絵、図なら data-peek-thumb */
      var th = el.querySelector(':scope > summary img');
      var thSrc = th ? th.getAttribute('src') : el.getAttribute('data-peek-thumb');
      if (thSrc) {
        var im = document.createElement('img');
        im.src = thSrc;
        im.alt = '';
        im.width = 24; im.height = 24;
        b.appendChild(im);
      }
      b.appendChild(document.createTextNode(el.getAttribute('data-peek-dock')));
      b.addEventListener('click', function () {
        /* 目次の中に置いているときは、目次を閉じてから開く */
        if (dock.classList.contains('peek-dock--in-toc')) {
          var x = document.querySelector('#toc .toc-x');
          if (x && x.offsetParent !== null) x.click();
        }
        openPeek(el, b);
      });
      dock.appendChild(b);
    });
    /* 狭い幅（600px 以下）では、右下に固定すると図や本文に重なるので、目次の中の頭に置く
       （2026-11-21・判断のページ q2「狭い幅では、二つの解説のボタンを目次の中へ移す」）。 */
    var narrow = window.matchMedia ? window.matchMedia('(max-width: 600px)') : null;
    var placeDock = function () {
      var toc = document.getElementById('toc');
      var head = toc && toc.querySelector('.toc-h');
      if (narrow && narrow.matches && head) {
        dock.classList.add('peek-dock--in-toc');
        if (dock.parentNode !== toc || dock.previousElementSibling !== head) head.insertAdjacentElement('afterend', dock);
      } else {
        dock.classList.remove('peek-dock--in-toc');
        if (dock.parentNode !== document.body) document.body.appendChild(dock);
      }
    };
    placeDock();
    if (narrow) {
      if (narrow.addEventListener) narrow.addEventListener('change', placeDock);
      else if (narrow.addListener) narrow.addListener(placeDock);
    }
  }

  /* ---------- 1c. ほかのページの一部を小窓で開く（2026-12-02・#236） ----------
     <a href="mind-state-words.html#msw-body" data-peek-remote> のように、ほかのページの id の要素を、
     読み込んで同じ小窓に写す。まとめのページを、どのページからでも一つの小窓で呼べるようにするため
     （pjdhiro 2026-12-02：まとめは汎用的なものを一つ、modal で）。題は data-peek-title か、跳び先の
     data-peek-title。読めないとき・跳び先が無いときは、ふつうのリンクとしてそのページへ移る。 */
  var remoteCache = {};
  function loadDoc(key) {
    if (!remoteCache[key]) {
      remoteCache[key] = fetch(key).then(function (r) {
        if (!r.ok) throw new Error(String(r.status));
        return r.text();
      }).then(function (t) { return new DOMParser().parseFromString(t, 'text/html'); });
    }
    return remoteCache[key];
  }

  /* 写したものから id を外し、写した先のページの中のリンク（#…）を、そのページへのリンクに直す */
  function relink(k, doc, url) {
    k.removeAttribute('id');
    Array.prototype.forEach.call(k.querySelectorAll('[id]'), function (x) { x.removeAttribute('id'); });
    Array.prototype.forEach.call(k.querySelectorAll('a[href^="#"]'), function (x) {
      /* 跳び先が小窓で開く説明（data-peek）なら、写しの中からも、ページを移らずに小窓で開く（2026-12-28） */
      var to = doc.getElementById(decodeURIComponent(x.getAttribute('href').slice(1)));
      if (to && to.hasAttribute('data-peek')) { x.setAttribute('data-peek-remote', ''); x.classList.add('peek-link'); x.setAttribute('aria-haspopup', 'dialog'); }
      x.setAttribute('href', url.pathname.split('/').pop() + x.getAttribute('href'));
    });
    /* もとから小窓で開く印のあるリンクにも、小窓の見た目を付ける。無いと、ページを移るリンクに見える（2026-12-29） */
    Array.prototype.forEach.call(k.querySelectorAll('a[data-peek-remote]'), function (x) { x.classList.add('peek-link'); x.setAttribute('aria-haspopup', 'dialog'); });
  }

  function pageTitle(doc) {
    var h = doc.querySelector('h1');
    if (!h) return doc.title;
    h = h.cloneNode(true);
    Array.prototype.forEach.call(h.querySelectorAll('.reader-version'), function (x) { x.remove(); });
    return h.textContent.trim();
  }

  /* 図表（2026-12-28）：やり方を助ける図や表が、このサイトのどこかにあれば、小窓の中に写して見せる。
     行き先は、中身の中のリンク <a data-peek-look href="ページ.html#id"> か、呼ぶリンクの data-peek-look="ページ.html#id"。
     読めないときは、中身の中のリンクはそのまま残す（押せば小窓で開く） */
  function fillLooks(root, a) {
    var jobs = Array.prototype.map.call(root.querySelectorAll('a[data-peek-look]'), function (x) {
      return { href: x.getAttribute('href'), title: x.getAttribute('data-peek-title') || '', at: x.closest('p') || x };
    });
    var own = a && a.getAttribute('data-peek-look');
    if (own) {
      var hold = document.createElement('p');
      root.appendChild(hold);
      jobs.push({ href: own, title: '', at: hold });
    }
    jobs.forEach(function (j) {
      var u = new URL(j.href, location.href), id = decodeURIComponent(u.hash.slice(1));
      u.hash = '';
      loadDoc(u.href).then(function (doc) {
        var el = doc.getElementById(id);
        if (!el || !j.at.parentNode) return;
        var c = document.importNode(el, true), f = document.createElement('div'), h = document.createElement('p'), s = document.createElement('strong');
        relink(c, doc, u);
        f.className = 'peek__look';
        s.textContent = T.look + (j.title || c.getAttribute('data-zoom-title') || '');
        h.appendChild(s);
        f.appendChild(h);
        f.appendChild(c);
        var from = document.createElement('p'), l = document.createElement('a');
        from.className = 'peek__look-from';
        l.href = u.pathname.split('/').pop() + '#' + id;
        l.textContent = pageTitle(doc);
        from.appendChild(document.createTextNode(T.from));
        from.appendChild(l);
        f.appendChild(from);
        j.at.parentNode.replaceChild(f, j.at);
        markPages(f);
      }).catch(function () { delete remoteCache[u.href]; if (own && j.at.parentNode && !j.at.firstChild) j.at.remove(); });
    });
  }

  function openRemote(a, from) {
    var url = new URL(a.getAttribute('href'), location.href);
    var id = decodeURIComponent(url.hash.slice(1));
    url.hash = '';
    var key = url.href;
    loadDoc(key).then(function (doc) {
      var el = id && doc.getElementById(id);
      if (!el) { location.href = a.href; return; }
      keepPrev();
      restoreMoved();
      setKey(a.getAttribute('href'));
      bodyEl.innerHTML = '';
      leadTarget = null;
      setSource(null);
      titleEl.textContent = a.getAttribute('data-peek-title') || el.getAttribute('data-peek-title') || '';
      var k;
      if (/^H[2-6]$/.test(el.tagName)) {
        /* 跳び先が見出しなら、その節だけ（同じ段か上の段の見出しの手前まで）を写し、見出しを題にする（2026-12-28） */
        var lv = +el.tagName.charAt(1), sib = el.nextElementSibling;
        k = document.createElement('div');
        while (sib && !(/^H[1-6]$/.test(sib.tagName) && +sib.tagName.charAt(1) <= lv)) {
          /* 章の終わりの「あわせて聴きたい」は、節の中身ではないので写さない */
          if (!sib.classList.contains('reader-listening')) k.appendChild(document.importNode(sib, true));
          sib = sib.nextElementSibling;
        }
        if (!titleEl.textContent) titleEl.textContent = el.textContent.trim();
      } else if (el.tagName === 'A' && !el.textContent.trim() && el.parentElement.tagName === 'P') {
        /* 跳び先が段落の頭の印（中身の無い <a id>）なら、その段落から次の見出しの手前までを写す。題は、それを含む章の題（2026-12-29） */
        var pg = el.parentElement, inSec = pg.closest('details'), sm = inSec && inSec.querySelector(':scope > summary');
        k = document.createElement('div');
        for (; pg && !/^H[1-6]$/.test(pg.tagName) && !pg.classList.contains('sec'); pg = pg.nextElementSibling) {
          if (!pg.classList.contains('reader-listening')) k.appendChild(document.importNode(pg, true));
        }
        if (!titleEl.textContent && sm) titleEl.textContent = sm.textContent.trim();
      } else k = document.importNode(el, true);
      /* data-peek-mark="<id>"：写した中の、その id の所に印を付け、開いたらそこまで送る。
         周りも読めるよう、指した所を含む一段上を開き、読む人が番号で探せるようにする（2026-12-11・段階の特徴の記述） */
      var markId = a.getAttribute('data-peek-mark');
      var mk = markId ? k.querySelector('[id="' + markId.replace(/"/g, '') + '"]') : null;
      if (mk) mk.classList.add('peek-mark');
      k.removeAttribute('id');
      /* 本文に置かず小窓からだけ開く図（hidden の <figure>）は、写した小窓の中では見せる（2026-12-09・LDD からデザインのフロー） */
      k.hidden = false;
      /* 畳み（段階の特徴の段階ごとなど）を小窓で開いたときは、開いて見せる（2026-12-11・まとめのページの根拠の列） */
      if (k.tagName === 'DETAILS') k.open = true;
      /* 本文に出さない説明（hidden の <details>。図の読み方など）は、畳みの枠と題を外して中身だけを見せる。題は小窓の頭にある（2026-12-25） */
      var more = el.getAttribute('data-peek-more');
      /* 題を渡されていない畳みは、畳みの題を小窓の題にし、同じく中身だけを見せる（小さなやり方の呼び出し・2026-12-28） */
      var bare = k.tagName === 'DETAILS' && (!titleEl.textContent || more !== null) && k.querySelector(':scope > summary');
      if (bare && !titleEl.textContent) titleEl.textContent = bare.textContent.trim().replace(/^詳しく\s*[—–-]\s*/, '');
      if (k.tagName === 'DETAILS' && titleEl.textContent && (el.hidden || bare)) {
        var plain = document.createElement('div');
        Array.prototype.slice.call(k.children).forEach(function (c) { if (c.tagName !== 'SUMMARY') plain.appendChild(c); });
        k = plain;
      }
      relink(k, doc, url);
      bodyEl.appendChild(k);
      fillLooks(bodyEl, a);
      markPages(bodyEl);
      /* data-peek-more="#id"：やり方の小窓からは、ページの概要でなく、そのやり方の続き（もとにした見方）を開く。空なら何も出さない（2026-12-29） */
      var moreEl = more && doc.getElementById(more.slice(1));
      if (moreEl) setSource(url.pathname.split('/').pop() + more, moreEl.querySelector('summary').textContent.trim(), true);
      else if (more === null && url.pathname !== location.pathname) setSource(url.pathname.split('/').pop(), pageTitle(doc));
      opener = from;
      if (typeof dlg.showModal === 'function') { if (!dlg.open) dlg.showModal(); } else dlg.setAttribute('open', '');
      document.documentElement.classList.add('peek-open');
      bodyEl.scrollTop = 0;
      dlg.querySelector('.peek__close').focus();
      if (mk) mk.scrollIntoView({ block: 'center' });
    }).catch(function () { delete remoteCache[key]; location.href = a.href; });
  }
  Array.prototype.forEach.call(document.querySelectorAll('a[data-peek-remote]'), function (a) {
    a.classList.add('peek-link');
    a.setAttribute('aria-haspopup', 'dialog');
  });

  /* 1d. ?peek=跳び先 で開いたら、読み込んだあとに同じ小窓を開く。ほかのサイトのページは読まない */
  (function () {
    var k = new URLSearchParams(location.search).get('peek');
    if (!k) {
      /* 本文に出さない説明（図の読み方など）を #id で指して来たら、呼ぶ印の所まで送り、その小窓を開く。隠れているので、送る先が無いため（2026-12-25） */
      var id = '';
      try { id = decodeURIComponent(location.hash.slice(1)); } catch (e) { return; }
      var hid = id && document.getElementById(id);
      if (!hid || !hid.hidden || !peekable(hid)) return;
      var mk = Array.prototype.filter.call(document.querySelectorAll('a.info-i'), function (x) { return x.getAttribute('href') === '#' + id; })[0] || null;
      if (mk) mk.scrollIntoView({ block: 'center' });
      openPeek(hid, mk);
      return;
    }
    if (k.charAt(0) === '#') {
      var el = document.getElementById(k.slice(1));
      if (peekable(el)) openPeek(el, null);
      return;
    }
    var u;
    try { u = new URL(k, location.href); } catch (e) { return; }
    if (u.origin !== location.origin || !/\.html$/.test(u.pathname) || !u.hash) return;
    var a = Array.prototype.filter.call(document.querySelectorAll('a[data-peek-remote]'), function (x) {
      return x.getAttribute('href') === k;
    })[0];
    if (!a) { a = document.createElement('a'); a.setAttribute('href', k); }
    openRemote(a, a.isConnected ? a : null);
  })();

  /* ---------- 2. 戻るボタン ---------- */
  var back = document.createElement('div');
  back.className = 'jump-back';
  back.hidden = true;
  back.innerHTML =
    '<button type="button" class="jump-back__go">↩ ' + T.back + '</button>' +
    '<button type="button" class="jump-back__x" aria-label="' + T.dismiss + '">×</button>';
  document.body.appendChild(back);
  var origin = null;

  back.querySelector('.jump-back__go').addEventListener('click', function () {
    var o = origin;
    back.hidden = true;
    origin = null;
    if (!o) return;
    /* native の smooth は背景の描画と干渉して途中で止まるので使わない（DESIGN-RULES §13） */
    o.scrollIntoView({ block: 'center' });
    if (o.focus) o.focus({ preventScroll: true });
  });
  back.querySelector('.jump-back__x').addEventListener('click', function () { back.hidden = true; origin = null; });

  /* 小窓の「この章へ移る」：小窓を閉じて跳び、戻るボタンを出す。跳ぶのは reader-flow.js（偽のリンクを押す） */
  dlg.querySelector('.peek__go').addEventListener('click', function () {
    var t = leadTarget;
    if (!t) return;
    var o = opener;
    closePeek(true);
    var a = document.createElement('a');
    a.href = '#' + t.id;
    a.hidden = true;
    host.appendChild(a);
    origin = o;
    back.hidden = false;
    /* 横取りの段を通さずに跳ぶ：印は小窓で開く跳び先なので、横取りに捕まらないよう一度だけ外す */
    skipNext = true;
    a.click();
    host.removeChild(a);
  });

  /* ---------- リンクの横取り（reader-flow.js の跳びより先に、捕捉の段で見る） ---------- */
  var skipNext = false;
  document.addEventListener('click', function (e) {
    if (skipNext) { skipNext = false; return; }
    var pa = e.target.closest ? e.target.closest('a[data-peek-page]') : null;
    if (pa && !(e.metaKey || e.ctrlKey || e.shiftKey)) {
      e.preventDefault();
      e.stopPropagation();
      openPage(pa);
      return;
    }
    var ra = e.target.closest ? e.target.closest('a[data-peek-remote]') : null;
    if (ra && !(e.metaKey || e.ctrlKey || e.shiftKey)) {
      e.preventDefault();
      e.stopPropagation();
      openRemote(ra, dlg.contains(ra) ? opener : ra);
      return;
    }
    if (REMOTE_ONLY) return;
    var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
    if (!a || a.closest('#toc')) return;
    var el = targetOf(a);
    if (!el) return;
    var inPeek = dlg.contains(a);
    if (peekable(el) && !(inPeek && dlg.contains(el))) {
      e.preventDefault();
      e.stopPropagation();
      /* 小窓の中のリンクから別の小窓へ移るときは、最初に開いたリンクを戻り先に残す */
      openPeek(el, inPeek ? opener : a);
      return;
    }
    /* ふつうの跳び。跳ぶのは reader-flow.js。ここでは戻り先だけ覚える */
    if (inPeek) closePeek(true);
    origin = inPeek ? opener : a;
    back.hidden = false;
  }, true);
})();

/* ---------- 3. 図の拡大（2026-12-12・心の現状分析手法の見方の図） ----------
 * 図は右上に拡大のボタンを置き、図そのものを押しても拡大しない（DESIGN-RULES §16・2026-12-19）。
 * data-zoom の付いた図（<figure data-zoom><img …> か、ページに直に置いた <svg>。div などに包まれた SVG も、並んだ複数の SVG も開く）に「拡大する」ボタンを置き、押すとウィンドウいっぱいの
 * モーダルで画像を開く。見た目は HOME のデザインフローの図の「拡大する」（src/ui/design-flow.js の df-zoom）にそろえる。
 * 行き先のある図（data-zoom-href。アプリの画面の写しなど）は、図を押しても開き、画面いっぱいでなく小窓で見せ、右下に行き先へ移るボタンを置く。
 * ボタンの文字は data-zoom-go（2027-01-01）。
 * 題は data-zoom-title。JS の無い画面にはボタンを出さない。小窓に写された図には置き直さない。
 * 図の中のリンク（概念ページのクラス図の箱 a.uml-link ほか・2026-12-19）：拡大は図を押すのでなくボタンで開くので、箱を押すとリンクへ行く。
 * 拡大の中では ZOOM_LINKS で決める。'follow'：押せる。ページの中へのリンク（#…）は、拡大を閉じてから、ページに置いた元の図の同じリンクで跳ぶ
 * （戻るボタンの戻り先が、閉じた拡大の中の写しにならないよう）。'off'：拡大は見るだけにし、写しのリンクを外す。
 */
(function () {
  'use strict';
  if (typeof document === 'undefined' || typeof HTMLDialogElement === 'undefined') return;
  var EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  var T = EN ? { zoom: 'Enlarge', close: 'Close', go: 'Open the page' } : { zoom: '拡大する', close: '閉じる', go: 'ページを開く' };
  var figs = document.querySelectorAll('figure[data-zoom]');
  if (!figs.length) return;
  var ZOOM_LINKS = 'follow';
  var dlg = null;
  var opener = null;
  var shown = null;
  function ensure() {
    if (dlg) return dlg;
    dlg = document.createElement('dialog');
    dlg.className = 'fig-zoom-modal';
    dlg.setAttribute('aria-labelledby', 'fig-zoom-title');
    dlg.innerHTML = '<div class="fig-zoom-modal__head"><h2 class="fig-zoom-modal__title" id="fig-zoom-title"></h2>' +
      '<button type="button" class="fig-zoom-modal__x" aria-label="' + T.close + '">×</button></div>' +
      '<div class="fig-zoom-modal__body"><img alt=""></div>' +
      '<div class="fig-zoom-modal__foot" hidden><a class="fig-zoom-modal__go"></a></div>';
    dlg.querySelector('.fig-zoom-modal__x').addEventListener('click', function () { dlg.close(); });
    /* 小窓の形のときは、外側を押しても閉じる */
    dlg.addEventListener('click', function (e) {
      if (e.target !== dlg || !dlg.classList.contains('fig-zoom-modal--go')) return;
      var r = dlg.getBoundingClientRect();
      if (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom) dlg.close();
    });
    dlg.addEventListener('close', function () { if (opener) opener.focus({ preventScroll: !!dlg.leaving }); dlg.leaving = false; });
    /* 拡大の中のページ内リンク：拡大を閉じ、元の図の同じリンクを押し直す（ZOOM_LINKS が 'follow' のとき） */
    dlg.addEventListener('click', function (e) {
      var a = e.target.closest ? e.target.closest('a[href^="#"]') : null;
      if (!a || !shown || e.metaKey || e.ctrlKey || e.shiftKey) return;
      var orig = shown.querySelector('svg a[href="' + a.getAttribute('href').replace(/"/g, '\\"') + '"]');
      if (!orig) return;
      e.preventDefault();
      e.stopPropagation();
      dlg.leaving = true;
      dlg.close();
      orig.dispatchEvent(new MouseEvent('click', { bubbles: true, cancelable: true, view: window }));
    });
    document.body.appendChild(dlg);
    return dlg;
  }
  /* 写しの中の id に接頭を付け、写しの中を指す参照（url(#…)・aria-labelledby などの id の並び・#… の href）も合わせる。
   * ページに置いた元の図と、拡大の写しとで、id が二重にならないように（2026-12-19）。ページの章への #… は写しの外を指すので、そのまま */
  var seq = 0;
  var IDREFS = ['aria-labelledby', 'aria-describedby', 'aria-controls', 'aria-owns', 'aria-flowto', 'aria-details'];
  function prefixIds(root) {
    var pre = 'fz' + (++seq) + '-';
    var map = {};
    Array.prototype.forEach.call(root.querySelectorAll('[id]'), function (x) {
      map[x.id] = pre + x.id;
      x.id = pre + x.id;
    });
    if (!Object.keys(map).length) return;
    var url = function (v) {
      return v.replace(/url\(\s*(['"]?)#([^'")\s]+)\1\s*\)/g, function (m, q, id) { return map[id] ? 'url(#' + map[id] + ')' : m; });
    };
    Array.prototype.forEach.call(root.querySelectorAll('*'), function (x) {
      Array.prototype.forEach.call(x.attributes, function (a) {
        var v = a.value;
        var w = v;
        if (IDREFS.indexOf(a.name) >= 0) {
          w = v.split(/\s+/).map(function (t) { return map[t] || t; }).join(' ');
        } else if ((a.localName === 'href') && v.charAt(0) === '#') {
          if (map[v.slice(1)]) w = '#' + map[v.slice(1)];
        } else if (v.indexOf('url(') >= 0) {
          w = url(v);
        }
        if (w !== v) x.setAttributeNS(a.namespaceURI, a.name, w);
      });
      if (x.localName === 'style' && x.textContent.indexOf('url(') >= 0) x.textContent = url(x.textContent);
    });
  }
  /* 図そのものの img か SVG だけを拾う：題（figcaption）とボタンの中の小さな印、SVG の中の SVG は除く */
  function own(x) {
    return !x.closest('button') && !x.closest('figcaption') && !(x.parentElement && x.parentElement.closest('svg'));
  }
  /* 行き先のある図なら、右下のボタンに行き先を入れる */
  function setGo(d, fig) {
    var href = fig.getAttribute('data-zoom-href');
    var go = d.querySelector('.fig-zoom-modal__go');
    d.classList.toggle('fig-zoom-modal--go', !!href);
    d.querySelector('.fig-zoom-modal__foot').hidden = !href;
    if (href) { go.setAttribute('href', href); go.textContent = (fig.getAttribute('data-zoom-go') || T.go) + ' →'; }
    else go.removeAttribute('href');
  }
  function open(fig, btn) {
    var src = Array.prototype.filter.call(fig.querySelectorAll('img'), function (x) { return own(x); })[0] || null;
    var svgs = Array.prototype.filter.call(fig.querySelectorAll('svg'), function (x) { return own(x); });
    /* 幅ごとに描き分けた図（.fig-wide と .fig-narrow）は、いま見えているほうだけを写す（2026-12-30） */
    var seen = Array.prototype.filter.call(svgs, function (x) { return getComputedStyle(x).display !== 'none'; });
    if (seen.length) svgs = seen;
    var svg = svgs[0] || null;
    if (!src && !svg) return;
    /* img と SVG の両方があれば、先に置かれたほうを開く */
    if (src && svg) {
      if (svg.compareDocumentPosition(src) & Node.DOCUMENT_POSITION_FOLLOWING) src = null;
      else { svgs = []; svg = null; }
    }
    var d = ensure();
    setGo(d, fig);
    var img = d.querySelector('.fig-zoom-modal__body img');
    var old = d.querySelector('.fig-zoom-modal__body > svg, .fig-zoom-modal__body > .fig-zoom-modal__many');
    if (old) old.remove();
    img.hidden = !src;
    if (svg) {
      /* ページに置いた SVG は写して開く（中のリンクも押せる）。縦横の比は viewBox から取る。並んだ SVG は並べたまま開く */
      var copies = svgs.map(function (x) {
        var c = x.cloneNode(true);
        c.removeAttribute('id');
        c.removeAttribute('style');
        prefixIds(c);
        if (ZOOM_LINKS === 'off') {
          Array.prototype.forEach.call(c.querySelectorAll('a[href]'), function (y) { y.removeAttribute('href'); y.removeAttribute('aria-label'); });
        }
        return c;
      });
      var copy = copies[0];
      if (copies.length > 1) {
        copy = document.createElement('div');
        copy.className = 'fig-zoom-modal__many';
        copies.forEach(function (c) { copy.appendChild(c); });
      }
      shown = fig;
      d.querySelector('.fig-zoom-modal__body').appendChild(copy);
      var vb = copies.length === 1 && svg.viewBox && svg.viewBox.baseVal;
      d.querySelector('.fig-zoom-modal__body').style.setProperty('--fz-ar', vb && vb.width && vb.height ? String(vb.width / vb.height) : '1.24');
      d.querySelector('.fig-zoom-modal__title').textContent = fig.getAttribute('data-zoom-title') || '';
      opener = btn;
      d.showModal();
      d.querySelector('.fig-zoom-modal__x').focus();
      return;
    }
    img.src = src.currentSrc || src.src;
    img.alt = src.alt || '';
    /* 縦横の比で、画面の高さに収まる幅を決める（CSS の --fz-ar） */
    if (src.naturalWidth && src.naturalHeight) d.querySelector('.fig-zoom-modal__body').style.setProperty('--fz-ar', String(src.naturalWidth / src.naturalHeight));
    d.querySelector('.fig-zoom-modal__title').textContent = fig.getAttribute('data-zoom-title') || '';
    opener = btn;
    d.showModal();
    d.querySelector('.fig-zoom-modal__body').scrollTop = 0;
    d.querySelector('.fig-zoom-modal__x').focus();
  }
  Array.prototype.forEach.call(figs, function (fig) {
    if (fig.closest('dialog')) return;
    var first = fig.firstElementChild;
    if (first && first.classList.contains('fig-zoom')) return;
    var btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'fig-zoom';
    btn.textContent = T.zoom;
    btn.addEventListener('click', function () { open(fig, btn); });
    fig.insertBefore(btn, first);
    if (fig.hasAttribute('data-zoom-href')) {
      Array.prototype.forEach.call(fig.querySelectorAll('img'), function (x) {
        if (own(x)) x.addEventListener('click', function () { open(fig, btn); });
      });
    }
  });
})();
