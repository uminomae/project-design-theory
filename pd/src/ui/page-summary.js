// page-summary.js — ほかのページの概要を小窓で見せる、共通の部品（2026-12-22・#253。DESIGN-RULES §16「ページの概要の小窓」）。
// 決まり：どのページも、ほかのページの小窓から呼ばれたときに出すのは、そのページの「概要」（2026-12-09）。
// 概要は生成物 ../content/page-summaries.json（作るのは pd/scripts/build-page-summaries.py）から引く。JSON を手で直さない。
// - 概要の段は切らずに全部出し、長ければ小窓の中でスクロールする（2026-12-22・判断のページ）。
// - 英語の画面（<html lang="en">）では、英語版の概要（JSON の en）を出す。英語版の無いページは日本語の概要に断りを添える。
// - 行き先の画像（image・alt）があれば、題のすぐ下に出す。
// - 下の「ページを開く」で行き先へ移る。章を指すリンク（#…）なら「この章を開く」で、その章へ移る。
// 使い手は二つ：
//   1. デザインフローの図（design-flow.js）：図のリンクを押すと、まずこの小窓（図のページ・pjdhiro の言葉の札・素朴体験の短い形は図の側が渡す）。
//   2. リンクカード（.reader-linkcard）：カードの右上の隅に「概要」のボタンを置き、押すとこの小窓。カードそのものは今どおり行き先へ移る
//      （2026-12-22・判断のページ「カードの隅に概要のボタン」）。data-psum-card を付けたカードだけは、カードそのものを押しても小窓が開く（2026-12-31）。置くのは reader-menu.js（カードのあるページだけ読み込む）。
// JavaScript の無い画面と <dialog> の無い画面では、ボタンを置かず、カードと図のリンクはふつうに移る。

const SUMMARY_URL = new URL('../content/page-summaries.json', import.meta.url);
const SITE_ROOT = new URL('../../', import.meta.url);
const SITE_URL = 'https://uminomae.github.io/project-design-theory/';
const SIBLINGS = ['as/', 'cs/', 'ks/'];

const UI = {
    ja: { open: 'ページを開く', section: 'この章を開く', close: '閉じる', none: '概要はまだありません。', note: '', button: '概要', buttonLabel: (t) => `「${t}」の概要を小窓で見る` },
    en: { open: 'Open the page', section: 'Open this section', close: 'Close', none: 'No summary yet.', note: 'This page has no English version yet; the summary is in Japanese.', button: 'Summary', buttonLabel: (t) => `Show the summary of “${t}”` },
};

const CSS = `
.psum-modal{position:fixed;inset:0;margin:auto;height:fit-content;max-height:86vh;overflow:auto;max-width:min(36rem,92vw);border:1px solid #cbd5e1;border-radius:12px;padding:1.4rem 1.5rem 1.2rem;color:#0f172a;background:#fff;font:inherit;line-height:1.8}
.psum-modal--figure{max-width:min(60rem,96vw)}
.psum-modal::backdrop{background:rgba(15,23,42,.45)}
.psum-modal__title{font-size:1.15rem;font-weight:700;margin:0 2.2rem .6rem 0;line-height:1.5;color:#0f172a;text-shadow:none}
.psum-modal__block{margin:0 0 .7rem;font-size:.95rem;color:#0f172a}
.psum-modal__img{display:block;width:100%;height:auto;max-height:40vh;object-fit:contain;margin:0 0 .9rem;border:1px solid #e2e8f0;border-radius:8px;background:#f8fafc}
.psum-modal__label{display:block;font-size:.75rem;font-weight:700;color:#475569;letter-spacing:.06em}
.psum-modal__quote{margin:0 0 1rem;padding:.7rem .9rem;border-left:4px solid #1f7a4d;background:#f1f7f3;font-size:.95rem;color:#0f172a}
.psum-modal__note{font-size:.8rem;color:#475569;margin:0 0 .6rem}
.psum-modal__actions{display:flex;justify-content:flex-end;margin-top:.8rem}
.psum-modal__go{display:inline-block;padding:.5rem 1rem;border-radius:999px;background:#1f7a4d;color:#fff;text-decoration:none;font-weight:600}
.psum-modal__go::after{content:none!important}
.psum-modal__go:focus-visible{outline:3px solid #2563b8;outline-offset:2px}
.psum-modal__x{position:absolute;top:.6rem;right:.6rem;width:2.4rem;height:2.4rem;border:0;border-radius:50%;background:transparent;font-size:1.4rem;line-height:1;cursor:pointer;color:#334155}
.psum-modal__x:hover,.psum-modal__x:focus-visible{background:#f1f5f9}
`;

