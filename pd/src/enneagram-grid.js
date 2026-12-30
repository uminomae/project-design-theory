/*
  81 升の表。エニアグラムとはの章「型の中の、健全さの九つのレベル」と、心の現状分析手法の #pa-81 に置く。
  本文：型を選ぶつまみと、選んだ型の九つのレベル。升を押すと、すぐ下（広い幅では横）の欄に説明。
  全画面：81 升を一度に。升を押すと、広い幅では右の欄、狭い幅では下から出るシートに説明。
  Esc・戻る：上の一つだけを閉じる（シート → 全画面の順）。開くたびに履歴に一段を足す。
  フォーカス：開いたら閉じるボタンへ、閉じたら開いたボタン（押した升）へ戻す。
  文の出どころ：型の名前・根の恐れ・根の願い＝ページの表（アレクサンダーとシュニプケの訳）。
  レベルの名前＝ページの章の本文。
  データ：src/content/enneagram-81.json（data-ennea-grid の値で場所を変えられる。ほかのページでも使う）。
  英語のページ（<html lang="en">）では画面の文を英語にし、データは src/content/enneagram-81-en.json（日本語のデータから訳したもの）を指す。
  升の題と説明＝このページが、根の恐れ・根の願いとレベルの名前だけから作った場面の見本（81 升すべて）。研究所や本のレベルの説明は、訳しも要約もしない。
*/
(function () {
  'use strict';
  var root = document.querySelector('[data-ennea-grid]');
  if (!root) return;
  // 画面の文。英語のページでは英語にする
  var EN = /^en/i.test(document.documentElement.lang || '');
  var SP = EN ? ' ' : '　';
  var L = EN ? {
    fail: 'Could not load the table of 81. Open it on What Is the Enneagram',
    legendTitle: 'How to read the table',
    legend: [
      ['Type', 'Nine. Choose one with the buttons above (in full screen they sit side by side)'],
      ['Level', '1–3 are healthy, 4–6 average, 7–9 unhealthy. The darker the color, the stronger the grip of the protection'],
      ['Press a cell', 'Portrait, how it shows, root fear and root desire. The portrait and how it shows are examples made by this site'],
      ['More', 'The Levels of Development section on the Enneagram Institute\'s page for the type']
    ],
    level: 'Level ',
    portrait: 'Portrait', shows: 'How it shows', fear: 'Root fear', desire: 'Root desire', more: 'More',
    typeLink: function (t) { return 'About type ' + t + ' (Enneagram Institute)'; },
    chooseType: 'Choose a type', levelsOf: 'The nine levels of the chosen type',
    hintLevel: 'Press a level to see its description here.',
    open: 'Open all 81 cells in full screen',
    headTitle: 'Table of 81 — nine types × nine levels',
    modalTitle: 'Nine types × nine levels (81 cells)',
    close: 'Close',
    cap: 'Press a cell to see its description. Levels 1–3 are healthy, 4–6 average, 7–9 unhealthy.',
    corner: 'Level \\ Type',
    cellLabel: function (t, tn, l, ln, ti) { return 'Type ' + t + ' ' + tn + ', level ' + l + ' ' + ln + ', portrait: ' + ti; },
    hintCell: 'Press a cell to see its description here.',
    sheet: 'Description of the cell', closeSheet: 'Close the description'
  } : {
    fail: '81 升の表を読み込めませんでした。エニアグラムとはのページで開く',
    legendTitle: '表の読み方',
    legend: [
      ['型', '九つ。上のつまみで選ぶ（全画面では横に並ぶ）'],
      ['レベル', '1〜3 は健全、4〜6 は通常、7〜9 は不健全。色が濃いほど、守りへの囚われが強い'],
      ['升を押すと', '人物像・現れ方・根の恐れ・根の願い。人物像と現れ方は、このページが作った見本'],
      ['詳しく', 'エニアグラム研究所の型のページ（英語）の Levels of Development の節へ']
    ],
    level: 'レベル ',
    portrait: '人物像', shows: '現れ方', fear: '根の恐れ', desire: '根の願い', more: '詳しく',
    typeLink: function (t) { return '型 ' + t + ' の解説（英語）'; },
    chooseType: '型を選ぶ', levelsOf: '選んだ型の九つのレベル',
    hintLevel: 'レベルを押すと、ここに説明が出ます。',
    open: '全画面で 81 升を開く',
    headTitle: '81 升の表 — 九つの型 × 九つのレベル',
    modalTitle: '九つの型 × 九つのレベル（81 升）',
    close: '閉じる',
    cap: '升を押すと説明が出ます。レベル 1〜3 は健全、4〜6 は通常、7〜9 は不健全。',
    corner: 'レベル＼型',
    cellLabel: function (t, tn, l, ln, ti) { return '型 ' + t + ' ' + tn + '、レベル ' + l + ' ' + ln + '、人物像 ' + ti; },
    hintCell: '升を押すと、ここに説明が出ます。',
    sheet: '升の説明', closeSheet: '説明を閉じる'
  };
  var src = root.getAttribute('data-ennea-grid') || '../src/content/enneagram-81.json';
  fetch(src).then(function (r) { if (!r.ok) throw new Error(r.status); return r.json(); }).then(start).catch(function (e) {
    if (window.console) console.error(e);
    root.textContent = '';
    var a = document.createElement('a');
    a.href = EN ? 'enneagram-en.html#the-nine-levels-of-health-within-a-type' : 'enneagram.html#型の中の健全さの九つのレベル';
    a.textContent = L.fail;
    root.appendChild(a);
  });

  function start(D) {
  var TYPES = D.types.map(function (t) { return [t.name, t.fear, t.desire]; });
  var LEVELS = D.levels.map(function (x) { return x.name; });
  var TITLES = D.titles;
  var RANGE = function (l) { return D.levels[l - 1].range; };
  var NOTES = D.notes;
  // 表の読み方（凡例）。升ごとに繰り返さず、ここに一度だけ
  var LEGEND = L.legend;
  function legend() {
    var box = el('div', 'eg-legend');
    box.appendChild(el('p', 'eg-legend__title', L.legendTitle));
    var dl = el('dl', null);
    LEGEND.forEach(function (x) { dl.appendChild(el('dt', null, x[0])); dl.appendChild(el('dd', null, x[1])); });
    box.appendChild(dl);
    return box;
  }

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function title(t, l) { return TITLES[t - 1][l - 1] || ''; }
  function shade(btn, l) { btn.style.setProperty('--eg-a', String(0.05 + l * 0.07)); if (l >= 7) btn.classList.add('is-deep'); }

  // 説明を box に書く：見出しと中身の組み
  function explain(box, t, l) {
    box.textContent = '';
    var T = TYPES[t - 1];
    box.appendChild(el('h3', 'eg-panel__title', t + SP + T[0] + ' × ' + L.level + l + SP + LEVELS[l - 1] + (EN ? ' (' + RANGE(l) + ')' : '（' + RANGE(l) + '）')));
    var dl = el('dl', 'eg-panel__dl');
    function item(k, v) { dl.appendChild(el('dt', null, k)); var dd = el('dd', null); if (typeof v === 'string') dd.textContent = v; else dd.appendChild(v); dl.appendChild(dd); }
    item(L.portrait, title(t, l));
    item(L.shows, NOTES[t - 1][l - 1]);
    item(L.fear, T[1]);
    item(L.desire, T[2]);
    var a = el('a', null, L.typeLink(t));
    a.href = 'https://www.enneagraminstitute.com/type-' + t + '/';
    a.target = '_blank';
    a.rel = 'noopener';
    item(L.more, a);
    box.appendChild(dl);
  }

  /* ---- 本文：型を選ぶつまみ ＋ 九つのレベル ＋ 説明の欄 ---- */
  root.textContent = '';
  var tabs = el('div', 'eg-tabs');
  tabs.setAttribute('role', 'group');
  tabs.setAttribute('aria-label', L.chooseType);
  var list = el('ol', 'eg-list');
  list.setAttribute('aria-label', L.levelsOf);
  var panel = el('div', 'eg-panel');
  panel.setAttribute('aria-live', 'polite');
  panel.appendChild(el('p', 'eg-panel__hint', L.hintLevel));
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
      b.appendChild(el('span', 'eg-row__lv', L.level + l + SP + LEVELS[l - 1]));
      b.appendChild(el('span', 'eg-row__lv-s', l + ' ' + LEVELS[l - 1]));
      var ti = title(t, l);
      b.appendChild(el('span', 'eg-row__title', ti));
      b.dataset.l = String(l);
      b.addEventListener('click', function (e) {
        var me = e.currentTarget;
        var lv = Number(me.dataset.l);
        if (window.matchMedia('(max-width: 899px)').matches) {
          // 狭い幅：押した行のすぐ下に開く（アコーディオン）。もう一度押すと閉じる
          var acc = me.nextElementSibling;
          var wasOpen = !acc.hidden;
          list.querySelectorAll('.eg-acc').forEach(function (x) { x.hidden = true; x.textContent = ''; });
          list.querySelectorAll('.eg-row').forEach(function (x) { x.setAttribute('aria-pressed', 'false'); x.setAttribute('aria-expanded', 'false'); });
          if (wasOpen) return;
          explain(acc, cur, lv);
          acc.hidden = false;
          me.setAttribute('aria-pressed', 'true');
          me.setAttribute('aria-expanded', 'true');
          me.scrollIntoView({ block: 'nearest', behavior: 'smooth' });
          return;
        }
        list.querySelectorAll('.eg-row').forEach(function (x) { x.setAttribute('aria-pressed', String(x === me)); });
        explain(panel, cur, lv);
      });
      b.setAttribute('aria-pressed', 'false');
      b.setAttribute('aria-expanded', 'false');
      var acc = el('div', 'eg-acc');
      acc.hidden = true;
      acc.setAttribute('aria-live', 'polite');
      li.appendChild(b);
      li.appendChild(acc);
      list.appendChild(li);
    }
    panel.textContent = '';
    panel.appendChild(el('p', 'eg-panel__hint', L.hintLevel));
  }

  var openBtn = el('button', 'fig-zoom eg-open', L.open);
  openBtn.type = 'button';
  var body = el('div', 'eg-body');
  body.appendChild(list);
  body.appendChild(panel);
  // 表の題と、その脇の i（押すと表の読み方を開く）
  var head = el('div', 'eg-head');
  head.appendChild(el('p', 'eg-head__title', L.headTitle));
  var info = el('button', 'eg-info', 'i');
  info.type = 'button';
  info.setAttribute('aria-label', L.legendTitle);
  info.setAttribute('aria-expanded', 'false');
  var leg = legend();
  leg.id = 'eg-legend-' + Math.random().toString(36).slice(2, 8);
  leg.hidden = true;
  info.setAttribute('aria-controls', leg.id);
  info.addEventListener('click', function () {
    var open = leg.hidden;
    leg.hidden = !open;
    info.setAttribute('aria-expanded', String(open));
  });
  head.appendChild(info);
  root.appendChild(head);
  root.appendChild(leg);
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
    var h = el('h2', 'eg-modal__title', L.modalTitle);
    h.id = 'eg-modal-title';
    var x = el('button', 'eg-x', '×');
    x.type = 'button';
    x.setAttribute('aria-label', L.close);
    x.addEventListener('click', function () { closeTop(); });
    head.appendChild(h);
    head.appendChild(x);
    var wrap = el('div', 'eg-modal__wrap');
    var scroller = el('div', 'eg-modal__grid');
    grid = el('table', 'eg-table');
    var cap = el('p', 'eg-modal__cap', L.cap);
    scroller.appendChild(cap);
    var thead = el('thead');
    var hr = el('tr');
    hr.appendChild(el('th', 'eg-corner', L.corner));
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
        b.textContent = ti;
        b.setAttribute('aria-label', L.cellLabel(t, TYPES[t - 1][0], l, LEVELS[l - 1], ti));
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
    side.appendChild(el('p', 'eg-panel__hint', L.hintCell));
    wrap.appendChild(scroller);
    wrap.appendChild(side);
    // 狭い幅：下から出るシート
    sheet = el('div', 'eg-sheet');
    sheet.setAttribute('role', 'region');
    sheet.setAttribute('aria-label', L.sheet);
    sheet.hidden = true;
    var sx = el('button', 'eg-x eg-sheet__x', '×');
    sx.type = 'button';
    sx.setAttribute('aria-label', L.closeSheet);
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
  }
})();
