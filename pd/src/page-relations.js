/* page-relations.js — ページの関連の図の入口（DESIGN-RULES §16・2026-12-26）
 *
 * ほかのページから図を小窓で開くボタンは、正本 MD に一行置くだけでよい（読むのは reader-menu.js。読み物と訳の雛形に入っている）：
 *   <a class="page-relations-btn" href="page-relations.html" data-page-relations>ページの関連性を見る</a>
 * data-page-relations="受容" のように名を書くと、その点を選んだ形で開く（名は src/content/page-relations.json の nodes の name）。
 * 図の部品（ui/page-relations.js）・見た目・JSON は、押したときに初めて読む。
 * JavaScript の無い画面と、読み込みに失敗したときは、ふつうのリンクとして図だけのページへ移る。
 * 図だけのページ（reader/page-relations.html）は、[data-page-relations-figure] に同じ部品を置く。
 */
const figure = document.querySelector('[data-page-relations-figure]');
const buttons = document.querySelectorAll('a[data-page-relations]');
const part = () => import('./ui/page-relations.js');

if (figure) part().then((m) => m.mountPage(figure)).catch((error) => console.error(error));

/* 小窓の中の「図の読み方」で写したリンク（?peek=#page-relations-reading）で来たら、図の小窓を開く */
if (buttons.length && new URLSearchParams(location.search).get('peek') === '#page-relations-reading') setTimeout(() => buttons[0].click());

buttons.forEach((a) => {
  a.setAttribute('aria-haspopup', 'dialog');
  a.addEventListener('click', (e) => {
    if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0 || typeof HTMLDialogElement === 'undefined') return;
    e.preventDefault();
    part().then((m) => m.openDialog(a, a.getAttribute('data-page-relations'))).catch((error) => { console.error(error); location.href = a.href; });
  });
});
