/* source-note.js — 出所の小窓（DESIGN-RULES §16・2026-12-21）
 *
 * 読み物のあちこちにある「段階の呼び名は、読み物「自我の発達段階とは」の表によります。」のような、
 * ほかのページの表を指す一文から、その表を小窓で開く。中身は src/content/source-notes.json
 * （正本の md の表から pd/scripts/build-source-notes.py が作る）。正本 MD では次の形で書く：
 *   <a href="developmental-stages.html#章" data-source-note="stage-names">自我の発達段階とは</a>
 * 押すと、小窓（<dialog class="peek">。見た目は reader-peek.js の小窓と同じ・reader-flow.css）に、
 * 題・表の前の一、二文・表・出典を出し、右下に「詳細はこちら」（元のページのその章へのリンク）を置く。
 * JavaScript の無い画面と、読み込みに失敗したときは、ふつうのリンクとして元のページへ移る。
 * 読むのは reader-menu.js（読み物と訳の入口）。data-source-note のリンクが無いページでは何もしない。
 */
const links = typeof document === 'undefined' ? [] : [...document.querySelectorAll('a[data-source-note]')];
if (links.length) {
  const EN = (document.documentElement.lang || '').slice(0, 2) === 'en';
  const T = EN
    ? { close: 'Close', more: 'More details', cite: 'Source: ' }
    : { close: '閉じる', more: '詳細はこちら', cite: '出典：' };
  /* サイトの根（pd/）。この JS は src/ に置く */
  const ROOT = new URL('../', import.meta.url);
  const DATA = new URL('content/source-notes.json', import.meta.url);
  let data = null;
  const load = () => data || (data = fetch(DATA).then((r) => {
    if (!r.ok) throw new Error(String(r.status));
    return r.json();
  }).catch((e) => { data = null; throw e; }));

  const host = document.querySelector('.reader-article') || document.body;
  const dlg = document.createElement('dialog');
  dlg.className = 'peek source-note';
  dlg.setAttribute('aria-labelledby', 'source-note-title');
  dlg.innerHTML =
    '<div class="peek__head"><p class="peek__title" id="source-note-title"></p>' +
    '<button type="button" class="peek__close" aria-label="' + T.close + '">×</button></div>' +
    '<div class="peek__body"></div>' +
    '<div class="peek__foot"><a class="peek__go" href="#"></a></div>';
  host.appendChild(dlg);
  const titleEl = dlg.querySelector('.peek__title');
  const bodyEl = dlg.querySelector('.peek__body');
  const goEl = dlg.querySelector('.peek__go');
  let opener = null;

  const el = (tag, cls, text) => {
    const n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  };
  /* 升の一行 {s 太字・t 文・label 札・en 英語の呼び名} を、元のページの表と同じ形で書く */
  const cell = (tag, lines, label) => {
    const c = el(tag);
    if (label) c.setAttribute('data-label', label);
    lines.forEach((ln, i) => {
      if (i) c.appendChild(el('br'));
      if (ln.label) c.appendChild(document.createTextNode(ln.label + '：'));
      if (ln.s) c.appendChild(el('strong', '', ln.s));
      if (ln.t) c.appendChild(document.createTextNode(ln.t));
      if (ln.en) c.appendChild(el('span', 'en', ln.en));
    });
    return c;
  };

  function render(note, a) {
    titleEl.textContent = note.title;
    bodyEl.innerHTML = '';
    if (note.lead) bodyEl.appendChild(el('p', '', note.lead));
    const fit = el('div', 'tablefit ks-stack cols-' + note.columns.length);
    const wrap = el('div', 'tablewrap');
    const table = el('table');
    const head = el('thead');
    const hr = el('tr');
    note.columns.forEach((c) => hr.appendChild(el('th', '', c)));
    head.appendChild(hr);
    const body = el('tbody');
    note.rows.forEach((row) => {
      const tr = el('tr');
      row.forEach((lines, i) => tr.appendChild(cell('td', lines, note.columns[i])));
      body.appendChild(tr);
    });
    table.append(head, body);
    wrap.appendChild(table);
    fit.appendChild(wrap);
    bodyEl.appendChild(fit);
    if (note.cite) {
      const p = el('p', 'source-note__cite', T.cite);
      const ca = el('a', '', note.cite.text);
      ca.href = note.cite.url;
      ca.rel = 'noopener';
      p.appendChild(ca);
      bodyEl.appendChild(p);
    }
    /* 詳細はこちら：本文のリンクに # があればそれを、無ければ JSON の行き先（その章）を指す */
    const own = new URL(a.getAttribute('href'), location.href);
    goEl.href = own.hash ? own.href : new URL(note.href, ROOT).href;
    goEl.textContent = T.more;
  }

  function close() { if (dlg.open) dlg.close(); }
  dlg.addEventListener('close', () => {
    document.documentElement.classList.remove('peek-open');
    if (opener && opener.focus) opener.focus({ preventScroll: true });
  });
  dlg.querySelector('.peek__close').addEventListener('click', close);
  dlg.addEventListener('click', (e) => { if (e.target === dlg) close(); });

  links.forEach((a) => {
    a.classList.add('peek-link');
    a.addEventListener('click', (e) => {
      if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
      e.preventDefault();
      load().then((d) => {
        const note = d.notes && d.notes[a.getAttribute('data-source-note')];
        if (!note) throw new Error('no note');
        opener = a;
        render(note, a);
        document.documentElement.classList.add('peek-open');
        if (typeof dlg.showModal === 'function') dlg.showModal(); else dlg.setAttribute('open', '');
        bodyEl.scrollTop = 0;
        dlg.querySelector('.peek__close').focus();
      }).catch(() => { location.href = a.href; });
    });
  });
}
