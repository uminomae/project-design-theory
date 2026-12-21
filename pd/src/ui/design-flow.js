// デザインフローの図を、JSON（../content/design-flow.json）から SVG に描く。
// どのページからも同じ書き方で呼ぶ：
//   <div class="design-flow" data-design-flow></div>
//   <script type="module" src="(サイトの根からの道)/src/ui/design-flow.js"></script>
// リンク先（JSON の href）はサイトの根からの道で、このファイルの置き場から根を求めて解く。
// 言語は <html lang> に従い、lang が変わったら描き直す。en の無い所は ja を使う。
// 色は CSS 変数で上書きできる：--df-be（Being・箱と円）・--df-do（Doing・矢印）・--df-ln（リンク）。
// 図のリンクは、押すとまずモーダルで受け、行き先のページの概要（../content/page-summaries.json）を見せてから開く。 図そのものを見せるページ（FIGURE_PAGES）は、概要の代わりに図を出す。
// どのページも、モーダルから呼ばれたときに出すのは概要（作り方と決まりは pd/scripts/build-page-summaries.py）。
// 概要に画像（image・alt）があれば、題のすぐ下に小窓の幅で出す（行き先の og:image か頭の図。2026-12-10）。図を見せるページには出さない。
// 修飾キー付きのクリック（新しいタブなど）は、そのままページへ行く。
// 静的な写し：検索エンジンと AI が読めるように、置き場には日本語の図を先に入れておく（容器に data-design-flow-rendered="ja"）。
// 作るのは pd/scripts/build-design-flow-static.mjs で、JSON を直したら回す（食い違うと check.sh が止める）。
// この JS は、言語が違うときと、小窓に写されて id が外れたとき（矢印の印が引けない）だけ描き直す。
// 図は二枚（2026-12-09）：data-design-flow（値なし）はプロジェクトデザインのフロー（design-flow.json）、
// data-design-flow="naive" は同じ骨格に pjdhiro の見方を置いた素朴体験の図（design-flow-naive.json）。
// JSON の文字に q（pjdhiro の言葉）があれば、小窓では概要の前にその言葉を札（ql）付きで出す。行き先の # より前で概要を引く。
// 「拡大する」ボタン：容器のすぐ前に一つだけ JS で置く（容器の中は描き直しで消えるため。JS の無い画面には出さない）。
// 押すとウィンドウいっぱいのモーダルで図を開き、その中でも図のリンク（概要のモーダル）が効く（2026-12-09）。
// モーダルの図の大きさ：広い画面は全体が一画面に入る大きさ、狭い縦向きは高さいっぱいで横に送る。
// 低い横向き（スマートフォンを横にしたとき）は幅いっぱいで縦に送る。高さに合わせると字が 4px ほどになり読めないため（2026-12-22）。

const DATA_URLS = {
    '': new URL('../content/design-flow.json', import.meta.url),
    naive: new URL('../content/design-flow-naive.json', import.meta.url),
};
const SUMMARY_URL = new URL('../content/page-summaries.json', import.meta.url);
const SITE_ROOT = new URL('../../', import.meta.url);
const BE = 'var(--df-be, #2563b8)';
const DO = 'var(--df-do, #c8402a)';
const LN = 'var(--df-ln, #1f7a4d)';
// 前景と下地（2026-12-13）：JSON に focus があれば（素朴体験の図）、骨格を focus.base（形・矢印）・focus.baseText（リンクでない文字）の淡さにし、
// リンクの札を前景の色（--df-fg。既定はサイトの --gold）と太字で、地の色の縁取り（--df-halo）を付けて上に描く。focus の無い図は今までどおり。
const FG = 'var(--df-fg, var(--gold, #8a7040))';
const HALO = 'var(--df-halo, #fff)';

const dataPromises = {};
let summaryPromise = null;
let instance = 0;
const bound = new WeakSet();

export function loadDesignFlow(name = '') {
    const url = DATA_URLS[name] || DATA_URLS[''];
    if (!dataPromises[name]) {
        dataPromises[name] = fetch(url).then((response) => {
            if (!response.ok) throw new Error(`${url.pathname}: ${response.status}`);
            return response.json();
        });
    }
    return dataPromises[name];
}

