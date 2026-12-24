/* home-toc.js — HOME の目次（先頭と狭い画面は右下ボタン、広い画面ではスクロール後に右へ常設）
   見た目は styles/toc.css（読み物と共用）。項目は #main-content の各節の h2 から作り、
   data-i18n-key を写して JA/EN の切り替えに付いていく（2026-11-08）。 */

export function createHomeToc({ root = document } = {}) {
    const sections = [...root.querySelectorAll('#main-content > section.content-section[id]')]
        .filter((sec) => sec.querySelector('h2'));
    if (!sections.length) return;

    document.body.classList.add('home-toc');

    const nav = document.createElement('nav');
    nav.id = 'toc';
    nav.setAttribute('aria-label', '目次');
    nav.dataset.i18nAriaLabelKey = 'toc.title';

    const head = document.createElement('div');
    head.className = 'toc-h';
    const title = document.createElement('span');
    title.textContent = '目次';
    title.dataset.i18nKey = 'toc.title';
    const xbtn = document.createElement('button');
    xbtn.type = 'button';
    xbtn.className = 'toc-x';
    xbtn.setAttribute('aria-label', '閉じる');
    xbtn.dataset.i18nAriaLabelKey = 'toc.close';
    xbtn.textContent = '×';
    head.append(title, xbtn);
    nav.appendChild(head);

    const ol = document.createElement('ol');
    nav.appendChild(ol);

    let btn = null;
    const isDrawer = () => !document.body.matches('.toc-fits.is-scrolled');
    const syncVisibility = () => {
        const hidden = isDrawer() && !document.body.classList.contains('toc-open');
        if (hidden && nav.contains(document.activeElement)) btn?.focus({ preventScroll: true });
        nav.inert = hidden;
    };
    /* 閉じる。目次の中にフォーカスがあったときは「目次」ボタンへ戻す（restore）。
       項目へ跳んだときは、行き先の見出しへ移す（下の click） */
    const close = (restore = false) => {
        const wasInside = nav.contains(document.activeElement);
        document.body.classList.remove('toc-open');
        btn?.setAttribute('aria-expanded', 'false');
        if (restore && wasInside && btn) btn.focus({ preventScroll: true });
        syncVisibility();
    };
    const links = sections.map((sec) => {
        const h2 = sec.querySelector('h2');
        const li = document.createElement('li');
        const a = document.createElement('a');
        a.href = `#${sec.id}`;
        a.dataset.target = sec.id;
        const label = document.createElement('span');
        label.className = 'toc-main';
        label.textContent = h2.textContent.trim();
        if (h2.dataset.i18nKey) label.dataset.i18nKey = h2.dataset.i18nKey;
        a.appendChild(label);
        a.addEventListener('click', (event) => {
            event.preventDefault();
            close();
            sec.scrollIntoView({ behavior: 'smooth', block: 'start' });
            /* キーボードで跳んだ人が続きを読めるよう、フォーカスを行き先の章題へ移す */
            if (!h2.hasAttribute('tabindex')) h2.setAttribute('tabindex', '-1');
            h2.focus({ preventScroll: true });
            history.replaceState?.(null, '', `#${sec.id}`);
        });
        li.appendChild(a);
        ol.appendChild(li);
        return a;
    });
    document.body.appendChild(nav);

    btn = document.createElement('button');
    btn.type = 'button';
    btn.id = 'toc-btn';
    btn.setAttribute('aria-controls', 'toc');
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-label', '目次を開く');
    btn.dataset.i18nAriaLabelKey = 'toc.open';
    btn.textContent = '☰ このページの目次';
    btn.dataset.i18nKey = 'toc.button';
    const bd = document.createElement('div');
    bd.id = 'toc-bd';
    document.body.append(btn, bd);

    /* 開く。引き出しのときは、フォーカスを目次の中（今いる章の行、無ければ最初の行）へ移す。
       開いているあいだは、目次が Menu・JA/EN より前に出る（toc.css の z-index・2026-12-04） */
    const open = () => {
        document.body.classList.add('toc-open');
        /* 閉じたときにフォーカスを戻すボタンを、図の上でも隠したままにしない */
        document.body.classList.remove('toc-btn-yield');
        btn.setAttribute('aria-expanded', 'true');
        syncVisibility();
        requestAnimationFrame(() => {
            const first = nav.querySelector('a.active') || nav.querySelector('a');
            first?.focus({ preventScroll: true });
        });
    };
    btn.addEventListener('click', () => {
        if (document.body.classList.contains('toc-open')) close(true);
        else open();
    });
    bd.addEventListener('click', () => close(true));
    xbtn.addEventListener('click', () => close(true));
    document.addEventListener('keydown', (event) => {
        if (!document.body.classList.contains('toc-open') || !isDrawer()) return;
        if (event.key === 'Escape') {
            close(true);
            return;
        }
        /* 開いているあいだは、Tab を目次の中で回す（背景の本文へ抜けない） */
        if (event.key === 'Tab') {
            const items = [...nav.querySelectorAll('a[href], button')].filter((el) => el.offsetParent !== null);
            if (!items.length) return;
            const firstItem = items[0];
            const lastItem = items[items.length - 1];
            if (!nav.contains(document.activeElement)) {
                event.preventDefault();
                firstItem.focus();
            } else if (event.shiftKey && document.activeElement === firstItem) {
                event.preventDefault();
                lastItem.focus();
            } else if (!event.shiftKey && document.activeElement === lastItem) {
                event.preventDefault();
                firstItem.focus();
            }
        }
    });

    /* 流れの図（figure.pd-flow の三枚）の上に右下の「目次」ボタンが来ている間は、ボタンを隠す。
       スマートフォンでは、ボタンが図の右下（外部・環境の列とリンク）を隠すため。図を送り過ぎれば戻る。
       ボタンにフォーカスがあるときと、目次を開いているときは隠さない（toc.css の .toc-btn-yield・2026-12-22） */
    const flows = [...root.querySelectorAll('figure.pd-flow [data-design-flow]')];
    const yieldToFlow = () => {
        let over = false;
        if (flows.length && document.activeElement !== btn && !document.body.classList.contains('toc-open')) {
            const b = btn.getBoundingClientRect();
            over = b.width > 0 && flows.some((flow) => {
                const f = flow.getBoundingClientRect();
                return f.left < b.right && f.right > b.left && f.top < b.bottom && f.bottom > b.top;
            });
        }
        document.body.classList.toggle('toc-btn-yield', over);
    };

    /* スクロール位置に応じて現在地をハイライト */
    let ticking = false;
    function spy() {
        ticking = false;
        if (!isDrawer() && document.body.classList.contains('toc-open')) close();
        syncVisibility();
        yieldToFlow();
        let current = null;
        let best = -Infinity;
        for (const sec of sections) {
            const top = sec.getBoundingClientRect().top;
            if (top <= 140 && top > best) {
                best = top;
                current = sec.id;
            }
        }
        for (const link of links) link.classList.toggle('active', link.dataset.target === current);
    }
    window.addEventListener('scroll', () => {
        if (!ticking) {
            ticking = true;
            requestAnimationFrame(spy);
        }
    }, { passive: true });
    spy();

    /* 本文の右に目次が収まるときだけ常設にする（toc.css の .toc-fits・右へ 2026-11-26）。
       右 20px ＋ 幅 206px ＋ 間 16px = 242px */
    const content = root.querySelector('#main-content');
    const fit = () => {
        if (!content) return;
        /* .container は左右に padding を持つので、文字の終わる位置で測る */
        const textRight = content.getBoundingClientRect().right - parseFloat(getComputedStyle(content).paddingRight || 0);
        document.body.classList.toggle('toc-fits', document.documentElement.clientWidth - textRight >= 242);
        if (!isDrawer() && document.body.classList.contains('toc-open')) close();
        syncVisibility();
        yieldToFlow();
    };
    window.addEventListener('resize', fit, { passive: true });
    fit();
}
