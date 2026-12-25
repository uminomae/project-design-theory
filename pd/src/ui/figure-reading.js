/* 図の読み方の小窓（HOME・2026-12-25）。図の題の隣の i（button[data-figure-reading="<dialog の id>"]）を押すと、
   その <dialog class="fig-reading"> を開く。中身は HTML に書き、言語の切り替えは data-i18n-key に任せる。
   閉じる：×・Esc・小窓の外。閉じると、押した i にフォーカスが戻る（dialog の働き）。
   読み物のページの i（a.info-i と reader-peek.js）と役は同じ。HOME は reader-flow.css と reader-peek.js を読まないので、別に置く。 */
export function bindFigureReadings(root = document) {
    for (const button of root.querySelectorAll('[data-figure-reading]')) {
        const dialog = document.getElementById(button.dataset.figureReading);
        if (!dialog || typeof dialog.showModal !== 'function') continue;
        button.addEventListener('click', () => dialog.showModal());
        dialog.addEventListener('click', (event) => {
            const target = event.target;
            if (target === dialog || (target instanceof Element && target.closest('.modal__close'))) dialog.close();
        });
    }
}
