// ask-page.js — 全ページの Menu の隣の「Claude に質問する」（付箋 i20261214025035bq8・2026-12-14）。決まりは docs/DESIGN-RULES.md §17。
// そのページのことを聞く前提で、claude.ai のチャットを、このページの題と URL・頼む文・問いを入れて新しいタブで開く（https://claude.ai/new?q=）。
// HOME のボタン（サイト全体への問い・src/ui/site-search.js）は別に残す。サイトは何も受け取らない。送るのは読む人が claude.ai で押したときだけ。
// 置き場：読み物と訳は reader-menu.js が、cs・as・ks のトップは各ページの <script type="module"> が、wiki は Quartz の部品（ProjectDesignTopNav）が読む。
//   - 読み物・訳：.top-bar の [data-menu-toggle] の左。見た目は Menu と同じ .menu-toggle を受ける
//   - cs・as・ks のトップ：上の帯（#kesson-topbar）の三本線の左。広い幅では帯の右端
//   - wiki：.pd-top-nav の Menu の右（Quartz は左に Menu を置くので、隣に並べる）
// 窓は <dialog>（Esc で閉じ、開いている間は外を押せない）。見た目は styles/ask-page.css（この JS が読み込む）。
// JavaScript が動かないときは、ボタンを出さない（このファイルが置くので、何も出ない）。
import { TRANSLATIONS } from './content/site-data.mjs';

const SITE_URL = 'https://uminomae.github.io/project-design-theory/';
const LLMS_URL = SITE_URL + 'llms.txt';
// 問いは改行と続く空白を一つの空白にし、400 字で切る（HOME と同じ。長い指示を紛れ込ませにくくする）
const QUESTION_MAX = 400;
// src/ の一つ上がサイトの根（手元の 3001 では /、公開では /project-design-theory/）
const SITE_ROOT = new URL('../', import.meta.url);
const ICON = '<svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true" focusable="false"><path d="M16.5 9.3c0 3-2.9 5.4-6.5 5.4-.9 0-1.7-.1-2.4-.4l-3.3 1.2.9-2.6a4.8 4.8 0 0 1-1.7-3.6c0-3 2.9-5.5 6.5-5.5s6.5 2.5 6.5 5.5Z" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linejoin="round"/></svg>';

const lang = () => (document.documentElement.lang || 'ja').slice(0, 2) === 'en' ? 'en' : 'ja';
const t = (key) => (TRANSLATIONS[lang()] ?? TRANSLATIONS.ja)[key] ?? TRANSLATIONS.ja[key] ?? '';