function flowName(container) {
    const name = container.dataset.designFlow || '';
    return DATA_URLS[name] ? name : '';
}

function esc(value) {
    return String(value)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
}

function pick(item, lang) {
    return (lang === 'en' && item.en) || item.ja || '';
}

const SHAPE_STYLE = {
    frame: `fill="${BE}" fill-opacity=".05" stroke="${BE}" stroke-opacity=".85" stroke-width="1.5"`,
    box: `fill="${BE}" fill-opacity=".08" stroke="${BE}" stroke-opacity=".85" stroke-width="1.5"`,
    class: `fill="none" stroke="${BE}" stroke-opacity=".85" stroke-width="1.5"`,
    circle: `fill="${BE}" fill-opacity=".1" stroke="${BE}" stroke-opacity=".85" stroke-width="1.5"`,
    legend: `fill="${BE}" fill-opacity=".15" stroke="${BE}" stroke-width="1.5"`,
};

function shapeSvg(shape) {
    const dash = shape.dash ? ` stroke-dasharray="${esc(shape.dash)}"` : '';
    if (shape.t === 'circle') {
        return `<circle cx="${shape.cx}" cy="${shape.cy}" r="${shape.r}" ${SHAPE_STYLE.circle}${dash}/>`;
    }
    const style = SHAPE_STYLE[shape.role] || SHAPE_STYLE.box;
    return `<rect x="${shape.x}" y="${shape.y}" width="${shape.w}" height="${shape.h}" rx="${shape.rx || 0}" ${style}${dash}/>`;
}

function textSvg(item, lang, focus) {
    const en = lang === 'en';
    // 凡例の見本（role sample）も、リンクと同じ前景の色にする
    const fg = focus && (item.href || item.role === 'sample');
    const opacity = item.href || fg ? null
        : focus ? Math.min(item.o != null ? item.o : 1, focus.baseText)
        : item.o;
    const size = (en && item.sEn) || item.s || 11;
    const x = (en && item.xEn != null) ? item.xEn : item.x;
    const attrs = [
        `x="${x}"`,
        `y="${item.y}"`,
        `font-size="${size}"`,
        item.w || fg ? `font-weight="${item.w || 600}"` : '',
        item.a ? `text-anchor="${item.a}"` : '',
        opacity != null ? `opacity="${opacity}"` : '',
        fg ? `fill="${FG}" stroke="${HALO}" stroke-width="3" stroke-linejoin="round" paint-order="stroke"`
            : item.href || item.role === 'sample' ? `fill="${LN}"` : 'fill="currentColor"',
    ].filter(Boolean).join(' ');
    // 欄の <br> で行を分ける（長いラベルを骨格を変えずに収める。2026-12-10）
    const lines = pick(item, lang).split('<br>');
    const body = lines.length < 2 ? esc(lines[0])
        : lines.map((line, i) => `<tspan x="${x}"${i ? ` dy="${size * 1.25}"` : ''}>${esc(line)}</tspan>`).join('');
    const text = `<text ${attrs}>${body}</text>`;
    if (!item.href) return text;
    const href = new URL(item.href, SITE_ROOT).href;
    const quote = item.q ? ` data-df-q="${esc(item.q)}" data-df-ql="${esc(item.ql || '')}"` : '';
    return `<a class="df-link" href="${esc(href)}" data-df-key="${esc(item.href.split('#')[0])}"${quote}>${text}</a>`;
}

