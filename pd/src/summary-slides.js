// まとめのページのスライド（2026-12-12）。カード（.sm-slide）を一枚ずつ画面いっぱいに出す。
// 「スライドで見る」で始め、← → ・スペース・左右のボタン・画面の左右のタップで送り、Esc か「閉じる」で戻る。
// 中身は summary_markup.py が JSON から静的に組む。この script は見せ方だけを受け持つ。
(() => {
  const deck = document.querySelector('[data-sm-deck]');
  const start = document.querySelector('[data-sm-start]');
  if (!deck || !start) return;
  const slides = [...deck.querySelectorAll('.sm-slide')];
  let i = 0;
  let back = null;
  // 本文の枠（transform・filter を持つ祖先）の中では position: fixed が画面に張れないので、開くあいだは body の直下へ移す
  const home = document.createComment('sm-deck');

  const nav = document.createElement('div');
  nav.className = 'sm-nav';
  nav.setAttribute('role', 'group');
  nav.setAttribute('aria-label', 'スライドの操作');
  nav.innerHTML = '<button type="button" data-sm="prev" aria-label="前へ">←</button>'
    + '<span class="sm-count" aria-live="polite"></span>'
    + '<button type="button" data-sm="next" aria-label="次へ">→</button>'
    + '<button type="button" data-sm="close">閉じる</button>';
  document.body.appendChild(nav);
  const count = nav.querySelector('.sm-count');

  const show = (n) => {
    i = Math.max(0, Math.min(slides.length - 1, n));
    slides.forEach((s, k) => s.classList.toggle('is-current', k === i));
    count.textContent = `${i + 1} / ${slides.length}`;
  };
  const open = () => {
    back = document.activeElement;
    deck.before(home);
    document.body.insertBefore(deck, nav);
    document.body.classList.add('sm-on');
    show(i);
    nav.querySelector('[data-sm="next"]').focus();
  };
  const close = () => {
    document.body.classList.remove('sm-on');
    home.replaceWith(deck);
    slides.forEach((s) => s.classList.remove('is-current'));
    slides[i].scrollIntoView({ block: 'center' });
    if (back) back.focus();
  };

  start.addEventListener('click', open);
  nav.addEventListener('click', (e) => {
    const b = e.target.closest('button');
    if (!b) return;
    if (b.dataset.sm === 'prev') show(i - 1);
    if (b.dataset.sm === 'next') show(i + 1);
    if (b.dataset.sm === 'close') close();
  });
  document.addEventListener('keydown', (e) => {
    if (!document.body.classList.contains('sm-on')) return;
    if (e.key === 'ArrowRight' || e.key === ' ' || e.key === 'PageDown') { e.preventDefault(); show(i + 1); }
    else if (e.key === 'ArrowLeft' || e.key === 'PageUp') { e.preventDefault(); show(i - 1); }
    else if (e.key === 'Home') show(0);
    else if (e.key === 'End') show(slides.length - 1);
    else if (e.key === 'Escape') close();
  });
  // 背景（カードの外）の左右をタップして送る。カードの中のリンクと畳みは、ふつうに使える
  deck.addEventListener('click', (e) => {
    if (!document.body.classList.contains('sm-on') || e.target !== deck) return;
    show(i + (e.clientX < window.innerWidth / 2 ? -1 : 1));
  });
})();
