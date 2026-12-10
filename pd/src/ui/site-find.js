// サイト内を探す。手元で作った索引（src/content/search-index.json。作るのは pd/scripts/build-search-index.py）を、
// ブラウザで部分一致で引く。外のサービスには何も送らない。重みは 題 ＞ 見出し ＞ 概要。
// 結果は題と一文の概要とリンク。見出しに当たったときは、その見出しへ飛ぶ。
// 使い方：欄（input[data-site-find-input]）・結果の並び（[data-site-find-results]）・件数の知らせ（[data-site-find-status]）を
// 一つの囲みに置き、createSiteFind({ root }) を呼ぶ。HOME はモーダル #find-modal の中に置く。どのページでも同じ形で置ける。
const INDEX_URL = new URL('../content/search-index.json', import.meta.url);
const SITE_ROOT = new URL('../../', import.meta.url);
const MAX_RESULTS = 20;
const WEIGHT = { title: 10, titleStart: 5, heading: 4, text: 1 };

const STRINGS = {
    ja: {
        empty: '', // 欄の下の一文（find.note）が説明するので、空のときは何も出さない
        none: '見つかりませんでした。言葉を短くするか、別の言い方で試してください。',
        count: (n, more) => (more ? `${n} 件（上位 ${MAX_RESULTS} 件を表示）` : `${n} 件`),
        loading: '索引を読み込んでいます…',
        failed: '索引を読み込めませんでした。',
        section: '節：',
    },
    en: {
        empty: '',
        none: 'No results. Try a shorter word or a different phrase.',
        count: (n, more) => (more ? `${n} results (top ${MAX_RESULTS} shown)` : `${n} result${n === 1 ? '' : 's'}`),
        loading: 'Loading the index…',
        failed: 'Could not load the index.',
        section: 'Section: ',
    },
};

function currentLang() {
    return document.documentElement.lang === 'en' ? 'en' : 'ja';
}

// 全角と半角・大文字と小文字・カタカナとひらがなを揃え、空白をなくす
function normalize(text) {
    return (text || '')
        .normalize('NFKC')
        .toLowerCase()
        .replace(/[ァ-ヶ]/g, (c) => String.fromCharCode(c.charCodeAt(0) - 0x60))
        .replace(/\s+/g, '');
}

function firstSentence(text) {
    const m = (text || '').match(/^.+?[。．！？]|^.+?[.!?](?=\s|$)/);
    const s = m ? m[0] : text || '';
    return s.length > 120 ? s.slice(0, 119) + '…' : s;
}

let indexPromise = null;
function loadIndex() {
    if (!indexPromise) {
        indexPromise = fetch(INDEX_URL)
            .then((res) => {
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                return res.json();
            })
            .then((data) => (data.pages || []).map((p) => ({
                ...p,
                nt: normalize(p.t),
                nx: normalize(p.x),
                nh: (p.h || []).map(([text]) => normalize(text)),
            })))
            .catch((error) => {
                indexPromise = null;
                throw error;
            });
    }
    return indexPromise;
}

export function searchPages(pages, query, lang = 'ja') {
    const terms = (query || '').split(/[\s　]+/).map(normalize).filter(Boolean);
    if (!terms.length) return [];
    const hits = [];
    for (const page of pages) {
        // 日本語の画面では英語版のページを出さない。英語の画面では英語版を先にする
        if (lang === 'ja' && page.l === 'en') continue;
        let score = lang === 'en' && page.l === 'en' ? 3 : 0;
        let heading = null;
        let titleAll = true;
        let ok = true;
        for (const term of terms) {
            let s = 0;
            if (page.nt.includes(term)) {
                s += WEIGHT.title + (page.nt.startsWith(term) ? WEIGHT.titleStart : 0);
            } else {
                titleAll = false;
            }
            const hi = page.nh.findIndex((h) => h.includes(term));
            if (hi >= 0) {
                s += WEIGHT.heading;
                if (!heading) heading = page.h[hi];
            }
            if (page.nx.includes(term)) s += WEIGHT.text;
            if (!s) { ok = false; break; }
            score += s;
        }
        if (!ok) continue;
        hits.push({ page, score, heading: titleAll ? null : heading });
    }
    hits.sort((a, b) => b.score - a.score || a.page.t.length - b.page.t.length);
    return hits;
}

function hrefOf(hit) {
    const url = new URL(hit.page.u, SITE_ROOT);
    if (hit.heading && hit.heading[1]) url.hash = hit.heading[1];
    return url.href;
}