export function renderDesignFlow(container, data, lang = document.documentElement.lang || 'ja') {
    const id = `df${++instance}`;
    const [vx, vy, vw, vh] = data.viewBox;
    const title = pick(data.title, lang);
    const desc = pick(data.desc, lang);
    const arrows = data.arrows.map((arrow) =>
        `<path d="${esc(arrow.d)}" fill="none" stroke="${DO}" stroke-width="${arrow.w || 1.5}" marker-end="url(#${id}-ah)"/>`
    ).join('');
    const svg = `<svg class="df-svg" viewBox="${vx} ${vy} ${vw} ${vh}" role="img" aria-labelledby="${id}-t ${id}-d" style="display:block;width:100%;min-width:${data.minWidth || 600}px;height:auto">`
        + `<title id="${id}-t">${esc(title)}</title><desc id="${id}-d">${esc(desc)}</desc>`
        + `<style>.df-link:hover text,.df-link:focus text{text-decoration:underline}.df-link:focus{outline:none}.df-link:focus-visible text{text-decoration:underline;text-decoration-thickness:2px}</style>`
        + `<defs><marker id="${id}-ah" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0L10,5L0,10z" fill="${DO}"/></marker></defs>`
        + (data.focus
            ? `<g opacity="${data.focus.base}">${data.shapes.map(shapeSvg).join('')}${arrows}</g>`
                + data.texts.filter((item) => !item.href).map((item) => textSvg(item, lang, data.focus)).join('')
                + data.texts.filter((item) => item.href).map((item) => textSvg(item, lang, data.focus)).join('')
            : data.shapes.map(shapeSvg).join('')
                + arrows
                + data.texts.map((item) => textSvg(item, lang)).join(''))
        + '</svg>';
    container.innerHTML = `<div class="df-scroll" style="overflow-x:auto;max-width:100%;-webkit-overflow-scrolling:touch">${svg}</div>`;
    container.dataset.designFlowRendered = lang;
}

export function loadPageSummaries() {
    if (!summaryPromise) {
        summaryPromise = fetch(SUMMARY_URL).then((response) => {
            if (!response.ok) throw new Error(`page-summaries.json: ${response.status}`);
            return response.json();
        });
    }
    return summaryPromise;
}

// 小窓に概要でなく図そのものを出すページ（pjdhiro 2026-12-09）。図のスクリプトと CSS をその場で読み込み、下の「ページを開く」から本体へ行く。
const FIGURE_PAGES = {
    'reader/self-stage-circle.html': {
        script: 'src/self-stage-circle.js',
        css: 'src/styles/self-stage-circle.css',
        html: '<div class="ssc" data-self-stage-circle></div>',
        init: 'pdSelfStageCircleInit',
    },
};

function loadFigureAssets(fig) {
    const cssHref = new URL(fig.css, SITE_ROOT).href;
    if (![...document.querySelectorAll('link[rel="stylesheet"]')].some((l) => l.href === cssHref)) {
        const link = document.createElement('link');
        link.rel = 'stylesheet';
        link.href = cssHref;
        document.head.append(link);
    }
    if (typeof window[fig.init] === 'function') {
        window[fig.init]();
        return;
    }
    const src = new URL(fig.script, SITE_ROOT).href;
    if ([...document.scripts].some((s) => s.src === src)) return;
    const script = document.createElement('script');
    script.src = src;
    document.head.append(script);
}

const UI = {
    ja: { open: 'ページを開く', close: '閉じる', none: '概要はまだありません。', note: '', zoom: '拡大する', who: 'pjdhiro の' },
    en: { open: 'Open the page', close: 'Close', none: 'No summary yet.', note: 'The words and the summary are in Japanese.', zoom: 'Enlarge', who: "pjdhiro's " },
};

