// reader-menu.js — 読み物・訳の雛形が読む入口。頭の部品は site-bar.js が置く（2026-12-18 に HOME と同じ形へ移した）。
// 雛形の .top-bar・[data-menu-toggle]・#site-menu・.lang-toggle を、site-bar.js が整えて使う。
import './site-bar.js';
// 出所の小窓（data-source-note のリンクがあるページだけで働く・DESIGN-RULES §16・2026-12-21）
import './source-note.js';
// ページの関連の図（data-page-relations のカードか、図だけのページだけで働く・DESIGN-RULES §16・2026-12-26）
import './page-relations.js';
// リンクカードの隅の「概要」のボタン（カードのあるページだけ読み込む・DESIGN-RULES §16・2026-12-22・#253）
if (document.querySelector('a.reader-linkcard')) {
    import('./ui/page-summary.js').then((m) => m.mountLinkcardSummaries()).catch((error) => console.error(error));
}
