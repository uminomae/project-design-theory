// page-toc.js — cs・ks の読み物の右の目次（2026-12-18・DESIGN-RULES §17a）。
// 形は pd の読み物と HOME と同じ styles/toc.css（PC で本文の右に収まれば常設、狭い幅は右下のボタンと右の引き出し）。
// 色は styles/page-toc.css が暗い地の値を当てる。
// ページの側：<html data-page-toc="本文の選択子"> を付け、このファイルを読む（site-bar.js が読む）。
//   本文の中の h2 を章として並べる。行き先は h2 の id、無ければ h2 を包む id 付きの要素。
//   h2 の中の .reading-chapter-sub（副題）は、行の下に小さく出す。
//   選択子が複数の要素に当たるとき（ks の読み物は日英の本文を両方持つ）は、見えているものを使う。
const T = {
    ja: { toc: '目次', btn: '☰ このページの目次', open: '目次を開く', close: '閉じる' },
    en: { toc: 'Contents', btn: '☰ On this page', open: 'Open contents', close: 'Close' },
};

function ensureStyle(name) {
    if (document.querySelector(`link[data-page-toc-style="${name}"]`)) return;
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL(`./styles/${name}.css`, import.meta.url).href;
    link.dataset.pageTocStyle = name;
    document.head.appendChild(link);
}

function pickRoot(selector) {
    const all = [...document.querySelectorAll(selector)];
    return all.find((el) => el.offsetParent !== null || el.getClientRects().length) || all[0] || null;
}

export function mountPageToc() {
    const selector = document.documentElement.dataset.pageToc;
    if (!selector || document.getElementById('toc')) return;
    const root = pickRoot(selector);
    if (!root) return;
    const entries = [...root.querySelectorAll('h2')].map((h2) => {
        const target = h2.id ? h2 : h2.closest('[id]');
        if (!target || !root.contains(target)) return null;
        const clone = h2.cloneNode(true);
        const subEl = clone.querySelector('.reading-chapter-sub');
        const sub = subEl ? subEl.textContent.replace(/^\s*[—–-]\s*/, '').trim() : '';
        subEl?.remove();
        return { h2, target, label: clone.textContent.trim(), sub };
    }).filter(Boolean);
    if (entries.length < 2) return;

    ensureStyle('toc');
    ensureStyle('page-toc');
    const L = T[(document.documentElement.lang || 'ja').slice(0, 2) === 'en' ? 'en' : 'ja'];
    document.body.classList.add('page-toc');

    const nav = document.createElement('nav');
    nav.id = 'toc';
    nav.setAttribute('aria-label', L.toc);
    const head = document.createElement('div');
    head.className = 'toc-h';
    const title = document.createElement('span');
    title.textContent = L.toc;
    const xbtn = document.createElement('button');
    xbtn.type = 'button';
    xbtn.className = 'toc-x';
    xbtn.setAttribute('aria-label', L.close);
    xbtn.textContent = '×';
    head.append(title, xbtn);
    const ol = document.createElement('ol');
    nav.append(head, ol);

    const btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'toc-btn';
    btn.setAttribute('aria-controls', 'toc');
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-label', L.open);
    btn.textContent = L.btn;
    const bd = document.createElement('div');
    bd.id = 'toc-bd';

    const isOpen = () => document.body.classList.contains('toc-open');
    const isDrawer = () => !document.body.classList.contains('toc-fits');
    const syncVisibility = () => {
        const hidden = isDrawer() && !isOpen();
        if (hidden && nav.contains(document.activeElement)) btn.focus({ preventScroll: true });
        nav.inert = hidden;
    };
    const close = (restore = false) => {
        const wasInside = nav.contains(document.activeElement);
        document.body.classList.remove('toc-open');
        btn.setAttribute('aria-expanded', 'false');
        if (restore && wasInside) btn.focus({ preventScroll: true });
        syncVisibility();
    };
    const open = () => {
        document.body.classList.add('toc-open');
        btn.setAttribute('aria-expanded', 'true');
        syncVisibility();
        requestAnimationFrame(() => (nav.querySelector('a.active') || nav.querySelector('a'))?.focus({ preventScroll: true }));
    };

    const links = entries.map(({ h2, target, label, sub }) => {
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = `#${target.id}`;
        const main = document.createElement('span');
        main.className = 'toc-main';
        main.textContent = label;
        a.appendChild(main);
        if (sub) {
            const s = document.createElement('span');
            s.className = 'toc-sub2';
            s.textContent = sub;
            a.appendChild(s);
        }
        a.addEventListener('click', (event) => {
            event.preventDefault();
            close();
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            if (!h2.hasAttribute('tabindex')) h2.setAttribute('tabindex', '-1');
            h2.focus({ preventScroll: true });
            history.replaceState?.(null, '', `#${target.id}`);
        });
        li.appendChild(a);
        ol.appendChild(li);
        return { a, target };
    });
    document.body.append(nav, btn, bd);

    btn.addEventListener('click', () => (isOpen() ? close(true) : open()));
    bd.addEventListener('click', () => close(true));
    xbtn.addEventListener('click', () => close(true));
    document.addEventListener('keydown', (event) => {
        if (!isOpen() || !isDrawer()) return;
        if (event.key === 'Escape') {
            close(true);
            return;
        }
        if (event.key === 'Tab') {
            const items = [...nav.querySelectorAll('a[href], button')].filter((el) => el.offsetParent !== null);
            if (!items.length) return;
            const first = items[0];
            const last = items[items.length - 1];
            if (!nav.contains(document.activeElement)) {
                event.preventDefault();
                first.focus();
            } else if (event.shiftKey && document.activeElement === first) {
                event.preventDefault();
                last.focus();
            } else if (!event.shiftKey && document.activeElement === last) {
                event.preventDefault();
                first.focus();
            }
        }
    });

    // 今いる章を示す
    let ticking = false;
    const spy = () => {
        ticking = false;
        let current = null;
        let best = -Infinity;
        for (const { target } of links) {
            const top = target.getBoundingClientRect().top;
            if (top <= 140 && top > best) {
                best = top;
                current = target;
            }
        }
        for (const { a, target } of links) a.classList.toggle('active', target === current);
    };
    window.addEventListener('scroll', () => {
        if (!ticking) {
            ticking = true;
            requestAnimationFrame(spy);
        }
    }, { passive: true });

    // 本文の右に目次が収まるときだけ常設にする（右 20px ＋ 幅 206px ＋ 間 16px = 242px。toc.css の .toc-fits）
    const fit = () => {
        const r = root.getBoundingClientRect();
        const textRight = r.right - parseFloat(getComputedStyle(root).paddingRight || 0);
        document.body.classList.toggle('toc-fits', document.documentElement.clientWidth - textRight >= 242);
        if (!isDrawer() && isOpen()) close();
        syncVisibility();
    };
    window.addEventListener('resize', fit, { passive: true });
    fit();
    spy();
}
