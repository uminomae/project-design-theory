// reader-state-figure.js — 「心の状態遷移を描く」のページの動き（2026-12-31）。
// 開発の区分：② 道具の、画面の動き（docs/state-transition-map.md）。
// 入れた物語に頼む文を付けたリンクで、claude.ai を開く。返った値（JSON）を受け取り、図の部品（state-figure.js）で描く。
// 画面には文章を出さず、説明は i の窓（#sf-help）に置く。サイトは何も受け取らない。Claude を呼ぶのは、読む人が claude.ai で送ったときだけ。HTML は pd/scripts/state_figure_markup.py が組む。
import { check, draw, drawNarrow, hasTouch, missingQuotes, tidy } from './state-figure.js';
import { drawTouch } from './state-figure-touch.js';
import { toCsv, toXlsx, toCjml } from './state-figure-export.js';

const $ = (id) => document.getElementById(`sf-${id}`);
const story = $('story'), zoom = $('zoom'), help = $('help'), small = matchMedia('(max-width: 700px)');
const wide = (d) => (hasTouch(d) ? drawTouch : draw)(d);   // 接点があるときは、二段の図
const fit = (d) => (small.matches ? drawNarrow : wide)(d);   // 受け取った字は、部品の中で全部エスケープしている
const say = (id, s, bad = false) => { $(id).textContent = s; $(id).classList.toggle('is-bad', bad); };

// 二つのボタンは、いつも両方出しておく。次に押すほうだけ、色を付ける
const main = (id) => { for (const b of ['ask', 'draw']) $(b).classList.toggle('is-primary', b === id); };

const URL_IN = /https?:\/\/[^\s<>「」（）]+/;
const FROM_URL = 'Open this URL and read it to the end; what is written there is the story. If it is a guide page (such as an Aozora Bunko card), go on from there to the full text. Do not use memory or another page found by search instead.';
const NEW = 'https://claude.ai/new';
const URL_MAX = 11700;   // この長さのリンクで、終わりまで届いた（pd/scripts/ask_claude_markup.py）。日本語は一字が九字分になるので、頼む文は英語
const FIX = (bad) => `次の所が、図に描けません。値の読みは変えず、形を直して、JSON の全体を返してください。囚われの動きが合わないときは、文章に戻って読み直してください。\n- ${bad.join('\n- ')}`;
// URL に作品の題を添えただけのときに、URL を読む先と見る。文章の中に URL が混じるときは、文章のほうを読む
const urlOf = (text) => (text.replace(URL_IN, '').trim().length <= 60 ? text.match(URL_IN)?.[0] : undefined);

// スマートフォンでは、Claude へ移っているあいだに、この画面が読み直されることがある。同じタブの中だけに覚えておく
const keep = (o) => { try { if (o) sessionStorage.setItem('sf', JSON.stringify(o)); else sessionStorage.removeItem('sf'); } catch { /* 覚えられない画面では、覚えない */ } };
const kept = () => { try { return JSON.parse(sessionStorage.getItem('sf')); } catch { return null; } };

// 動きを試すだけの人のために、押すと物語が一つ入る。書いたものを消さないよう、欄が空のときだけ見せる（state-figure.css）
$('fill').addEventListener('click', () => {
    story.value = $('fill').dataset.text;
    story.dispatchEvent(new Event('input'));
    $('ask').focus({ preventScroll: true });
});

let fixing = null;   // 図に描けない値が返ったとき、次に送る「直しを頼む文」

// 押したその場で写す。待ってから写すと、Claude を開いた画面に移ったあとで断られる
function copy(text) {
    const box = $('asktext'), from = document.activeElement;
    box.value = text;
    box.hidden = false;
    box.select();
    const ok = document.execCommand('copy');
    if (ok) { box.hidden = true; from?.focus({ preventScroll: true }); }
    return ok;
}

