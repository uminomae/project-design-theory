// page-meta.js — 題の版の隣に小さな i を置き、押すと小窓に、ページのメタデータ（ナレッジタイプ・DITA の型・UML の形・noindex）を細い字で出す（2026-12-20）。
// 形は pjdhiro が判断のページで選んだ（置き場：版の隣の i と小窓・形：細い字・押しても飛ばない・全ページ・字の濃さ：--mute）。
// 値は手で書かない。ナレッジタイプ・DITA の型・noindex は、このページの head の印をその場で読む。
// UML の形は head に無いので、生成物 content/page-meta.json（scripts/build-pages-json.py が正本 md の印から作る）を読む。
// 決まりの正本は pd/knowledge/research/site-about/DESIGN-page-kinds.md §10.1。site-bar.js が読み込む。
// 字は JS で作るので、検索の要約・llms・サイト内検索の本文には入らない（印は head にあり、機械はそちらを読む）。

const ROOT = new URL('../', import.meta.url);
const DATA_URL = new URL('./content/page-meta.json', import.meta.url);

const TEXT = {
    ja: {
        label: 'ページのメタデータ',
        type: 'ナレッジタイプ', dita: 'DITA', uml: 'UML', noindex: 'noindex',
        noindexTitle: '検索エンジンに載せない設定です（工事中のあいだ）',
        typeTitle: 'このサイトをソフトウェアにたとえたときの、このページの種類',
        ditaTitle: '一枚の中身の型（DITA の型と、このサイト向けに足した型）',
        umlTitle: 'このページが UML で何として描かれるか',
        more: 'このページの見方の印',
    },
    en: {
        label: 'Page metadata',
        type: 'Knowledge type', dita: 'DITA', uml: 'UML', noindex: 'noindex',
        noindexTitle: 'Kept out of search engines (while under construction)',
        typeTitle: 'The kind of this page, reading the site as software',
        ditaTitle: 'The content type of this page (DITA types and the types added for this site)',
        umlTitle: 'What this page is drawn as in UML',
        more: 'How this page is marked',
    },
};

function meta(name) {
    const m = document.querySelectorAll(`meta[name="${name}"]`);
    return m.length === 1 ? m[0].getAttribute('content') : null;
}

// このページの道（サイトの根から）。末が / のときは index.html を、拡張子が無いときは .html を足す
function sitePath() {
    let p = decodeURIComponent(location.pathname).slice(decodeURIComponent(ROOT.pathname).length);
    if (p === '' || p.endsWith('/')) p += 'index.html';
    else if (!/\.[a-z0-9]+$/i.test(p)) p += '.html'; // GitHub Pages は .html を省いた URL でも開く
    return p;
}

function lang() {
    return (document.documentElement.lang || 'ja').startsWith('en') ? 'en' : 'ja';
}

function items(data) {
    const t = TEXT[lang()];
    const out = [];
    const kt = meta('pd-knowledge-type');
    if (kt && data.types[kt]) {
        out.push({ key: 'type', name: t.type, value: data.types[kt][lang()], title: t.typeTitle });
    }
    const dt = meta('pd-dita-type');
    if (dt) out.push({ key: 'dita', name: t.dita, value: dt, title: t.ditaTitle });
    const um = data.uml[sitePath()];
    if (um) out.push({ key: 'uml', name: t.uml, value: um.map((f) => `«${f}»`).join(' '), title: t.umlTitle });
    const robots = meta('robots') || '';
    if (/noindex/.test(robots)) out.push({ key: 'noindex', name: '', value: t.noindex, title: t.noindexTitle });
    return out;
}

function chip(it) {
    const el = document.createElement('span');
    el.className = `page-meta__item page-meta__item--${it.key}`;
    el.title = it.title;
    if (it.name) el.append(Object.assign(document.createElement('span'), { className: 'page-meta__name', textContent: it.name }), ' ');
    el.append(Object.assign(document.createElement('span'), { className: 'page-meta__value', textContent: it.value }));
    return el;
}

function build(list) {
    const t = TEXT[lang()];
    const box = document.createElement('span');
    box.className = 'page-meta';
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', t.label);
    box.id = 'page-meta-panel';
    list.forEach((it) => box.append(chip(it)));
    return box;
}

