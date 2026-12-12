// まとめのページのスライド（2026-12-12）。カード（.sm-slide）を一枚ずつ、画面いっぱいに出す。
// 覆いは図の「拡大する」と同じモーダル（reader-flow.css の .fig-zoom-modal・reader-peek.js の 3）を使い、
// 題の帯・×・送りのボタン（.fig-zoom）も同じ部品にそろえる。新しい見た目を作らない。
// 「スライドで見る」で始め、← → ・送りのボタンで送り、Esc か × で戻る。
// 中身は summary_markup.py が JSON から静的に組む。この script は見せ方だけを受け持つ。
(() => {
  const deck = document.querySelector('[data-sm-deck]');
  const start = document.querySelector('[data-sm-start]');
  if (!deck || !start || typeof HTMLDialogElement === 'undefined') return;
  const slides = [...deck.querySelectorAll('.sm-slide')];
  const title = document.title.split(' | ')[0].trim();
  let i = 0;

  const dlg = document.createElement('dialog');
  dlg.className = 'fig-zoom-modal sm-modal';
  dlg.setAttribute('aria-labelledby', 'sm-modal-title');
  dlg.innerHTML = '<div class="fig-zoom-modal__head"><h2 class="fig-zoom-modal__title" id="sm-modal-title"></h2>'
    + '<button type="button" class="fig-zoom-modal__x" data-sm="close" aria-label="閉じる">×</button></div>'
    + '<div class="fig-zoom-modal__body reader-article sm-modal__body"></div>'
    + '<div class="sm-modal__foot" role="group" aria-label="スライドの操作">'
    + '<button type="button" class="fig-zoom" data-sm="prev">← 前へ</button>'
    + '<span class="sm-count" aria-live="polite"></span>'
    + '<button type="button" class="fig-zoom" data-sm="next">次へ →</button></div>';
  document.body.appendChild(dlg);
  dlg.querySelector('.fig-zoom-modal__title').textContent = title;
  const body = dlg.querySelector('.sm-modal__body');
  const count = dlg.querySelector('.sm-count');
  // 開くあいだは deck をモーダルの中へ移し、閉じたら印の所へ戻す
  const home = document.createComment('sm-deck');

  const show = (n) => {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, k) => s.classList.toggle('is-current', k === i));
    count.textContent = `${i + 1} / ${slides.length}`;
    dlg.querySelector('[data-sm="prev"]').disabled = i === 0;
    dlg.querySelector('[data-sm="next"]').disabled = i === slides.length - 1;
    body.scrollTop = 0;
  };
  const open = () => {
    deck.before(home);
    body.appendChild(deck);
    document.body.classList.add('sm-on');
    show(i);
    dlg.showModal();
    dlg.querySelector('[data-sm="next"]').focus();
  };
  const restore = () => {
    document.body.classList.remove('sm-on');
    home.replaceWith(deck);
    slides.forEach((s) => s.classList.remove('is-current'));
    slides[i].scrollIntoView({ block: 'center' });
    start.focus();
  };

  start.addEventListener('click', open);
  dlg.addEventListener('close', restore);
  dlg.addEventListener('click', (e) => {
    const b = e.target.closest('button[data-sm]');
    if (!b) return;
    if (b.dataset.sm === 'prev') show(i - 1);
    if (b.dataset.sm === 'next') show(i + 1);
    if (b.dataset.sm === 'close') dlg.close();
  });
  dlg.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'PageDown') { e.preventDefault(); show(i + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); show(i - 1); }
    else if (e.key === 'Home') show(0);
    else if (e.key === 'End') show(slides.length - 1);
  });
})();