// 頼む文と物語を入れたリンクで開き、貼る手間を無くす。長い文章でリンクに収まらないときだけ、文章をコピーして、貼ってもらう
$('ask').addEventListener('click', (event) => {
    event.stopPropagation();   // リンクには入れた文章が入る。アクセス解析（GA4 の外部クリックの計測）が document で拾って送るので、そこまで届かせない
    const text = story.value.trim();
    if (!text && !fixing) {
        event.preventDefault();
        say('asksay', '物語を入れてください。', true);
        story.focus();
        return;
    }
    main('draw');
    if (fixing) {   // 直しは、値を返した同じチャットでないと頼めないので、新しいチャットは開かない
        event.preventDefault();
        return copy(fixing) ? say('asksay', '直しを頼む文をコピーしました。さっきのチャットに貼ってください。') : say('asksay', '下の文をコピーして、さっきのチャットに貼ってください。', true);
    }
    const url = urlOf(text), prompt = asked();
    const link = (s) => `${NEW}?q=${encodeURIComponent(s)}`;
    const body = url ? `${FROM_URL}\n${url}` : text;
    const whole = link(`${prompt}\n${body}`), fits = whole.length <= URL_MAX;
    $('ask').href = fits ? whole : link(`${prompt}\n`);
    keep({ story: text, touch: $('touch').checked });
    if (fits) { $('asktext').hidden = true; return say('asksay', ''); }
    if (copy(body)) return say('asksay', '長いので、文章をコピーしました。Claude の入力欄の終わりに貼ってください。');
    say('asksay', '長いので、下の文をコピーして、Claude の入力欄の終わりに貼ってください。', true);
});
// 「やりとり・接点も読む」（はじめから選んである）のときは、接点の読み取り方を足した、別の頼む文を渡す
const asked = () => $($('touch').checked ? 'prompt-touch' : 'prompt').textContent;
for (const box of [story, $('touch')]) box.addEventListener('input', () => { fixing = null; say('asksay', ''); main('ask'); });

const parse = (s) => { try { return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); } catch { return null; } };

function receive(raw) {
    if (raw.trim() === story.value.trim() || ['prompt', 'prompt-touch'].some((id) => raw.trim().startsWith($(id).textContent.slice(0, 20)))) return say('drawsay', 'まだ、頼む文のままです。Claude の回答をコピーしてください。', true);
    let d = parse(raw);
    if (!d || typeof d !== 'object') return say('drawsay', '回答を読み取れません。{ から } までをコピーしてください。', true);
    if (d.描けない) return say('drawsay', `Claude の回答：${d.描けない}`, true);
    const tidied = tidy(d), bad = check(d = tidied.d);
    if (bad.length) {
        fixing = FIX(bad);
        main('ask');
        return say('drawsay', `描けません（${bad[0]}）。もう一度「Claude に読ませる」を押すと、直しを頼めます。`, true);
    }
    fixing = null;
    const text = story.value.trim(), unseen = !text || urlOf(text), lost = unseen ? [] : missingQuotes(d, text);
    say('asksay', '');
    const quotes = lost.length ? `文章に見つからない引用：「${lost.join('」「')}」` : unseen ? '引用は、元の文章と照らしていません。' : '';
    say('drawsay', [...tidied.notes, quotes].filter(Boolean).join(' '), Boolean(lost.length));
    $('back').value = '';   // 空にして、案内の字に戻す。次の回答を、そのまま貼れる
    $('asktext').hidden = true;
    main('ask');
    keep({ story: text, touch: $('touch').checked, value: d });
    show(d);
}

let shown = null, zoomed = null;
function show(d) {
    shown = d;
    $('fig').innerHTML = fit(d);
    $('ghost').style.display = 'none';
    $('tools').hidden = false;
    $('cjml').hidden = !toCjml(d);   // 接点が足りない図は、CJML のデータ形式に合わない
    $('stage').focus({ preventScroll: true });
    $('stage').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: small.matches ? 'start' : 'nearest' });
}

$('draw').addEventListener('click', async () => {
    const typed = $('back').value.trim();
    if (typed) return receive(typed);
    try {
        receive(await navigator.clipboard.readText());
    } catch {
        say('drawsay', 'Claude の回答を、上の欄に貼り付けてください。');
        $('back').focus();
    }
});
// 欄の外に貼り付けたときも、回答として受け取る
document.addEventListener('paste', (event) => {
    if (event.target.closest?.('textarea, input, dialog, [contenteditable]')) return;
    const text = event.clipboardData?.getData('text') ?? '';
    if (text.includes('{')) receive(text);
});
$('back').addEventListener('focus', () => $('back').select());
$('back').addEventListener('input', () => { if ($('back').value.trim()) receive($('back').value); else say('drawsay', ''); });