const MODAL_CSS = `
.df-modal{position:fixed;inset:0;margin:auto;height:fit-content;max-height:86vh;overflow:auto;max-width:min(36rem,92vw);border:1px solid #cbd5e1;border-radius:12px;padding:1.4rem 1.5rem 1.2rem;color:#0f172a;background:#fff;font:inherit;line-height:1.8}
.df-modal--figure{max-width:min(60rem,96vw)}
.df-modal::backdrop{background:rgba(15,23,42,.45)}
.df-modal__title{font-size:1.15rem;font-weight:700;margin:0 2.2rem .6rem 0;line-height:1.5;color:#0f172a;text-shadow:none}
.df-modal__block{margin:0 0 .7rem;font-size:.95rem}
.df-modal__img{display:block;width:100%;height:auto;max-height:40vh;object-fit:contain;margin:0 0 .9rem;border:1px solid #e2e8f0;border-radius:8px;background:#f8fafc}
.df-modal__label{display:block;font-size:.75rem;font-weight:700;color:#475569;letter-spacing:.06em}
.df-modal__quote{margin:0 0 1rem;padding:.7rem .9rem;border-left:4px solid #1f7a4d;background:#f1f7f3;font-size:.95rem}
.df-modal__note{font-size:.8rem;color:#475569;margin:0 0 .6rem}
.df-modal__actions{display:flex;justify-content:flex-end;margin-top:.8rem}
.df-modal__go{display:inline-block;padding:.5rem 1rem;border-radius:999px;background:#1f7a4d;color:#fff;text-decoration:none;font-weight:600}
.df-modal__go:focus-visible{outline:3px solid #2563b8;outline-offset:2px}
.df-modal__x{position:absolute;top:.6rem;right:.6rem;width:2.4rem;height:2.4rem;border:0;border-radius:50%;background:transparent;font-size:1.4rem;line-height:1;cursor:pointer;color:#334155}
.df-modal__x:hover,.df-modal__x:focus-visible{background:#f1f5f9}
.df-zoom{display:block;margin:0 0 .5rem auto;min-height:44px;padding:0 1.1rem;border:1px solid #cbd5e1;border-radius:999px;background:#fff;color:#1e293b;font:inherit;font-size:.9rem;cursor:pointer}
.df-zoom:hover{background:#f1f5f9}
.df-zoom:focus-visible{outline:3px solid #2563b8;outline-offset:2px}
.df-zoom-modal{position:fixed;inset:0;width:100vw;height:100vh;height:100dvh;max-width:none;max-height:none;margin:0;border:0;padding:0;color:#0f172a;background:#fff;font:inherit;overflow:hidden}
.df-zoom-modal[open]{display:flex;flex-direction:column}
.df-zoom-modal::backdrop{background:rgba(15,23,42,.45)}
.df-zoom-modal__head{display:flex;align-items:center;gap:.5rem;padding:.4rem .6rem .4rem 1rem;border-bottom:1px solid #e2e8f0;flex:none}
.df-zoom-modal__title{flex:1;min-width:0;margin:0;font-size:1rem;font-weight:700;line-height:1.5;color:#0f172a;text-shadow:none}
.df-zoom-modal .df-modal__x{position:static;flex:none}
.df-zoom-modal__body{flex:1;min-height:0;overflow:auto;padding:.6rem}
.df-zoom-modal__body .df-svg{width:min(100%,calc((100dvh - 5rem) * var(--df-ar, 1.24)))!important;margin:0 auto}
@media (max-width:700px){.df-zoom-modal__body .df-svg{width:max(600px,calc((100dvh - 5rem) * var(--df-ar, 1.24)))!important}}
@media (orientation:landscape) and (max-height:500px){.df-zoom-modal__body .df-svg{width:100%!important}}
`;

let modal = null;

let styled = false;

function ensureStyle() {
    if (styled) return;
    styled = true;
    const style = document.createElement('style');
    style.textContent = MODAL_CSS;
    document.head.append(style);
}

function ensureModal() {
    if (modal) return modal;
    ensureStyle();
    modal = document.createElement('dialog');
    modal.className = 'df-modal';
    modal.setAttribute('aria-labelledby', 'df-modal-title');
    modal.innerHTML = '<button type="button" class="df-modal__x" data-df-close>×</button>'
        + '<h2 class="df-modal__title" id="df-modal-title"></h2><div class="df-modal__body"></div>'
        + '<div class="df-modal__actions"><a class="df-modal__go"></a></div>';
    modal.addEventListener('click', (event) => {
        if (event.target === modal || event.target.closest('[data-df-close]')) modal.close();
    });
    document.body.append(modal);
    return modal;
}

