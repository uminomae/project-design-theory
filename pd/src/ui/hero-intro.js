// HOME の頭の始まり（大きい題 → 図）。動きは home-gallery.css のアニメで組み、ここでは終わりを知らせて印を外す。
// html.home-intro は <head> のスクリプトが付ける。図が出始めたら 'home-intro-reveal' を送り、図の自動送りを数え始めさせる。
// scroll・キー・タップで飛ばす（2026-12-16）。
const SKIP_EVENTS = ['scroll', 'wheel', 'touchstart', 'pointerdown', 'keydown'];

export function runHeroIntro() {
    const root = document.documentElement;
    const gallery = document.querySelector('[data-hero-gallery]');
    const notice = document.querySelector('#hero .hero-notice');
    if (!root.classList.contains('home-intro') || !gallery) {
        root.classList.remove('home-intro');
        return;
    }

    let revealed = false;
    let fallback = 0;

    function reveal() {
        if (revealed) return;
        revealed = true;
        document.dispatchEvent(new Event('home-intro-reveal'));
    }

    // 始まりの間に押した一回は、飛ばすための押しとして使い、下の図のリンク（まだ見えていない）には渡さない（2026-12-17）。
    function swallowClick(event) {
        event.preventDefault();
        event.stopPropagation();
    }

    function finish(event) {
        if (event && (event.type === 'pointerdown' || event.type === 'touchstart')) {
            window.addEventListener('click', swallowClick, { capture: true, once: true });
            setTimeout(() => window.removeEventListener('click', swallowClick, true), 800);
        }
        reveal();
        clearTimeout(fallback);
        root.classList.remove('home-intro');
        SKIP_EVENTS.forEach(type => window.removeEventListener(type, finish, true));
        gallery.removeEventListener('animationstart', onStart);
        notice?.removeEventListener('animationend', onEnd);
    }

    function onStart(event) {
        if (event.target === gallery) reveal();
    }

    function onEnd(event) {
        if (event.target === notice) finish();
    }

    gallery.addEventListener('animationstart', onStart);
    notice?.addEventListener('animationend', onEnd);
    SKIP_EVENTS.forEach(type => window.addEventListener(type, finish, { capture: true, passive: true }));
    // アニメが走らない環境（背面のタブなど）でも、印を残さない。
    fallback = setTimeout(() => finish(), 8000);
}
