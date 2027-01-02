// site-bar.js — 頭の部品（右上の サイト内を探す・Claude に質問する・☰ Menu・JA/EN）を、HOME と同じ並びと形で置く（2026-12-18）。
// 決まりは docs/DESIGN-RULES.md §17a「頭の部品」。形は styles/site-bar.css。HOME は index.html の静的な HTML と app.js が受け持ち、このファイルは読まない。
// ページの側：
//   - 読み物・訳（雛形の .top-bar を持つ）：reader-menu.js がこのファイルを読む。雛形の .top-bar を整えて使う
//   - .top-bar の無いページ：<script type="module" src="…/src/site-bar.js"> を置けば、ここで作る
//   - JA/EN：英語版があるかは、ページの head のメタデータ <link rel="alternate" hreflang="ja|en"> が持つ（正本。2026-12-19）。
//     ページが .top-bar の中に .lang-toggle を持っていれば、それを右端に置く。持たないページは、ja と en の alternate が
//     両方あれば、その先へ行く JA/EN をここで作る。どちらかが無いページ（英語版の無いページ）は出さない
//     ページの中で言語を替えるページ（cs・as・ks のトップ・ks の読み物）は、<html data-site-bar-lang="query"> を付けると
//     JA/EN のボタンを作り、押すと ?lang= を付け替えて読み直す
//   - 使う画面（アプリの形）：<html data-site-bar-nofind data-site-bar-noask> を付けると、探す・Claude に質問する を置かず、☰ だけにする（2027-01-01）
//   - 右の目次：<html data-page-toc="本文の選択子"> を付けると page-toc.js が作る（cs・ks の読み物）
// 項目の正本は site-data.mjs の getMenuItems。描画と開閉は ui/menu.js。
import { getMenuItems, TRANSLATIONS } from './content/site-data.mjs';
import { createMenuController, renderSiteMenu } from './ui/menu.js';
import { mountAskPage } from './ask-page.js';
import { createSiteFind } from './ui/site-find.js';

const lang = () => (document.documentElement.lang || 'ja').slice(0, 2) === 'en' ? 'en' : 'ja';
const t = (key) => (TRANSLATIONS[lang()] ?? TRANSLATIONS.ja)[key] ?? TRANSLATIONS.ja[key] ?? '';

const MENU_ICON = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M3 5h14M3 10h14M3 15h14"/></svg>';
const FIND_ICON = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><circle cx="8.5" cy="8.5" r="5"/><path d="m12.3 12.3 4.2 4.2"/></svg>';
const CLOSE_ICON = '<svg width="16" height="16" viewBox="0 0 16 16" fill="none" aria-hidden="true"><path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>';

// 足した link の読み込みを待つ約束。読み終えるまで頭を隠し、形の無い Menu の欄が一瞬見えるのを防ぐ
const pendingStyles = [];

function ensureStyle(name) {
    if (document.querySelector(`link[data-site-bar-style="${name}"]`)) return;
    // pd の読み物は src/style.css が site-bar.css を読む。読まないページ（cs・as・ks・404）だけ、土台の site-bar-shell.css と一緒に足す
    if (name === 'site-bar') {
        if (getComputedStyle(document.documentElement).getPropertyValue('--glass-border-soft').trim()) return;
        ensureStyle('site-bar-shell');
    }
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL(`./styles/${name}.css`, import.meta.url).href;
    link.dataset.siteBarStyle = name;
    pendingStyles.push(new Promise((resolve) => {
        link.addEventListener('load', resolve, { once: true });
        link.addEventListener('error', resolve, { once: true });
    }));
    document.head.append(link);
}

// ページの中で言語を替えるページ（cs・as・ks のトップ）では、<html lang> が変わったら名前を合わせる
function onLangChange(fn) {
    new MutationObserver(fn).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
}