// 小窓は画面に固定して i の真下に置き、画面の左右からはみ出さないように寄せる。
// ページの中に絶対位置で置くと、狭い幅ではみ出したぶんだけページの幅が広がるため
function fit(panel, btn) {
    const b = btn.getBoundingClientRect();
    const vw = document.documentElement.clientWidth;
    const pad = 8;
    const w = panel.offsetWidth;
    const top = b.bottom + 6;
    const left = Math.max(pad, Math.min(b.left, vw - pad - w));
    // 本文の枠（.reader-wrap）のように backdrop-filter などを持つ親があると、固定の起点が画面でなくその親の左上になる。
    // いちど 0 に置いて起点のずれを測り、そのぶんを引く
    panel.style.top = '0px';
    panel.style.left = '0px';
    const o = panel.getBoundingClientRect();
    panel.style.top = `${Math.round(top - o.top)}px`;
    panel.style.left = `${Math.round(left - o.left)}px`;
}

function buildPop(list) {
    const t = TEXT[lang()];
    const wrap = document.createElement('span');
    wrap.className = 'page-meta-pop';
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'page-meta-pop__btn';
    btn.setAttribute('aria-expanded', 'false');
    btn.setAttribute('aria-controls', 'page-meta-panel');
    btn.setAttribute('aria-label', t.more);
    btn.title = t.more;
    btn.textContent = 'i';
    const panel = build(list);
    panel.classList.add('page-meta-pop__panel');
    panel.hidden = true;
    btn.addEventListener('click', () => {
        panel.hidden = !panel.hidden;
        btn.setAttribute('aria-expanded', String(!panel.hidden));
        if (!panel.hidden) fit(panel, btn);
    });
    const close = (refocus) => {
        if (panel.hidden) return;
        panel.hidden = true;
        btn.setAttribute('aria-expanded', 'false');
        if (refocus) btn.focus();
    };
    document.addEventListener('keydown', (e) => { if (e.key === 'Escape') close(true); });
    document.addEventListener('click', (e) => { if (!wrap.contains(e.target)) close(false); });
    addEventListener('scroll', () => close(false), { passive: true });
    addEventListener('resize', () => close(false));
    wrap.append(btn, panel);
    return wrap;
}

function place(pop) {
    // 題（h1）の版の隣。版の無いページは題の終わり。題の無いページには出さない
    if (pop.isConnected) return true;
    const h1 = document.querySelector('.reader-hero h1') || document.querySelector('main h1, h1');
    if (!h1) return false;
    const ver = h1.querySelector('.reader-version');
    if (ver) ver.after(pop);
    else h1.append(pop);
    return true;
}

function ensureStyle() {
    if (document.querySelector('link[data-page-meta-style]')) return;
    const link = document.createElement('link');
    link.rel = 'stylesheet';
    link.href = new URL('./styles/page-meta.css', import.meta.url).href;
    link.dataset.pageMetaStyle = '1';
    document.head.append(link);
}

export async function mountPageMeta() {
    if (document.documentElement.dataset.pageMetaMounted) return;
    if (!meta('pd-knowledge-type') || meta('pd-knowledge-type') === 'outside') return;
    document.documentElement.dataset.pageMetaMounted = '1';
    let data;
    try {
        data = await (await fetch(DATA_URL)).json();
    } catch {
        return;
    }
    const list = items(data);
    if (!list.length) return;
    ensureStyle();
    const pop = buildPop(list);
    place(pop);
    // 題を JS が後から描くページ・言語の切り替えで題の字を書き換えるページ（cs・as・ks のトップ）は、
    // 題が出たら置き、書き換えで外れたら置き直す
    new MutationObserver(() => place(pop)).observe(document.body, { childList: true, subtree: true, characterData: true });
    // ページの中で言語を替えるページ（cs・as・ks のトップ）は、<html lang> が変わったら名前を合わせる
    new MutationObserver(() => {
        const t = TEXT[lang()];
        const btn = pop.querySelector('.page-meta-pop__btn');
        const panel = pop.querySelector('.page-meta');
        btn.setAttribute('aria-label', t.more);
        btn.title = t.more;
        panel.setAttribute('aria-label', t.label);
        panel.replaceChildren(...items(data).map(chip));
    }).observe(document.documentElement, { attributes: true, attributeFilter: ['lang'] });
}