async function openSummary(link) {
    const lang = currentLang();
    const ui = UI[lang];
    const dialog = ensureModal();
    const key = link.dataset.dfKey;
    let page = null;
    try {
        page = (await loadPageSummaries()).pages[key] || null;
    } catch (error) {
        console.error(error);
    }
    const title = page?.title || link.textContent.replace(/↗$/, '');
    dialog.querySelector('.df-modal__title').textContent = title;
    const body = dialog.querySelector('.df-modal__body');
    body.replaceChildren();
    if (lang === 'en' && ui.note) {
        const note = document.createElement('p');
        note.className = 'df-modal__note';
        note.textContent = ui.note;
        body.append(note);
    }
    const figure = FIGURE_PAGES[key];
    dialog.classList.toggle('df-modal--figure', Boolean(figure));
    let blocks = figure ? [] : page?.overview?.length ? page.overview : [{ text: ui.none }];
    if (!figure && page?.image) {
        const img = document.createElement('img');
        img.className = 'df-modal__img';
        img.src = new URL(page.image, SITE_ROOT).href;
        img.alt = page.alt || title;
        if (page.w && page.h) {
            img.width = page.w;
            img.height = page.h;
        }
        img.loading = 'lazy';
        img.decoding = 'async';
        body.prepend(img);
    }
    if (link.closest('[data-design-flow="naive"]')) {
        // 素朴体験の図：言葉と、問い・今の答えの最初の一文だけにして、小窓を短く保つ（2026-12-10）
        blocks = blocks
            .filter((block) => ['問い', '今の答え'].includes(block.label))
            .map((block) => ({ ...block, text: firstSentence(block.text) }));
    }
    if (link.dataset.dfQ) {
        const quote = document.createElement('blockquote');
        quote.className = 'df-modal__quote';
        const label = document.createElement('span');
        label.className = 'df-modal__label';
        label.textContent = ui.who + (link.dataset.dfQl || '');
        quote.append(label, document.createTextNode(link.dataset.dfQ));
        body.append(quote);
    }
    if (figure) {
        const holder = document.createElement('div');
        holder.innerHTML = figure.html;
        body.append(holder);
    }
    for (const block of blocks) {
        const p = document.createElement('p');
        p.className = 'df-modal__block';
        if (block.label) {
            const label = document.createElement('span');
            label.className = 'df-modal__label';
            label.textContent = block.label;
            p.append(label);
        }
        p.append(document.createTextNode(block.text));
        body.append(p);
    }
    const go = dialog.querySelector('.df-modal__go');
    go.href = link.getAttribute('href');
    go.textContent = `${ui.open} →`;
    const close = dialog.querySelector('.df-modal__x');
    close.setAttribute('aria-label', ui.close);
    dialog.addEventListener('close', () => link.focus(), { once: true });
    dialog.showModal();
    if (figure) loadFigureAssets(figure);
    /* 「ページを開く」へフォーカスを移しても、小窓は頭（題と画像）から見せる（2026-12-10） */
    go.focus({ preventScroll: true });
    dialog.scrollTop = 0;
}

let zoomModal = null;

function ensureZoomModal() {
    if (zoomModal) return zoomModal;
    ensureModal();
    zoomModal = document.createElement('dialog');
    zoomModal.className = 'df-zoom-modal';
    zoomModal.setAttribute('aria-labelledby', 'df-zoom-title');
    zoomModal.innerHTML = '<div class="df-zoom-modal__head"><h2 class="df-zoom-modal__title" id="df-zoom-title"></h2>'
        + '<button type="button" class="df-modal__x" data-df-close>×</button></div>'
        + '<div class="df-zoom-modal__body"></div>';
    zoomModal.addEventListener('click', (event) => {
        if (event.target.closest('[data-df-close]')) zoomModal.close();
    });
    document.body.append(zoomModal);
    return zoomModal;
}

function firstSentence(text) {
    const end = text.indexOf('。');
    return end < 0 ? text : text.slice(0, end + 1);
}