// 公開の URL。手元で開いても、公開のサイトの同じページを指す。章の # と窓のクエリは落とし、言語だけ残す
function pageUrl() {
    const root = SITE_ROOT.pathname;
    let path = location.pathname.startsWith(root) ? location.pathname.slice(root.length) : location.pathname.replace(/^\//, '');
    // wiki の和文の名は、見本の文で読めるよう %E9… を字に戻す（Claude はどちらでも開ける）
    try { path = decodeURI(path); } catch { /* 戻せないときはそのまま */ }
    const params = new URLSearchParams(location.search);
    const langParam = params.get('lang');
    return SITE_URL + path + (langParam ? `?lang=${encodeURIComponent(langParam)}` : '');
}

// ページの題。<title> の「 | サイト名」を落とす。wiki は本文の題（h1.article-title）を先に使う
function pageTitle() {
    const h = document.querySelector('h1.article-title');
    if (h && h.textContent.trim()) return h.textContent.trim();
    const parts = document.title.split(' | ');
    return (parts.length > 1 ? parts.slice(0, -1).join(' | ') : document.title).trim();
}

export function buildPagePrompt(question, { title = pageTitle(), url = pageUrl(), language = lang() } = {}) {
    const q = (question || '').replace(/\s+/g, ' ').trim().slice(0, QUESTION_MAX);
    if (language === 'en') {
        const head = `Please read the page "${title}" (${url}) on the site "Project Design" and answer. If it is not enough, you may also read other pages from the list of pages (${LLMS_URL}). Add the URLs of the pages your answer is based on.`;
        return `${head}\n\nQuestion: ${q || 'What are the main points of this page, and what is good to know before reading it?'}`;
    }
    const head = `サイト「Project Design」のページ「${title}」（${url}）を読んで答えてください。足りないときは、ページの一覧（${LLMS_URL}）からほかのページも読んでかまいません。答えの元にしたページの URL も添えてください。`;
    return `${head}\n\n問い：${q || 'このページの要点と、読む前に知っておくとよいことを教えてください。'}`;
}

function ensureStyle() {
    if (document.querySelector('link[data-ask-page-style]')) return;
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL('./styles/ask-page.css', import.meta.url).href;
    link.dataset.askPageStyle = '';
    document.head.append(link);
}

let dialog = null;
let opener = null;

function buildDialog() {
    const d = document.createElement('dialog');
    d.className = 'ask-page';
    d.setAttribute('aria-labelledby', 'ask-page-title');
    d.innerHTML = `
        <form class="ask-page__form" method="dialog">
            <div class="ask-page__head">
                <h2 id="ask-page-title" class="ask-page__title" data-k="askPage.label"></h2>
                <button type="button" class="ask-page__how-btn" popovertarget="ask-page-how" data-k-aria="search.how.summary"><span aria-hidden="true">?</span></button>
                <button type="button" class="ask-page__close" data-ask-close data-k-aria="modal.close"><svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg></button>
            </div>
            <p class="ask-page__page"><span data-k="askPage.page"></span><span class="ask-page__page-title"></span></p>
            <div class="ask-page__row">
                <input class="ask-page__input" type="search" name="q" maxlength="${QUESTION_MAX}" autocomplete="off" aria-labelledby="ask-page-title" data-k-placeholder="askPage.placeholder">
                <button type="submit" class="ask-page__send" aria-describedby="ask-page-account" value="send">${ICON}<span data-k="search.button"></span><span aria-hidden="true">↗</span></button>
            </div>
            <p id="ask-page-account" class="ask-page__account" data-k="askPage.account"></p>
            <p class="ask-page__preview-label" data-k="askPage.preview"></p>
            <pre class="ask-page__preview" aria-live="off"></pre>
        </form>
        <div id="ask-page-how" class="ask-page__how" popover data-k-html="search.how.body"></div>`;
    document.body.append(d);

    const input = d.querySelector('.ask-page__input');
    const preview = d.querySelector('.ask-page__preview');
    const update = () => { preview.textContent = buildPagePrompt(input.value); };
    input.addEventListener('input', update);
    d.addEventListener('submit', (event) => {
        event.preventDefault();
        window.open('https://claude.ai/new?q=' + encodeURIComponent(buildPagePrompt(input.value)), '_blank', 'noopener');
    });
    d.querySelector('[data-ask-close]').addEventListener('click', () => d.close());
    // Esc で閉じる。wiki（Quartz）は document で Esc の既定を止めるので、<dialog> の既定に頼らず窓の側で閉じる。
    // 仕組みの ? が開いているときは、そちらだけを閉じる
    d.addEventListener('keydown', (event) => {
        if (event.key !== 'Escape') return;
        event.stopPropagation();
        const how = d.querySelector('.ask-page__how');
        if (how && how.matches(':popover-open')) {
            how.hidePopover();
        } else {
            d.close();
        }
        event.preventDefault();
    });
    // 幕（窓の外）を押したら閉じる
    d.addEventListener('click', (event) => { if (event.target === d) d.close(); });
    d.addEventListener('close', () => { if (opener && opener.isConnected) opener.focus(); });
    d._update = update;
    return d;
}

function localize(root) {
    root.querySelectorAll('[data-k]').forEach((el) => { el.textContent = t(el.dataset.k); });
    root.querySelectorAll('[data-k-aria]').forEach((el) => { el.setAttribute('aria-label', t(el.dataset.kAria)); });
    root.querySelectorAll('[data-k-placeholder]').forEach((el) => { el.placeholder = t(el.dataset.kPlaceholder); });
    root.querySelectorAll('[data-k-html]').forEach((el) => { el.innerHTML = t(el.dataset.kHtml); });
}

function open(trigger) {
    opener = trigger;
    if (!dialog || !dialog.isConnected) dialog = buildDialog();
    localize(dialog);
    dialog.querySelector('.ask-page__page-title').textContent = pageTitle();
    dialog._update();
    dialog.showModal();
    dialog.querySelector('.ask-page__input').focus();
}

function makeTrigger(extraClass) {
    const b = document.createElement('button');
    b.type = 'button';
    b.className = `ask-page__trigger ${extraClass}`.trim();
    b.setAttribute('aria-haspopup', 'dialog');
    b.innerHTML = `${ICON}<span class="ask-page__label ask-claude__label"></span>`;
    const label = () => {
        b.querySelector('.ask-page__label').textContent = t('search.open');
        b.title = t('askPage.label');
    };
    label();
    new MutationObserver(label).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
    b.addEventListener('click', (event) => {
        event.stopPropagation();
        open(b);
    });
    return b;
}

// 置く。もう置いてあれば何もしない（wiki は頁を移るたびに呼ぶ）
export function mountAskPage() {
    if (document.documentElement.hasAttribute('data-site-bar-noask')) return; // 使う画面（アプリの形）では置かない（DESIGN-RULES §14a）
    if (document.querySelector('.ask-page__trigger')) return;
    const readerMenu = document.querySelector('.top-bar [data-menu-toggle]');
    const navToggler = document.querySelector('#kesson-topbar .navbar-toggler');
    const wikiNav = document.querySelector('.pd-top-nav');
    if (readerMenu) {
        // 頭の部品（site-bar.js）の中では、HOME と同じ地の無い字（.ask-claude__trigger）にする（2026-12-18）
        readerMenu.before(makeTrigger('ask-claude__trigger ask-page__trigger--bar'));
    } else if (navToggler) {
        navToggler.before(makeTrigger('ask-page__trigger--navbar'));
    } else if (wikiNav) {
        wikiNav.append(makeTrigger('ask-page__trigger--wiki'));
    } else {
        return;
    }
    ensureStyle();
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mountAskPage, { once: true });
} else {
    mountAskPage();
}