function open(d, title) {
    zoomed = d;
    $('zoomfig').innerHTML = fit(d);
    zoom.setAttribute('aria-label', title);
    zoom.showModal();
    zoom.scrollTop = 0;
}
$('big').addEventListener('click', () => open(shown, `${shown.人}の心の状態遷移`));
function save(body, type, ext) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([body], { type }));
    a.download = `${shown.人}の心の状態遷移.${ext}`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
}
/** 図を、2 倍の大きさの PNG にする。描くのは、この画面の中だけ */
async function png(svg) {
    const [, , w, h] = svg.match(/viewBox="([^"]+)"/)[1].split(/\s+/).map(Number), url = URL.createObjectURL(new Blob([svg.replace('<svg ', `<svg width="${w}" height="${h}" `)], { type: 'image/svg+xml' }));
    try {
        const img = new Image();
        img.src = url;
        await img.decode();
        const c = Object.assign(document.createElement('canvas'), { width: w * 2, height: h * 2 }), g = c.getContext('2d');
        g.fillStyle = '#fff';
        g.fillRect(0, 0, c.width, c.height);
        g.drawImage(img, 0, 0, c.width, c.height);
        return await new Promise((done) => c.toBlob(done, 'image/png'));
    } finally { URL.revokeObjectURL(url); }
}
// ダウンロードの一覧は、選んだとき・外を押したとき・Esc で閉じる
const menu = $('menu');
document.addEventListener('click', (event) => { if (!event.target.closest('#sf-menu summary')) menu.open = false; });
menu.addEventListener('keydown', (event) => { if (event.key === 'Escape') { menu.open = false; menu.firstElementChild.focus(); } });
$('png').addEventListener('click', async () => save(await png(fit(shown)), 'image/png', 'png'));
$('save').addEventListener('click', () => save(fit(shown), 'image/svg+xml', 'svg'));
$('xlsx').addEventListener('click', () => save(toXlsx(shown), 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet', 'xlsx'));
$('csv').addEventListener('click', () => save(toCsv(shown), 'text/csv', 'csv'));
$('cjml').addEventListener('click', () => save(toCjml(shown), 'application/xml', 'xml'));
$('reset').addEventListener('click', () => {
    keep(null);
    shown = fixing = null;
    story.value = $('back').value = $('fig').textContent = '';
    say('asksay', '');
    say('drawsay', '');
    for (const id of ['tools', 'asktext']) $(id).hidden = true;
    $('ghost').style.display = '';
    main('ask');
    story.focus();
});
$('info').addEventListener('click', () => { help.showModal(); help.scrollTop = 0; });
for (const box of [zoom, help]) {
    box.addEventListener('click', (event) => { if (event.target === box || event.target.closest('[data-close]')) box.close(); });
}
zoom.addEventListener('close', () => { if (!zoom.open) { zoomed = null; $('zoomfig').textContent = ''; } });   // 閉じてすぐ開き直したときは、消さない
small.addEventListener('change', () => { if (shown) $('fig').innerHTML = fit(shown); if (zoomed) $('zoomfig').innerHTML = fit(zoomed); });

// 見本。同じ物語を、接点を読んだ図と、読まない図の二段に並べる。描いた図と取り違えないよう、小さな絵で並べ、図は窓の中だけで見せる
const samples = JSON.parse($('data').textContent);
const plain = (d) => ({ ...d, 場面: d.場面.map(({ 接点, ...s }) => s) });
for (const [row, pick, high, named] of [['やりとり・接点も読む（CJML形式）', (d) => d, 800, true], ['心の状態だけ', plain, 520, false]]) {
    const box = Object.assign(document.createElement('div'), { className: 'sf-samples' });
    box.append(Object.assign(document.createElement('p'), { textContent: row }));
    samples.forEach(({ label, title, data }) => {
        const d = pick(data), name = `${label}（${row}）`;
        const b = Object.assign(document.createElement('button'), { type: 'button', className: 'sf-thumb', title: title ? `${name}。${title}` : name });
        b.innerHTML = `<i aria-hidden="true">${wide(d)}</i>${named ? '<span></span>' : ''}`;   // 作品の名は、上の段だけに出す
        b.setAttribute('aria-label', name);
        const svg = b.querySelector('svg');
        svg.setAttribute('viewBox', `${svg.viewBox.baseVal.width - 590} 26 580 ${high}`);   // 小さくても形が見えるよう、終わりの丸と目標の所だけを切り取る
        if (named) b.lastChild.textContent = label;
        b.addEventListener('click', () => open(d, name));
        box.append(b);
    });
    $('samples').append(box);
}
$('off').hidden = true;
$('tool').hidden = false;

const last = kept();
if (last) {
    story.value = last.story ?? '';
    $('touch').checked = last.touch !== false;   // はじめから選んである。外したときだけ、外したまま戻す
    if (last.value && !check(last.value).length) show(last.value); else main('draw');
}
// 説明の章を指すリンクで来たときは、窓を開いて、その章を見せる
const goal = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
if (goal && help.contains(goal)) {
    help.showModal();
    if (goal.matches('details')) goal.open = true;
    goal.scrollIntoView();
}