async function openZoom(button) {
    const name = button.dataset.dfName || '';
    const data = await loadDesignFlow(name);
    const lang = currentLang();
    const dialog = ensureZoomModal();
    dialog.querySelector('.df-zoom-modal__title').textContent = pick(data.title, lang);
    dialog.querySelector('.df-modal__x').setAttribute('aria-label', UI[lang].close);
    const body = dialog.querySelector('.df-zoom-modal__body');
    const [, , vw, vh] = data.viewBox;
    body.style.setProperty('--df-ar', String(vw / vh));
    const old = body.querySelector('[data-design-flow]');
    if (old && (old.dataset.designFlow || '') !== name) old.remove();
    if (!body.querySelector('[data-design-flow]')) {
        const holder = document.createElement('div');
        holder.setAttribute('data-design-flow', name);
        holder.setAttribute('data-df-zoomed', '');
        body.append(holder);
    }
    const holder = body.querySelector('[data-design-flow]');
    if (!bound.has(holder)) {
        bound.add(holder);
        holder.addEventListener('click', onFlowClick);
    }
    if (holder.dataset.designFlowRendered !== lang) renderDesignFlow(holder, data, lang);
    dialog.addEventListener('close', () => button.focus(), { once: true });
    dialog.showModal();
    body.scrollTop = 0;
    dialog.querySelector('.df-modal__x').focus();
}

/* 「拡大する」ボタンは、容器のすぐ前に一つだけ置く。小窓に写されたときはボタンも一緒に写るので、置き直さない */
function ensureZoomButton(container) {
    if (container.hasAttribute('data-df-zoomed') || typeof HTMLDialogElement === 'undefined') return;
    ensureStyle();
    bindZoomClicks();
    let button = container.previousElementSibling;
    if (!button || !button.classList.contains('df-zoom')) {
        button = document.createElement('button');
        button.type = 'button';
        button.className = 'df-zoom';
        container.before(button);
    }
    button.dataset.dfName = flowName(container);
    button.textContent = UI[currentLang()].zoom;
}

let zoomBound = false;

function bindZoomClicks() {
    if (zoomBound) return;
    zoomBound = true;
    document.addEventListener('click', (event) => {
        const button = event.target.closest('button.df-zoom');
        if (button) openZoom(button).catch((error) => console.error(error));
    });
}

function onFlowClick(event) {
    const link = event.target.closest('a.df-link');
    if (!link || event.button !== 0 || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
    if (typeof HTMLDialogElement === 'undefined') return;
    event.preventDefault();
    openSummary(link);
}

function currentLang() {
    return document.documentElement.lang === 'en' ? 'en' : 'ja';
}

export async function mountDesignFlows(root = document) {
    if (!root.querySelector('[data-design-flow]')) {
        watchLater(root);
        return;
    }
    const sets = {};
    for (const name of Object.keys(DATA_URLS)) sets[name] = await loadDesignFlow(name);
    /* 図の置き場は、あとから足されたもの（ほかのページの図を写した小窓など）も拾う（2026-12-09） */
    const draw = () => {
        const lang = currentLang();
        for (const container of root.querySelectorAll('[data-design-flow]')) {
            /* 印を属性に置くと、小窓に写したときに一緒に写り、写しで押しても受けられない。だから WeakSet で覚える */
            if (!bound.has(container)) {
                bound.add(container);
                container.addEventListener('click', onFlowClick);
            }
            ensureZoomButton(container);
            if (container.dataset.designFlowRendered !== lang || !container.querySelector('marker[id]')) renderDesignFlow(container, sets[flowName(container)], lang);
        }
    };
    draw();
    new MutationObserver(draw).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    new MutationObserver((records) => {
        if (records.some((r) => [...r.addedNodes].some((n) => n.nodeType === 1 && (n.matches('[data-design-flow]') || n.querySelector('[data-design-flow]'))))) draw();
    }).observe(document.body, { childList: true, subtree: true });
}

/* 読み込んだときに図の置き場が無いページ（小窓でだけ図を写すページ）は、置き場が足されたときに初めて据える */
function watchLater(root) {
    const mo = new MutationObserver(() => {
        if (!root.querySelector('[data-design-flow]')) return;
        mo.disconnect();
        mountDesignFlows(root).catch((error) => console.error(error));
    });
    mo.observe(document.body, { childList: true, subtree: true });
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', () => { mountDesignFlows().catch((error) => console.error(error)); });
} else {
    mountDesignFlows().catch((error) => console.error(error));
}
