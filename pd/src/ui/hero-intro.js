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

    // 始まりの間に押した一回は、飛ばすための押しとして使い、図のリンクには渡さない（2026-12-17）。
    // 始まりの間は CSS で図の側を押せなくしてある。押して飛ばしたときは、離してその押しの click が済むまで
    // html.home-intro-hold で押せないままにする（タップの click は離したときの位置で行き先が決まるため。長押しでも漏らさない）。
    const RELEASE_EVENTS = ['pointerup', 'pointercancel', 'touchend', 'touchcancel'];

    function holdUntilRelease() {
        root.classList.add('home-intro-hold');
        let timer = 0;
        function release() {
            clearTimeout(timer);
            root.classList.remove('home-intro-hold');
            RELEASE_EVENTS.forEach(type => window.removeEventListener(type, onUp, true));
            window.removeEventListener('click', onClick, true);
        }
        // 離したあとの click は、同じ流れか少し後に来る。来なければ（指で動かしたときなど）少し待って外す。
        function onUp() {
            clearTimeout(timer);
            timer = setTimeout(release, 400);
        }
        function onClick() {
            setTimeout(release, 0);
        }
        RELEASE_EVENTS.forEach(type => window.addEventListener(type, onUp, { capture: true, passive: true }));
        window.addEventListener('click', onClick, { capture: true, passive: true });
    }

    function finish(event) {
        if (event && (event.type === 'pointerdown' || event.type === 'touchstart')) holdUntilRelease();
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
