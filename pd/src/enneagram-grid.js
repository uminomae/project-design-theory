/*
  エニアグラムとは の章「型の中の、健全さの九つのレベル」の 81 升の表。
  本文：型を選ぶつまみと、選んだ型の九つのレベル。升を押すと、すぐ下（広い幅では横）の欄に説明。
  全画面：81 升を一度に。升を押すと、広い幅では右の欄、狭い幅では下から出るシートに説明。
  Esc・戻る：上の一つだけを閉じる（シート → 全画面の順）。開くたびに履歴に一段を足す。
  フォーカス：開いたら閉じるボタンへ、閉じたら開いたボタン（押した升）へ戻す。
  文の出どころ：型の名前・根の恐れ・根の願い＝ページの表（アレクサンダーとシュニプケの訳）。
  レベルの名前と範囲の説明＝ページの章の本文（エニアグラム研究所の解説の要約）。
  升の題＝ページの見本（斜めの線より左上の 28 升だけ）。研究所や本の文は写さない。
*/
(function () {
  'use strict';
  var root = document.querySelector('[data-ennea-grid]');
  if (!root) return;

  var TYPES = [
    ['完璧を求める人', '悪いこと、堕落していること', '善くあること、誠実であること'],
    ['助ける人', '愛される値打ちがないこと、望まれないこと', '愛されること'],
    ['達成する人', '値打ちがないこと、取るに足りないこと、人を失望させること', '価値があり、受け容れられること'],
    ['個性的な人', '自分らしさや、自分だけの意味がないこと', '内側の経験にもとづく意味があること'],
    ['調べる人', '役に立たないこと、無力なこと、できないこと', '有能で、力があること'],
    ['忠実な人', '安心と支えがないこと', '安心と支えがあること'],
    ['熱中する人', '縛られること、痛みの中にいること', '幸せで、満たされていること'],
    ['挑む人', '人に傷つけられること、支配されること', '主導権を持ち、自分と人を守ること'],
    ['平和をもたらす人', 'つながりが切れること、離れること、迷うこと', '内と外の世界に、平和と安定があること']
  ];
  var LEVELS = ['解放', '心の力', '社会での値打ち', '偏り・社会での役割', '人を動かそうとする', '過剰な埋め合わせ', '踏みにじり', '囚われと強迫', '病的な破壊'];
  // 升の題の見本。型ごとに、レベル 1 から順に。斜めの線より左上（型 k はレベル 8−k まで）だけ
  var TITLES = [
    ['賢明な現実家', '分別ある人', '原則を説く教師', '理想の改革者', '秩序の人', '裁く完璧主義者', '許さない人間嫌い'],
    ['私心のない愛他家', '思いやる人', '育む助け手', 'あふれる友', '独占する「親密」', '尊大な「聖人」'],
    ['本物の人', '自信ある人', '抜きん出た模範', '張り合う地位追い', '体面を気にする実務家'],
    ['霊感の創り手', '自分を知る直観家', '自分を明かす個人', '想像の耽美家'],
    ['先駆の見者', '見抜く観察者', '集中する革新者'],
    ['勇敢な英雄', '引きつける友'],
    ['恍惚の味わい手'],
    [],
    []
  ];
  var RANGE = function (l) { return l <= 3 ? '健全' : (l <= 6 ? '通常' : '不健全'); };
  var UP = '解説は、健全の方へ上がることは、心と体がいまここにある度合いが増すことと同時に起き、性格の防衛の構造への囚われがゆるむ、と書いています。';
  var DOWN = '解説は、レベルを下がるほど、人は自我にとらわれ、性格は防衛的で、反応的で、自動的になる、と書いています。';
  var LEVEL_NOTE = {
    5: '解説は、レベル 5 では、人が自分と人を思うように動かして心の必要を満たそうとし、人との衝突を生む、と例を挙げています。',
    6: '解説は、レベル 5 のやり方で満たされず、不安が増すと、レベル 6 へ下がることがあり、振る舞いがより押しつけがましく、攻撃的になる、と例を挙げています。'
  };

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function title(t, l) { return TITLES[t - 1][l - 1] || ''; }
  function shade(btn, l) { btn.style.setProperty('--eg-a', String(0.05 + l * 0.07)); if (l >= 7) btn.classList.add('is-deep'); }

  // 説明を box に書く
  function explain(box, t, l) {
    box.textContent = '';
    var T = TYPES[t - 1];
    box.appendChild(el('p', 'eg-panel__kicker', RANGE(l) + 'の範囲'));
    box.appendChild(el('h3', 'eg-panel__title', t + '　' + T[0] + ' × レベル ' + l + '　' + LEVELS[l - 1]));
    var ti = title(t, l);
    box.appendChild(el('p', 'eg-panel__name', ti ? '見本の題：' + ti : 'この升の見本の題は、省いています。'));
    var dl = el('dl', 'eg-panel__dl');
    dl.appendChild(el('dt', null, '型の根の恐れ'));
    dl.appendChild(el('dd', null, T[1]));
    dl.appendChild(el('dt', null, '型の根の願い'));
    dl.appendChild(el('dd', null, T[2]));
    box.appendChild(dl);
    box.appendChild(el('p', null, l <= 3 ? UP : DOWN));
    if (LEVEL_NOTE[l]) box.appendChild(el('p', null, LEVEL_NOTE[l]));
    box.appendChild(el('p', 'eg-panel__wip', '🚧 この升だけの説明は、工事中です。'));
    var p = el('p', 'eg-panel__link');
    var a = el('a', null, 'エニアグラム研究所の、型 ' + t + ' のページ（英語。Levels of Development の節）');
    a.href = 'https://www.enneagraminstitute.com/type-' + t + '/';
    a.target = '_blank';
    a.rel = 'noopener';
    p.appendChild(a);
    box.appendChild(p);
  }

  /* ---- 本文：型を選ぶつまみ ＋ 九つのレベル ＋ 説明の欄 ---- */
  root.textContent = '';
  var tabs = el('div', 'eg-tabs');
  tabs.setAttribute('role', 'group');
  tabs.setAttribute('aria-label', '型を選ぶ');
  var list = el('ol', 'eg-list');
  list.setAttribute('aria-label', '選んだ型の九つのレベル');
  var panel = el('div', 'eg-panel');
  panel.setAttribute('aria-live', 'polite');
  panel.appendChild(el('p', 'eg-panel__hint', 'レベルを押すと、ここに説明が出ます。'));
  var cur = 1;

  TYPES.forEach(function (T, i) {
    var b = el('button', 'eg-tab');
    b.type = 'button';
    b.appendChild(el('span', 'eg-tab__n', String(i + 1)));
    b.appendChild(el('span', 'eg-tab__name', T[0]));
    b.setAttribute('aria-pressed', i === 0 ? 'true' : 'false');
    b.addEventListener('click', function () { pick(i + 1); });
    tabs.appendChild(b);
  });

  function pick(t) {
    cur = t;
    tabs.querySelectorAll('.eg-tab').forEach(function (b, i) { b.setAttribute('aria-pressed', String(i + 1 === t)); });
    list.textContent = '';
    for (var l = 1; l <= 9; l++) {
      var li = el('li');
      var b = el('button', 'eg-row');
      b.type = 'button';
      shade(b, l);
      b.appendChild(el('span', 'eg-row__lv', 'レベル ' + l + '　' + LEVELS[l - 1]));
      var ti = title(t, l);
      b.appendChild(el('span', 'eg-row__title' + (ti ? '' : ' is-empty'), ti || '（見本の題は省略）'));
      b.dataset.l = String(l);
      b.addEventListener('click', function (e) {
        var lv = Number(e.currentTarget.dataset.l);
        list.querySelectorAll('.eg-row').forEach(function (x) { x.setAttribute('aria-pressed', String(x === e.currentTarget)); });
        explain(panel, cur, lv);
        if (window.matchMedia('(max-width: 899px)').matches) panel.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
      });
      b.setAttribute('aria-pressed', 'false');
      li.appendChild(b);
      list.appendChild(li);
    }
    panel.textContent = '';
    panel.appendChild(el('p', 'eg-panel__hint', 'レベルを押すと、ここに説明が出ます。'));
  }

  var openBtn = el('button', 'fig-zoom eg-open', '全画面で 81 升を開く');
  openBtn.type = 'button';
  var body = el('div', 'eg-body');
  body.appendChild(list);
  body.appendChild(panel);
  root.appendChild(openBtn);
  root.appendChild(tabs);
  root.appendChild(body);
  pick(1);

  /* ---- 全画面：81 升 ---- */
  var dlg = null, grid, side, sheet, sheetBox, lastCell = null;
  var layers = []; // 'full' | 'sheet'
  var narrow = window.matchMedia('(max-width: 899px)');

  function build() {
    dlg = el('dialog', 'eg-modal');
    dlg.setAttribute('aria-labelledby', 'eg-modal-title');
    var head = el('div', 'eg-modal__head');
    var h = el('h2', 'eg-modal__title', '九つの型 × 九つのレベル（81 升）');
    h.id = 'eg-modal-title';
    var x = el('button', 'eg-x', '×');
    x.type = 'button';
    x.setAttribute('aria-label', '閉じる');
    x.addEventListener('click', function () { closeTop(); });
    head.appendChild(h);
    head.appendChild(x);
    var wrap = el('div', 'eg-modal__wrap');
    var scroller = el('div', 'eg-modal__grid');
    grid = el('table', 'eg-table');
    var cap = el('p', 'eg-modal__cap', '升を押すと説明が出ます。升の題は見本で、斜めの線より左上の 28 升だけに入れています。');
    scroller.appendChild(cap);
    var thead = el('thead');
    var hr = el('tr');
    hr.appendChild(el('th', 'eg-corner', 'レベル＼型'));
    TYPES.forEach(function (T, i) {
      var th = el('th', null);
      th.scope = 'col';
      th.appendChild(el('span', 'eg-th__n', String(i + 1)));
      th.appendChild(el('span', 'eg-th__name', T[0]));
      hr.appendChild(th);
    });
    thead.appendChild(hr);
    grid.appendChild(thead);
    var tb = el('tbody');
    for (var l = 1; l <= 9; l++) {
      var tr = el('tr');
      if (l === 4 || l === 7) tr.className = 'eg-break';
      var rh = el('th', null);
      rh.scope = 'row';
      rh.appendChild(el('span', 'eg-rh__n', String(l)));
      rh.appendChild(el('span', 'eg-rh__name', LEVELS[l - 1]));
      rh.appendChild(el('span', 'eg-rh__range', RANGE(l)));
      tr.appendChild(rh);
      for (var t = 1; t <= 9; t++) {
        var td = el('td');
        var b = el('button', 'eg-cell');
        b.type = 'button';
        shade(b, l);
        var ti = title(t, l);
        b.textContent = ti || '';
        if (!ti) b.classList.add('is-empty');
        b.setAttribute('aria-label', '型 ' + t + ' ' + TYPES[t - 1][0] + '、レベル ' + l + ' ' + LEVELS[l - 1] + (ti ? '、見本の題 ' + ti : ''));
        b.dataset.t = String(t);
        b.dataset.l = String(l);
        td.appendChild(b);
        tr.appendChild(td);
      }
      tb.appendChild(tr);
    }
    grid.appendChild(tb);
    grid.addEventListener('click', function (e) {
      var b = e.target.closest('.eg-cell');
      if (!b) return;
      grid.querySelectorAll('.eg-cell[aria-pressed]').forEach(function (x) { x.removeAttribute('aria-pressed'); });
      b.setAttribute('aria-pressed', 'true');
      lastCell = b;
      var t = Number(b.dataset.t), l = Number(b.dataset.l);
      if (narrow.matches) {
        explain(sheetBox, t, l);
        openSheet();
      } else {
        explain(side, t, l);
      }
    });
    scroller.appendChild(grid);
    side = el('div', 'eg-modal__side');
    side.setAttribute('aria-live', 'polite');
    side.appendChild(el('p', 'eg-panel__hint', '升を押すと、ここに説明が出ます。'));
    wrap.appendChild(scroller);
    wrap.appendChild(side);
    // 狭い幅：下から出るシート
    sheet = el('div', 'eg-sheet');
    sheet.setAttribute('role', 'region');
    sheet.setAttribute('aria-label', '升の説明');
    sheet.hidden = true;
    var sx = el('button', 'eg-x eg-sheet__x', '×');
    sx.type = 'button';
    sx.setAttribute('aria-label', '説明を閉じる');
    sx.addEventListener('click', function () { closeTop(); });
    sheetBox = el('div', 'eg-sheet__box');
    sheet.appendChild(sx);
    sheet.appendChild(sheetBox);
    dlg.appendChild(head);
    dlg.appendChild(wrap);
    dlg.appendChild(sheet);
    // Esc：ダイアログの既定の閉じ方を止め、上の一つだけを閉じる
    dlg.addEventListener('cancel', function (e) { e.preventDefault(); closeTop(); });
    dlg.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { e.preventDefault(); closeTop(); }
    });
    document.body.appendChild(dlg);
  }

  function push(name) {
    layers.push(name);
    try { history.pushState({ egLayers: layers.length }, ''); } catch (_) { /* 履歴に積めない所では Esc と × だけ */ }
  }
  // × と Esc は履歴を一段戻し、閉じるのは popstate でする（戻るボタンと同じ道を通す）
  function closeTop() {
    if (!layers.length) return;
    if (history.state && history.state.egLayers === layers.length) history.back();
    else popLayer();
  }
  function popLayer() {
    var top = layers.pop();
    if (top === 'sheet') {
      sheet.hidden = true;
      sheet.classList.remove('is-open');
      if (lastCell) refocus(lastCell);
    } else if (top === 'full') {
      if (!sheet.hidden) { sheet.hidden = true; sheet.classList.remove('is-open'); }
      if (dlg.open) dlg.close();
      document.documentElement.classList.remove('eg-lock');
      refocus(openBtn);
    }
  }
  // 戻るボタンで閉じたとき、ブラウザが後からフォーカスを外すことがあるので、次の描画でもう一度当てる
  function refocus(b) { b.focus(); requestAnimationFrame(function () { if (document.activeElement !== b) b.focus(); }); setTimeout(function () { if (document.activeElement !== b) b.focus(); }, 60); }
  window.addEventListener('popstate', function (e) {
    var want = (e.state && e.state.egLayers) || 0;
    while (layers.length > want) popLayer();
  });

  function openFull() {
    if (!dlg) build();
    if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
    document.documentElement.classList.add('eg-lock');
    push('full');
    dlg.querySelector('.eg-modal__head .eg-x').focus();
  }
  function openSheet() {
    if (sheet.hidden) {
      sheet.hidden = false;
      sheet.classList.add('is-open');
      push('sheet');
    }
    sheet.querySelector('.eg-sheet__x').focus();
    sheet.scrollTop = 0;
  }
  openBtn.addEventListener('click', openFull);
  // 幅が変わったら、シートの説明を横の欄へ移す
  narrow.addEventListener('change', function () {
    if (!dlg || narrow.matches || sheet.hidden) return;
    side.textContent = '';
    while (sheetBox.firstChild) side.appendChild(sheetBox.firstChild);
    closeTop();
  });
})();