function ensureBar() {
    let bar = document.querySelector('.top-bar');
    if (!bar) {
        bar = document.createElement('div');
        bar.className = 'top-bar';
        bar.setAttribute('role', 'group');
        document.body.prepend(bar);
    }
    bar.classList.add('site-bar', 'site-bar--plate');

    let toggle = bar.querySelector('[data-menu-toggle]');
    if (!toggle) {
        toggle = document.createElement('button');
        toggle.type = 'button';
        toggle.className = 'menu-toggle';
        toggle.setAttribute('data-menu-toggle', '');
        toggle.setAttribute('aria-expanded', 'false');
        toggle.setAttribute('aria-controls', 'site-menu');
        bar.append(toggle);
    }
    toggle.innerHTML = MENU_ICON;
    const names = () => {
        bar.setAttribute('aria-label', t('controls.topBarAria') || 'サイト操作');
        toggle.setAttribute('aria-label', t('controls.siteMenu'));
    };
    names();
    onLangChange(names);

    let menu = document.getElementById('site-menu');
    if (!menu) {
        menu = document.createElement('nav');
        menu.className = 'site-menu';
        menu.id = 'site-menu';
        menu.setAttribute('aria-label', 'Site menu');
        bar.after(menu);
    }
    return { bar, toggle, menu };
}

function mountLang(bar) {
    let langToggle = bar.querySelector('.lang-toggle');
    if (!langToggle && document.documentElement.dataset.siteBarLang === 'query') {
        langToggle = document.createElement('div');
        langToggle.className = 'lang-toggle';
        langToggle.innerHTML = ['ja', 'en'].map((code) => `<button type="button" data-site-bar-lang="${code}" lang="${code}">${code.toUpperCase()}</button>`).join('');
        const sync = () => langToggle.querySelectorAll('button').forEach((b) => {
            const on = b.dataset.siteBarLang === lang();
            b.classList.toggle('active', on);
            b.setAttribute('aria-pressed', String(on));
        });
        sync();
        new MutationObserver(sync).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
        langToggle.addEventListener('click', (event) => {
            const b = event.target.closest('[data-site-bar-lang]');
            if (!b || b.dataset.siteBarLang === lang()) return;
            // ページが自分の言語の切り替え（#lang-toggle。cs・as・ks のトップ）を持っていれば、それを押す。<html lang> が変わり、上の sync が合わせる
            const own = document.getElementById('lang-toggle');
            if (own && !bar.contains(own)) {
                own.click();
                return;
            }
            const url = new URL(location.href);
            if (b.dataset.siteBarLang === 'en') url.searchParams.set('lang', 'en');
            else url.searchParams.delete('lang');
            location.href = url.href;
        });
    }
    if (!langToggle && document.documentElement.dataset.siteBarLang !== 'query') {
        // 日英を別のファイルに持つページ：head のメタデータ <link rel="alternate" hreflang> の先へ行く（data-site-bar-lang="link" は無くてもよい）。
        // alternate は公開の URL なので、手元でも動くよう、同じフォルダのファイル名として指す
        const href = (code) => document.querySelector(`link[rel="alternate"][hreflang="${code}"]`)?.getAttribute('href');
        // ?lang= で替えるページと、自分の切り替え（#lang-toggle）を持つページは、ここで作らない
        if (href('ja') && href('en') && !href('en').includes('?lang=') && !document.getElementById('lang-toggle')) {
            langToggle = document.createElement('div');
            langToggle.className = 'lang-toggle';
            langToggle.innerHTML = ['ja', 'en'].map((code) => {
                const on = code === lang();
                return on
                    ? `<button type="button" class="active" aria-pressed="true" lang="${code}">${code.toUpperCase()}</button>`
                    : `<a href="./${new URL(href(code), location.href).pathname.split('/').pop()}" hreflang="${code}" lang="${code}">${code.toUpperCase()}</a>`;
            }).join('');
        }
    }
    if (!langToggle) return;
    const names = () => langToggle.setAttribute('aria-label', t('controls.languageAria') || '言語切替');
    names();
    onLangChange(names);
    bar.append(langToggle); // 右端
}

function mountMenu({ toggle, menu }) {
    const render = () => renderSiteMenu({
        menuElement: menu,
        items: getMenuItems({ currentSite: document.documentElement.dataset.siteBarSite || 'home', context: 'reader' }),
        knowledgeEntries: {},
        translate: t,
        lang: lang(),
        // src/ の一つ上。深い階層のページから開いても同じサイトの根を指す
        siteRoot: new URL('../', import.meta.url).pathname,
    });
    render();
    onLangChange(render);
    const controller = createMenuController({ menuElement: menu, toggleButton: toggle });
    toggle.addEventListener('click', (event) => {
        event.stopPropagation();
        controller.toggle();
    });
    document.addEventListener('click', (event) => {
        if (controller.isOpen() && !event.target.closest('#site-menu')) controller.close();
    });
    document.addEventListener('keydown', (event) => {
        if (event.key === 'Escape' && controller.isOpen()) {
            controller.close();
            toggle.focus();
        }
    });
}

