/* page-relations.js — ページの関連の図の入口（DESIGN-RULES §16・2026-12-26）
 *
 * ほかのページから図を小窓で開くには、正本 MD のリンクカードに data-page-relations を付ける：
 *   <a class="reader-linkcard glow-link" href="page-relations.html" data-page-relations>…</a>
 * カードの右上の「概要」（ui/page-summary.js が置く）を押すと、字の概要の代わりに、図の小窓が開く。カードそのものは、図だけのページへ移る。
 * data-page-relations="受容" のように名を書くと、その点を選んだ形で開く（名は src/content/page-relations.json の nodes の name）。
 * 図の部品（ui/page-relations.js）・見た目・JSON は、押したときに初めて読む。
 * JavaScript の無い画面と、読み込みに失敗したときは、ふつうのリンクとして図だけのページへ移る。
 * 図だけのページ（reader/page-relations.html）は、[data-page-relations-figure] に同じ部品を置く。
 */
const figure = document.querySelector('[data-page-relations-figure]');
const card = document.querySelector('a[data-page-relations]');
const part = () => import('./ui/page-relations.js');

/** 図の小窓を開く。a はカード、opener は押したボタン（閉じたら戻る所） */
export function openRelations(a, opener) {
  return part().then((m) => m.openDialog(opener, a.getAttribute('data-page-relations'))).catch((error) => { console.error(error); location.href = a.href; });
}

if (figure) part().then((m) => m.mountPage(figure)).catch((error) => console.error(error));

/* 小窓の中の「図の読み方」で写したリンク（?peek=#page-relations-reading）で来たら、図の小窓を開く */
if (card && typeof HTMLDialogElement !== 'undefined' && new URLSearchParams(location.search).get('peek') === '#page-relations-reading') openRelations(card, card);
