// サイト内を探す。手元で作った索引を、ブラウザで部分一致で引く。外のサービスには何も送らない。
// 索引は二つ（作るのは pd/scripts/build-search-index.py）：
// - 題・見出し・概要（src/content/search-index.json）。窓を開いたときに読む。重みは 題 ＞ 見出し ＞ 概要
// - 本文（src/content/search-body/<b>.json。ページごとに一つ、節〔見出しの id〕ごとの字）。欄に字が入ってから、
//   要るページの分だけ順に読み、読めた分から結果に足す。HOME の初めの読み込みでは読まない
// 結果は、題・見出しの当たりを先に、本文の当たりをその後に並べる。本文の当たりには、当たった所の前後の文を短く添え、
// 押すとその節へ飛ぶ。空白で区切った言葉は、すべてを含むものだけを出す（AND）。多いときは「さらに見る」で足す。
// 使い方：欄（input[data-site-find-input]）・結果の並び（[data-site-find-results]）・件数の知らせ（[data-site-find-status]）を
// 一つの囲みに置き、createSiteFind({ root }) を呼ぶ。HOME はモーダル #find-modal の中に置く。どのページでも同じ形で置ける。
const INDEX_URL = new URL('../content/search-index.json', import.meta.url);
const BODY_BASE = new URL('../content/search-body/', import.meta.url);
const SITE_ROOT = new URL('../../', import.meta.url);
const PAGE_SIZE = { meta: 10, body: 10 };
const MORE_STEP = 20;
const BODY_CONCURRENCY = 6;
const WEIGHT = { title: 10, titleStart: 5, heading: 4, text: 1 };

