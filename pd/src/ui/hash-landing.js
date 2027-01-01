// 章へのリンク（#inquiry など）で HOME を開いたとき、着いたあとに上の章の高さが変わっても、その章に着け直す（2026-12-31）。
// 高さが変わるのは、棚を 10 件に畳むとき（shelf-overflow.js）・図と字体が読み込まれたとき。
// 読者が自分で動かしたら、すぐにやめる。

const SETTLE_MS = 5000;
const OWN_MOVES = ['wheel', 'touchstart', 'pointerdown', 'keydown'];

export function keepHashLanding() {
    let id = '';
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = id && document.getElementById(id);
    if (!target) return;

    const observer = new ResizeObserver(() => target.scrollIntoView({ behavior: 'instant', block: 'start' }));
    const stop = () => {
        observer.disconnect();
        OWN_MOVES.forEach((type) => removeEventListener(type, stop, true));
    };
    OWN_MOVES.forEach((type) => addEventListener(type, stop, { capture: true, passive: true }));
    observer.observe(document.body);

    const settle = () => setTimeout(stop, SETTLE_MS);
    if (document.readyState === 'complete') settle();
    else addEventListener('load', settle, { once: true });
}