// サイト内を探す。窓は <dialog>（Esc で閉じ、開いている間は外を押せない）。中の欄と結果は HOME と同じ（ui/site-find.js）
let findDialog = null;
let findApi = null;
let findOpener = null;

function buildFindDialog() {
    const d = document.createElement('dialog');
    d.className = 'ask-page site-find-dialog';
    d.setAttribute('aria-labelledby', 'site-find-title');
    d.innerHTML = `
        <div class="ask-page__form">
            <div class="ask-page__head">
                <h2 id="site-find-title" class="ask-page__title">${t('find.label')}</h2>
                <button type="button" class="ask-page__close" data-find-close aria-label="${t('modal.close')}">${CLOSE_ICON}</button>
            </div>
            <div class="site-find" data-site-find role="search">
                <div class="ask-page__row">
                    <input id="site-find-q" class="ask-page__input" data-site-find-input type="search" autocomplete="off" spellcheck="false" aria-label="${t('find.input')}" aria-describedby="site-find-note site-find-status" aria-controls="site-find-results">
                </div>
                <p id="site-find-note" class="ask-page__account">${t('find.note')}</p>
                <p id="site-find-status" class="site-find__status" data-site-find-status role="status" aria-live="polite"></p>
                <ul id="site-find-results" class="site-find__results" data-site-find-results aria-label="${t('find.results')}" hidden></ul>
            </div>
        </div>`;
    document.body.append(d);
    d.querySelector('[data-find-close]').addEventListener('click', () => d.close());
    // Esc で閉じる（探す欄は type="search" で、ブラウザが一回目の Esc を字の消去に使うため、窓の側で受ける）
    d.addEventListener('keydown', (event) => {
        if (event.key !== 'Escape') return;
        event.preventDefault();
        event.stopPropagation();
        d.close();
    });
    d.addEventListener('click', (event) => { if (event.target === d) d.close(); });
    d.addEventListener('close', () => { if (findOpener && findOpener.isConnected) findOpener.focus(); });
    findApi = createSiteFind({ root: d });
    return d;
}

function mountFind(bar) {
    if (bar.querySelector('.site-find__trigger')) return;
    const b = document.createElement('button');
    b.type = 'button';
    b.className = 'ask-claude__trigger site-find__trigger';
    b.setAttribute('aria-haspopup', 'dialog');
    const names = () => {
        b.innerHTML = `${FIND_ICON}<span class="ask-claude__label">${t('find.open')}</span>`;
        b.title = t('find.open');
        // 窓は次に開くときに今の言語で作り直す
        if (findDialog && !findDialog.open) {
            findDialog.remove();
            findDialog = null;
        }
    };
    names();
    onLangChange(names);
    b.addEventListener('click', (event) => {
        event.stopPropagation();
        findOpener = b;
        if (!findDialog || !findDialog.isConnected) findDialog = buildFindDialog();
        findDialog.showModal();
        findApi?.refresh?.();
        findDialog.querySelector('[data-site-find-input]').focus();
    });
    bar.prepend(b);
}

function mount() {
    if (document.documentElement.dataset.siteBarMounted) return;
    document.documentElement.dataset.siteBarMounted = '1';
    ensureStyle('site-bar');
    const parts = ensureBar();
    mountMenu(parts);
    mountAskPage(); // Menu の左に「Claude に質問する」（もう置いてあれば何もしない）
    // 並び：探す・Claude・☰・JA/EN
    const ask = parts.bar.querySelector('.ask-page__trigger');
    if (ask) parts.toggle.before(ask);
    if (!document.documentElement.hasAttribute('data-site-bar-nofind')) mountFind(parts.bar);
    mountLang(parts.bar);
    // cs・ks の読み物の右の目次（<html data-page-toc="本文の選択子">・page-toc.js）
    if (document.documentElement.dataset.pageToc) import('./page-toc.js').then((m) => m.mountPageToc());
    // 題の上のページのメタデータ（ナレッジタイプ・DITA・UML・noindex。2026-12-20）
    import('./page-meta.js').then((m) => m.mountPageMeta());
    if (pendingStyles.length) {
        const hidden = [parts.bar, parts.menu];
        hidden.forEach((el) => { el.style.visibility = 'hidden'; });
        Promise.all(pendingStyles).then(() => hidden.forEach((el) => { el.style.visibility = ''; }));
    }
}

if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', mount, { once: true });
} else {
    mount();
}