const STRINGS = {
    ja: {
        empty: '', // 欄の下の一文（find.note）が説明するので、空のときは何も出さない
        none: '見つかりませんでした。言葉を短くするか、別の言い方で試してください。',
        count: (meta, body) => `題・見出し ${meta} 件・本文 ${body} 件`,
        reading: (done, all) => `（本文を読み込み中 ${done}/${all}）`,
        loading: '索引を読み込んでいます…',
        failed: '索引を読み込めませんでした。',
        bodyFailed: '（読み込めなかったページの本文は含みません）',
        section: '節：',
        metaGroup: '題・見出し',
        bodyGroup: '本文',
        more: (n) => `さらに見る（残り ${n} 件）`,
    },
    en: {
        empty: '',
        none: 'No results. Try a shorter word or a different phrase.',
        count: (meta, body) => `Titles and headings: ${meta} · Text: ${body}`,
        reading: (done, all) => ` (loading text ${done}/${all})`,
        loading: 'Loading the index…',
        failed: 'Could not load the index.',
        bodyFailed: ' (pages whose text could not be loaded are left out)',
        section: 'Section: ',
        metaGroup: 'Titles and headings',
        bodyGroup: 'Text',
        more: (n) => `Show more (${n} left)`,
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

function termsOf(query) {
    return (query || '').split(/[\s　]+/).map(normalize).filter(Boolean);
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

// ---- 本文の索引：ページごとのファイルを、要るときに順に読む ----------------------------------

const bodies = new Map(); // b → { state: 'loading' | 'ok' | 'failed', sections }
const bodyListeners = new Set();
let bodyQueue = [];
let bodyActive = 0;

function pumpBodies() {
    while (bodyActive < BODY_CONCURRENCY && bodyQueue.length) {
        const page = bodyQueue.shift();
        const entry = bodies.get(page.b);
        if (!entry || entry.state !== 'queued') continue;
        entry.state = 'loading';
        bodyActive += 1;
        fetch(new URL(`${page.b}.json`, BODY_BASE))
            .then((res) => {
                if (!res.ok) throw new Error(`HTTP ${res.status}`);
                return res.json();
            })
            .then((data) => {
                entry.sections = (data.s || []).map(([id, head, text]) => ({ id, head, text, nt: normalize(text) }));
                entry.state = 'ok';
            })
            .catch((error) => {
                console.warn('site-find: body failed', page.b, error);
                entry.state = 'failed';
            })
            .finally(() => {
                bodyActive -= 1;
                bodyListeners.forEach((fn) => fn());
                pumpBodies();
            });
    }
}

// 今の画面で探すページの本文を、まだなら読み始める。英語の画面では英語版を先に読む
function requestBodies(pages) {
    const wanted = pages.filter((p) => p.b && !bodies.has(p.b));
    wanted.forEach((p) => bodies.set(p.b, { state: 'queued', sections: null }));
    bodyQueue = bodyQueue.concat(wanted);
    pumpBodies();
}

function pagesFor(pages, lang) {
    const list = lang === 'ja' ? pages.filter((p) => p.l !== 'en') : pages.slice();
    if (lang === 'en') list.sort((a, b) => (b.l === 'en') - (a.l === 'en'));
    return list;
}

function bodyProgress(pages) {
    let done = 0;
    let failed = 0;
    pages.forEach((p) => {
        const s = bodies.get(p.b)?.state;
        if (s === 'ok' || s === 'failed') done += 1;
        if (s === 'failed') failed += 1;
    });
    return { done, failed, all: pages.length };
}

// ---- 引く ----------------------------------------------------------------------------

export function searchPages(pages, query, lang = 'ja') {
    const terms = termsOf(query);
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

function countIn(haystack, term, cap = 5) {
    let n = 0;
    let i = haystack.indexOf(term);
    while (i >= 0 && n < cap) {
        n += 1;
        i = haystack.indexOf(term, i + term.length);
    }
    return n;
}

// 本文の当たり。一つの節がすべての言葉を含めば、その節を出す。どの節もすべては含まないが、ページの題・見出し・
// 概要・本文を合わせればすべてを含むときは、いちばん多くの言葉を含む節を一つだけ出す。
// 題・見出しの当たりで既に指している節は出さない。ページの並びは当たりの強さで、各ページの一つめの節を先に並べ、
// 二つめはその後に回す（一つのページで結果が埋まらないように）。
export function searchBodies(pages, bodyMap, query, lang = 'ja', metaHits = []) {
    const terms = termsOf(query);
    if (!terms.length) return [];
    const shown = new Set(metaHits.map((h) => `${h.page.u}#${h.heading ? h.heading[1] : ''}`));
    const perPage = [];
    for (const page of pages) {
        if (lang === 'ja' && page.l === 'en') continue;
        const body = bodyMap.get(page.b);
        if (!body || !body.sections) continue;
        const metaText = page.nt + page.nx + page.nh.join('');
        const full = [];
        let partial = null;
        const covered = new Set(terms.filter((t) => metaText.includes(t)));
        for (const sec of body.sections) {
            let n = 0;
            let score = 0;
            for (const term of terms) {
                const c = countIn(sec.nt, term);
                if (c) { n += 1; score += c; covered.add(term); }
            }
            if (!n) continue;
            const hit = { page, section: sec, score, n };
            if (n === terms.length) full.push(hit);
            else if (!partial || n > partial.n || (n === partial.n && score > partial.score)) partial = hit;
        }
        let list = full;
        if (!list.length && partial && covered.size === terms.length) list = [partial];
        list = list.filter((h) => !shown.has(`${page.u}#${h.section.id}`));
        if (!list.length) continue;
        list.sort((a, b) => b.score - a.score);
        const boost = lang === 'en' && page.l === 'en' ? 100 : 0;
        perPage.push({ best: list[0].score + boost, list });
    }
    perPage.sort((a, b) => b.best - a.best);
    const out = [];
    for (let rank = 0; perPage.some((p) => p.list.length > rank); rank += 1) {
        perPage.forEach((p) => { if (p.list[rank]) out.push(p.list[rank]); });
    }
    return out;
}

// 当たった所の前後の文を短く切り出す。字の並びは正規化の前のまま
function snippetOf(text, terms) {
    const chars = [...text];
    let norm = '';
    const at = []; // 正規化した字の位置 → 元の字の位置
    chars.forEach((c, i) => {
        const n = normalize(c);
        for (let k = 0; k < n.length; k += 1) at.push(i);
        norm += n;
    });
    let pos = -1;
    let len = 0;
    for (const term of terms) {
        const i = norm.indexOf(term);
        if (i >= 0 && (pos < 0 || i < pos)) { pos = i; len = term.length; }
    }
    if (pos < 0) return chars.slice(0, 90).join('') + (chars.length > 90 ? '…' : '');
    const from = at[pos];
    const to = at[Math.min(pos + len, at.length) - 1] + 1;
    const isEnd = (c) => /[。．！？!?]/.test(c);
    let start = from;
    while (start > 0 && from - start < 40 && !isEnd(chars[start - 1])) start -= 1;
    let end = to;
    while (end < chars.length && end - to < 70 && !isEnd(chars[end - 1])) end += 1;
    // 英字の語の途中で切らない（切り口が英字の語の中なら、手前の空白まで戻す）
    const latin = (c) => /[A-Za-z0-9À-ž'’-]/.test(c || '');
    if (start > 0 && latin(chars[start]) && latin(chars[start - 1])) {
        let s = start;
        while (s < from && chars[s] !== ' ') s += 1;
        if (s < from) start = s + 1;
    }
    if (end < chars.length && latin(chars[end - 1]) && latin(chars[end])) {
        let e = end;
        while (e > to && chars[e - 1] !== ' ') e -= 1;
        if (e > to) end = e - 1;
    }
    const head = start > 0 && !isEnd(chars[start - 1]) ? '…' : '';
    const tail = end < chars.length && !isEnd(chars[end - 1]) ? '…' : '';
    return head + chars.slice(start, end).join('').trim() + tail;
}

function hrefOf(page, id) {
    const url = new URL(page.u, SITE_ROOT);
    if (id) url.hash = id;
    return url.href;
}

// 字のうち、問いの語に当たる所を <mark> で示す（字は textContent で入れる）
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
    let lastQuery = null;
    let limit = { ...PAGE_SIZE };
    let rerenderPending = false;

    function setStatus(text) {
        status.textContent = text;
    }

    function link(page, id, terms, heading, descText, isBody) {
        const t = STRINGS[currentLang()];
        const li = document.createElement('li');
        li.className = 'site-find__item';
        const a = document.createElement('a');
        a.className = 'site-find__link';
        a.href = hrefOf(page, id);
        const title = document.createElement('span');
        title.className = 'site-find__title';
        appendMarked(title, page.t, terms);
        a.append(title);
        if (heading) {
            const sec = document.createElement('span');
            sec.className = 'site-find__section';
            sec.append(t.section);
            appendMarked(sec, heading, terms);
            a.append(sec);
        }
        const desc = document.createElement('span');
        desc.className = isBody ? 'site-find__desc site-find__snippet' : 'site-find__desc';
        if (isBody) appendMarked(desc, descText, terms);
        else desc.textContent = descText;
        a.append(desc);
        li.append(a);
        return li;
    }

    function group(label, hits, key, makeItem) {
        if (!hits.length) return;
        const t = STRINGS[currentLang()];
        const head = document.createElement('li');
        head.className = 'site-find__group';
        head.textContent = label;
        list.append(head);
        hits.slice(0, limit[key]).forEach((hit) => list.append(makeItem(hit)));
        const rest = hits.length - limit[key];
        if (rest > 0) {
            const li = document.createElement('li');
            li.className = 'site-find__more-item';
            const btn = document.createElement('button');
            btn.type = 'button';
            btn.className = 'site-find__more';
            btn.textContent = t.more(rest);
            btn.addEventListener('click', () => {
                const index = Array.from(list.querySelectorAll('a, button')).indexOf(btn);
                limit[key] += MORE_STEP;
                void run({ keepLimit: true }).then(() => {
                    // 足した最初の結果へフォーカスを移す（押したボタンの位置にあったもの）
                    const items = Array.from(list.querySelectorAll('a, button'));
                    items[Math.min(index, items.length - 1)]?.focus();
                });
            });
            li.append(btn);
            list.append(li);
        }
    }

    function render(metaHits, bodyHits, terms) {
        const t = STRINGS[currentLang()];
        list.replaceChildren();
        group(t.metaGroup, metaHits, 'meta', (hit) => link(
            hit.page, hit.heading && hit.heading[1], terms, hit.heading && hit.heading[0], firstSentence(hit.page.x), false,
        ));
        group(t.bodyGroup, bodyHits, 'body', (hit) => link(
            hit.page, hit.section.id, terms, hit.section.head, snippetOf(hit.section.text, terms), true,
        ));
        list.hidden = metaHits.length + bodyHits.length === 0;
    }

    async function run({ keepLimit = false } = {}) {
        const mine = ++seq;
        const lang = currentLang();
        const t = STRINGS[lang];
        const query = input.value;
        const terms = termsOf(query);
        if (!keepLimit && query !== lastQuery) limit = { ...PAGE_SIZE };
        lastQuery = query;
        if (!terms.length) {
            list.replaceChildren();
            list.hidden = true;
            setStatus(t.empty);
            return;
        }
        let pages;
        try {
            if (!indexPromise) setStatus(t.loading);
            pages = await loadIndex();
        } catch (error) {
            console.warn('site-find: index failed', error);
            if (mine === seq) setStatus(t.failed);
            return;
        }
        if (mine !== seq) return;
        const scope = pagesFor(pages, lang);
        requestBodies(scope);
        const metaHits = searchPages(pages, query, lang);
        const bodyHits = searchBodies(scope, bodies, query, lang, metaHits);
        render(metaHits, bodyHits, terms);
        const progress = bodyProgress(scope);
        let text = metaHits.length + bodyHits.length ? t.count(metaHits.length, bodyHits.length) : t.none;
        if (progress.done < progress.all) text += t.reading(progress.done, progress.all);
        else if (progress.failed) text += t.bodyFailed;
        setStatus(text);
    }

    // 本文のファイルが読めるたびに、引き直す（まとめて一度に）。結果へフォーカスがある間は並びを動かさない
    bodyListeners.add(() => {
        if (rerenderPending || !input.value.trim()) return;
        rerenderPending = true;
        setTimeout(() => {
            rerenderPending = false;
            if (list.contains(document.activeElement)) return;
            void run({ keepLimit: true });
        }, 120);
    });

    input.addEventListener('input', () => {
        clearTimeout(timer);
        timer = setTimeout(run, 80);
    });
    // Enter は先頭の結果を開く。↓ で結果へ、結果の中は ↑↓ で移り、先頭で ↑ を押すと欄へ戻る
    input.addEventListener('keydown', (event) => {
        if (event.isComposing) return;
        const links = Array.from(list.querySelectorAll('a, button'));
        if (event.key === 'ArrowDown' && links.length) {
            event.preventDefault();
            links[0].focus();
        } else if (event.key === 'Enter') {
            event.preventDefault();
            const first = list.querySelector('a');
            if (first) first.click();
        }
    });
    list.addEventListener('keydown', (event) => {
        const links = Array.from(list.querySelectorAll('a, button'));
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
        // 開いたとき・言語を切り替えたときに呼ぶ。題・見出しの索引を先に読み始め、欄の今の字で引き直す。
        // 本文の索引は、欄に字があるときだけ読む
        refresh() {
            loadIndex().catch(() => {});
            void run({ keepLimit: true });
        },
        input,
    };
}