let summaryPromise = null;
let modal = null;
let styled = false;

export function loadPageSummaries() {
    if (!summaryPromise) {
        summaryPromise = fetch(SUMMARY_URL).then((response) => {
            if (!response.ok) throw new Error(`page-summaries.json: ${response.status}`);
            return response.json();
        }).catch((error) => {
            summaryPromise = null;
            throw error;
        });
    }
    return summaryPromise;
}

export function currentLang() {
    return (document.documentElement.lang || '').slice(0, 2) === 'en' ? 'en' : 'ja';
}

// リンクの行き先 → JSON の鍵（サイトの根からの道）。このサイトのページでなければ null。
// 末が / は index.html を足し、cs・as・ks の頭は「cs/」の形。英語版（-en.html）は日本語版の鍵にする（英語の概要は en に入っている）。
export function keyOf(href) {
    let url;
    try { url = new URL(href, location.href); } catch (error) { return null; }
    let path = null;
    if (url.href.startsWith(SITE_URL)) path = url.href.slice(SITE_URL.length);
    else if (url.origin === SITE_ROOT.origin && url.pathname.startsWith(SITE_ROOT.pathname)) path = url.pathname.slice(SITE_ROOT.pathname.length);
    if (path === null) return null;
    path = decodeURIComponent(path.split(/[?#]/)[0]);
    if (path === '' || path.endsWith('/')) path += 'index.html';
    if (!/\.html$/.test(path)) return null;
    path = path.replace(/-en\.html$/, '.html');
    const head = SIBLINGS.find((s) => path === `${s}index.html`);
    return head || path;
}

function ensureStyle() {
    if (styled) return;
    styled = true;
    const style = document.createElement('style');
    style.textContent = CSS;
    document.head.append(style);
}

function ensureModal() {
    if (modal) return modal;
    ensureStyle();
    modal = document.createElement('dialog');
    modal.className = 'psum-modal';
    modal.setAttribute('aria-labelledby', 'psum-modal-title');
    modal.innerHTML = '<button type="button" class="psum-modal__x" data-psum-close>×</button>'
        + '<h2 class="psum-modal__title" id="psum-modal-title"></h2><div class="psum-modal__body"></div>'
        + '<div class="psum-modal__actions"><a class="psum-modal__go"></a></div>';
    modal.addEventListener('click', (event) => {
        if (event.target === modal || event.target.closest('[data-psum-close]')) modal.close();
    });
    document.body.append(modal);
    return modal;
}

function para(cls, label, text) {
    const p = document.createElement('p');
    p.className = cls;
    if (label) {
        const span = document.createElement('span');
        span.className = 'psum-modal__label';
        span.textContent = label;
        p.append(span);
    }
    p.append(document.createTextNode(text));
    return p;
}

/**
 * 概要の小窓を開く。
 * @param {object} o
 * @param {string} o.href 行き先（「ページを開く」のリンク）
 * @param {Element} [o.opener] 閉じたらフォーカスを戻す要素
 * @param {string} [o.key] JSON の鍵（無ければ href から求める）
 * @param {string} [o.title] 概要が無いときの題
 * @param {{label:string,text:string}} [o.quote] 概要の前に出す pjdhiro の言葉（図の側が渡す）
 * @param {(blocks:Array)=>Array} [o.filter] 出す段を絞る（素朴体験の図の短い形）
 * @param {{html:string,onShow:Function}} [o.figure] 概要の代わりに出す図（図を見せるページ）
 */
export async function openPageSummary(o) {
    if (typeof HTMLDialogElement === 'undefined') {
        location.href = o.href;
        return;
    }
    const lang = currentLang();
    const ui = UI[lang];
    const dialog = ensureModal();
    const key = o.key || keyOf(o.href);
    let page = null;
    try {
        page = key ? (await loadPageSummaries()).pages[key] || null : null;
    } catch (error) {
        console.error(error);
    }
    const text = lang === 'en' && page?.en ? page.en : page;
    const title = text?.title || o.title || '';
    dialog.querySelector('.psum-modal__title').textContent = title;
    const body = dialog.querySelector('.psum-modal__body');
    body.replaceChildren();
    if (lang === 'en' && page && !page.en && !o.figure) body.append(para('psum-modal__note', '', ui.note));
    dialog.classList.toggle('psum-modal--figure', Boolean(o.figure));
    if (!o.figure && page?.image) {
        const img = document.createElement('img');
        img.className = 'psum-modal__img';
        img.src = new URL(page.image, SITE_ROOT).href;
        img.alt = page.alt || title;
        if (page.w && page.h) {
            img.width = page.w;
            img.height = page.h;
        }
        img.loading = 'lazy';
        img.decoding = 'async';
        body.append(img);
    }
    if (o.quote) {
        const quote = document.createElement('blockquote');
        quote.className = 'psum-modal__quote';
        const label = document.createElement('span');
        label.className = 'psum-modal__label';
        label.textContent = o.quote.label;
        quote.append(label, document.createTextNode(o.quote.text));
        body.append(quote);
    }
    if (o.figure) {
        const holder = document.createElement('div');
        holder.innerHTML = o.figure.html;
        body.append(holder);
    } else {
        let blocks = text?.overview?.length ? text.overview : [{ text: ui.none }];
        if (o.filter) blocks = o.filter(blocks);
        for (const block of blocks) body.append(para('psum-modal__block', block.label, block.text));
    }
    const go = dialog.querySelector('.psum-modal__go');
    go.href = o.href;
    go.textContent = `${/#./.test(o.href) ? ui.section : ui.open} →`;
    dialog.querySelector('.psum-modal__x').setAttribute('aria-label', ui.close);
    if (o.opener) dialog.addEventListener('close', () => o.opener.focus({ preventScroll: true }), { once: true });
    if (!dialog.open) dialog.showModal();
    if (o.figure?.onShow) o.figure.onShow();
    /* 「ページを開く」へフォーカスを移しても、小窓は頭（題と画像）から見せる（2026-12-10） */
    go.focus({ preventScroll: true });
    dialog.scrollTop = 0;
}

// リンクカードの右上の隅に「概要」のボタンを置く。カードは <a> なので、ボタンはカードの外に置き、カードとボタンを一つの包みに入れる。
// 置くのはこのサイトのページへのカードだけ（サイトの外へのカードには概要が無い）。
export function mountLinkcardSummaries(root = document) {
    if (typeof HTMLDialogElement === 'undefined') return;
    const ui = UI[currentLang()];
    for (const card of root.querySelectorAll('a.reader-linkcard[href]')) {
        if (card.parentElement?.classList.contains('reader-linkcard-wrap')) continue;
        if (!keyOf(card.getAttribute('href'))) continue;
        const wrap = document.createElement('div');
        wrap.className = 'reader-linkcard-wrap';
        card.before(wrap);
        wrap.append(card);
        const button = document.createElement('button');
        button.type = 'button';
        button.className = 'reader-linkcard__peek';
        button.textContent = ui.button;
        const name = card.querySelector('.reader-linkcard__title')?.textContent.trim() || card.textContent.trim();
        button.setAttribute('aria-label', ui.buttonLabel(name));
        button.setAttribute('aria-haspopup', 'dialog');
        button.addEventListener('click', () => {
            /* 図のカード（data-uml-overview-peek）は、字の概要の代わりに、図の小窓を開く */
            if (card.hasAttribute('data-uml-overview-peek')) {
                import('./uml-overview.js').then((m) => m.openDialog(button)).catch((error) => { console.error(error); location.href = card.href; });
                return;
            }
            openPageSummary({ href: card.getAttribute('href'), opener: button, title: name })
                .catch((error) => console.error(error));
        });
        wrap.append(button);
        /* data-psum-card の付いたカードは、カードそのものを押しても概要の小窓を開く。新しいタブで開く操作は、そのまま通す */
        if (card.hasAttribute('data-psum-card')) {
            card.setAttribute('aria-haspopup', 'dialog');
            card.addEventListener('click', (event) => {
                if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
                event.preventDefault();
                openPageSummary({ href: card.getAttribute('href'), opener: card, title: name })
                    .catch((error) => { console.error(error); location.href = card.href; });
            });
        }
    }
}
