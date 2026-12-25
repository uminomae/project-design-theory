// page-top.js — 右下の「ページの先頭へ」を置く（#222・2026-12-01）。見た目は styles/page-top.css、決まりは docs/DESIGN-RULES.md §15。
// 読み物と訳は reader-app.js が、cs・as・ks のページは各ページの <script type="module"> が読む。HOME は index.html に書いてあるので読まない。
// 行き先はページ自身の URL（章へのリンクや、開いている窓のクエリは落とし、言語だけ残す）。aria-label は <html lang> に合わせる。
import { TRANSLATIONS } from './content/site-data.mjs';

function ownUrl() {
    const lang = new URLSearchParams(location.search).get('lang');
    return location.pathname + (lang ? `?lang=${encodeURIComponent(lang)}` : '');
}

if (!document.querySelector('.page-top')) {
    const link = document.createElement('a');
    link.className = 'page-top';
    link.innerHTML = '<span class="page-top__arrow" aria-hidden="true">&#9652;</span><span class="page-top__label">top</span>';

    const update = () => {
        const lang = document.documentElement.lang.slice(0, 2);
        link.href = ownUrl();
        link.setAttribute('aria-label', (TRANSLATIONS[lang] ?? TRANSLATIONS.ja)['pageTop.aria']);
    };
    update();
    // 言語の切り替えで <html lang> が変わったら合わせる。URL は切り替えのあとで変わることがあるので、押す直前にも合わせる
    new MutationObserver(update).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    link.addEventListener('pointerdown', update);
    link.addEventListener('focus', update);
    document.body.append(link);

    // 出す位置は HOME（app/events.js の handleScroll）と同じ
    const onScroll = () => document.body.classList.toggle('is-scrolled', window.scrollY > window.innerHeight * 0.15);
    onScroll();
    window.addEventListener('scroll', onScroll, { passive: true });
    window.addEventListener('resize', onScroll, { passive: true });
}