// 題のうち、問いの語に当たる所を <mark> で示す（字は textContent で入れる）
function appendMarked(el, text, terms) {
    const norm = [...text].map((c) => normalize(c) || c);
    const marks = new Array(text.length).fill(false);
    const chars = [...text];
    for (const term of terms) {
        for (let i = 0; i < chars.length; i += 1) {
            let joined = '';
            let j = i;
            while (j < chars.length && joined.length < term.length) {
                joined += norm[j];
                j += 1;
            }
            if (joined === term) for (let k = i; k < j; k += 1) marks[k] = true;
        }
    }
    let buf = '';
    let on = false;
    const flush = () => {
        if (!buf) return;
        if (on) {
            const m = document.createElement('mark');
            m.textContent = buf;
            el.append(m);
        } else {
            el.append(buf);
        }
        buf = '';
    };
    chars.forEach((c, i) => {
        if (marks[i] !== on) { flush(); on = marks[i]; }
        buf += c;
    });
    flush();
}

export function createSiteFind({ root }) {
    const input = root?.querySelector('[data-site-find-input]');
    const list = root?.querySelector('[data-site-find-results]');
    const status = root?.querySelector('[data-site-find-status]');
    if (!input || !list || !status) return null;
    let timer = 0;
    let seq = 0;

    function setStatus(text) {
        status.textContent = text;
    }

    function render(hits, terms) {
        const t = STRINGS[currentLang()];
        list.replaceChildren();
        hits.slice(0, MAX_RESULTS).forEach((hit) => {
            const li = document.createElement('li');
            li.className = 'site-find__item';
            const a = document.createElement('a');
            a.className = 'site-find__link';
            a.href = hrefOf(hit);
            const title = document.createElement('span');
            title.className = 'site-find__title';
            appendMarked(title, hit.page.t, terms);
            a.append(title);
            if (hit.heading) {
                const sec = document.createElement('span');
                sec.className = 'site-find__section';
                sec.append(t.section);
                appendMarked(sec, hit.heading[0], terms);
                a.append(sec);
            }
            const desc = document.createElement('span');
            desc.className = 'site-find__desc';
            desc.textContent = firstSentence(hit.page.x);
            a.append(desc);
            li.append(a);
            list.append(li);
        });
        list.hidden = hits.length === 0;
    }

    async function run() {
        const mine = ++seq;
        const t = STRINGS[currentLang()];
        const query = input.value;
        const terms = query.split(/[\s　]+/).map(normalize).filter(Boolean);
        if (!terms.length) {
            list.replaceChildren();
            list.hidden = true;
            setStatus(t.empty);
            return;
        }
        let pages;
        try {
            setStatus(t.loading);
            pages = await loadIndex();
        } catch (error) {
            console.warn('site-find: index failed', error);
            if (mine === seq) setStatus(t.failed);
            return;
        }
        if (mine !== seq) return;
        const hits = searchPages(pages, query, currentLang());
        render(hits, terms);
        setStatus(hits.length ? t.count(hits.length, hits.length > MAX_RESULTS) : t.none);
    }

    input.addEventListener('input', () => {
        clearTimeout(timer);
        timer = setTimeout(run, 80);
    });
    // Enter は先頭の結果を開く。↓ で結果へ、結果の中は ↑↓ で移り、先頭で ↑ を押すと欄へ戻る
    input.addEventListener('keydown', (event) => {
        if (event.isComposing) return;
        const links = Array.from(list.querySelectorAll('a'));
        if (event.key === 'ArrowDown' && links.length) {
            event.preventDefault();
            links[0].focus();
        } else if (event.key === 'Enter') {
            event.preventDefault();
            if (links.length) links[0].click();
        }
    });
    list.addEventListener('keydown', (event) => {
        const links = Array.from(list.querySelectorAll('a'));
        const i = links.indexOf(document.activeElement);
        if (i < 0) return;
        if (event.key === 'ArrowDown') {
            event.preventDefault();
            links[Math.min(i + 1, links.length - 1)].focus();
        } else if (event.key === 'ArrowUp') {
            event.preventDefault();
            if (i === 0) input.focus();
            else links[i - 1].focus();
        }
    });

    return {
        // 開いたとき・言語を切り替えたときに呼ぶ。索引を先に読み始め、欄の今の字で引き直す
        refresh() {
            loadIndex().catch(() => {});
            void run();
        },
        input,
    };
}
