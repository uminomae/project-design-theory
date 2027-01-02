// reader-creation-figure.js — 「創造の現状分析を描く」のページの動き（2027-01-01）。
// 入れた文章に頼む文を付けたリンクで、claude.ai を開く。返った値（JSON）を受け取り、図の部品（creation-figure.js）で描く。
// サイトは何も受け取らない。Claude を呼ぶのは、読む人が claude.ai で送ったときだけ。頼む文と見本は pd/scripts/creation_prompt.py が HTML に入れる。
import { check, draw, drawNarrow, missingQuotes, titleOf } from './creation-figure.js';
import { compare } from './creation-canon.js';

const $ = (id) => document.getElementById(`sf-${id}`);
const story = $('story'), range = $('range'), zoom = $('zoom'), help = $('help'), small = matchMedia('(max-width: 700px)');
const fit = (d) => (small.matches ? drawNarrow : draw)(d);   // 受け取った字は、部品の中で全部エスケープしている
const say = (id, s, bad = false) => { $(id).textContent = s; $(id).classList.toggle('is-bad', bad); };
// 二つのボタンは、いつも両方出しておく。次に押すほうだけ、色を付ける
const main = (id) => { for (const b of ['ask', 'draw']) $(b).classList.toggle('is-primary', b === id); };

const URL_IN = /https?:\/\/[^\s<>「」（）]+/;
const FROM_URL = 'Open this URL and read it to the end; what is written there is the text. If it is a guide page (such as an Aozora Bunko card), go on from there to the full text. Do not use memory or another page found by search instead.';
const NEW = 'https://claude.ai/new';
const URL_MAX = 11700;   // この長さのリンクで、終わりまで届いた（pd/scripts/ask_claude_markup.py）
const FIX = (bad) => `次の所が、図に描けません。文章に戻って確かめ、そこだけを直して、JSON の全体を返してください。読めない段は、読めないままで構いません。\n- ${bad.join('\n- ')}`;
// URL に題を添えただけのときに、URL を読む先と見る。文章の中に URL が混じるときは、文章のほうを読む
const urlOf = (text) => (text.replace(URL_IN, '').trim().length <= 60 ? text.match(URL_IN)?.[0] : undefined);
const asked = () => $('prompt').textContent.trim().replace('{RANGE}', () => range.value.trim() || '(none)');

// 同じタブの中だけに覚えておく。Claude へ移っているあいだに、この画面が読み直されることがある
const keep = (o) => { try { if (o) sessionStorage.setItem('cf', JSON.stringify(o)); else sessionStorage.removeItem('cf'); } catch { /* 覚えられない画面では、覚えない */ } };
const kept = () => { try { return JSON.parse(sessionStorage.getItem('cf')); } catch { return null; } };
const typed = () => ({ story: story.value.trim(), range: range.value.trim() });

$('fill').addEventListener('click', () => {
    story.value = $('fill').dataset.text;
    story.dispatchEvent(new Event('input'));
    $('ask').focus({ preventScroll: true });
});

// 動かす前に、まず、渡す文の判定のルールが正本と同じかを確かめる。違うときだけ画面に出し、結果は i の窓にいつも書く
compare($('prompt').dataset.canon, $('prompt').dataset.stamp).then((r) => {
    $('canon').textContent = { 一致: '今の正本と同じです。', ずれ: '正本のほうが新しくなっています。', 不明: '正本を読めず、確かめられませんでした。' }[r];
    if (r === 'ずれ') { $('stale').textContent = '判定のルールが、正本より古い版です。読みが、今の決まりとずれることがあります。'; $('stale').hidden = false; }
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

$('ask').addEventListener('click', (event) => {
    event.stopPropagation();   // リンクには入れた文章が入る。アクセス解析が document で外部リンクのクリックを拾うので、そこまで届かせない
    const text = story.value.trim();
    if (!text && !fixing) {
        event.preventDefault();
        say('asksay', '文章か URL を入れてください。', true);
        story.focus();
        return;
    }
    main('draw');
    if (fixing) {   // 直しは、値を返した同じチャットでないと頼めないので、新しいチャットは開かない
        event.preventDefault();
        return copy(fixing) ? say('asksay', '直しを頼む文をコピーしました。さっきのチャットに貼ってください。') : say('asksay', '下の文をコピーして、さっきのチャットに貼ってください。', true);
    }
    const url = urlOf(text), link = (s) => `${NEW}?q=${encodeURIComponent(s)}`;
    const body = url ? `${FROM_URL}\n${url}` : text;
    const whole = link(`${asked()}\n${body}`), fits = whole.length <= URL_MAX;
    $('ask').href = fits ? whole : link(`${asked()}\n`);
    keep(typed());
    if (fits) { $('asktext').hidden = true; return say('asksay', ''); }
    if (copy(body)) return say('asksay', '長いので、文章をコピーしました。Claude の入力欄の終わりに貼ってください。');
    say('asksay', '長いので、下の文をコピーして、Claude の入力欄の終わりに貼ってください。', true);
});
for (const box of [story, range]) box.addEventListener('input', () => { fixing = null; say('asksay', ''); main('ask'); });

const parse = (s) => { try { return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); } catch { return null; } };

function receive(raw) {
    if (raw.trim() === story.value.trim() || raw.trim().startsWith($('prompt').textContent.trim().slice(0, 20))) return say('drawsay', 'まだ、頼む文のままです。Claude の回答をコピーしてください。', true);
    const d = parse(raw);
    if (!d || typeof d !== 'object') return say('drawsay', '回答を読み取れません。{ から } までをコピーしてください。', true);
    if (d.描けない) return say('drawsay', `Claude の回答：${d.描けない}`, true);
    const bad = check(d);
    if (bad.length) {
        fixing = FIX(bad);
        main('ask');
        return say('drawsay', `描けません（${bad[0]}）。もう一度「Claude に読ませる」を押すと、直しを頼めます。`, true);
    }
    fixing = null;
    const text = story.value.trim(), lost = text && !urlOf(text) ? missingQuotes(d, text) : [];
    say('asksay', '');
    say('drawsay', lost.length ? `文章に見つからない引用：「${lost.join('」「')}」` : '', Boolean(lost.length));
    $('back').value = '';
    $('asktext').hidden = true;
    main('ask');
    keep({ ...typed(), value: d });
    show(d);
}

let shown = null, zoomed = null;
function show(d) {
    shown = d;
    $('fig').innerHTML = fit(d);
    $('ghost').style.display = 'none';
    $('tools').hidden = false;
    $('stage').focus({ preventScroll: true });
    $('stage').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: small.matches ? 'start' : 'nearest' });
}

$('draw').addEventListener('click', async () => {
    const back = $('back').value.trim();
    if (back) return receive(back);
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
    zoom.scrollTop = $('zoomfig').scrollTop = 0;
}
$('big').addEventListener('click', () => open(shown, titleOf(shown)));
function save(body, type, ext) {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([body], { type }));
    a.download = `${titleOf(shown)}.${ext}`;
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
        const c = Object.assign(document.createElement('canvas'), { width: w * 2, height: h * 2 });
        c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
        return await new Promise((done) => c.toBlob(done, 'image/png'));
    } finally { URL.revokeObjectURL(url); }
}
const menu = $('menu');
document.addEventListener('click', (event) => { if (!event.target.closest('#sf-menu summary')) menu.open = false; });
menu.addEventListener('keydown', (event) => { if (event.key === 'Escape') { menu.open = false; menu.firstElementChild.focus(); } });
$('png').addEventListener('click', async () => save(await png(fit(shown)), 'image/png', 'png'));
$('save').addEventListener('click', () => save(fit(shown), 'image/svg+xml', 'svg'));
$('reset').addEventListener('click', () => {
    keep(null);
    shown = fixing = null;
    story.value = range.value = $('back').value = $('fig').textContent = '';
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
zoom.addEventListener('close', () => { if (!zoom.open) { zoomed = null; $('zoomfig').textContent = ''; } });
small.addEventListener('change', () => { if (shown) $('fig').innerHTML = fit(shown); if (zoomed) $('zoomfig').innerHTML = fit(zoomed); });

// 見本。描いた図と取り違えないよう、小さな絵で並べ、図は窓の中だけで見せる
for (const { label, title, data } of JSON.parse($('data').textContent)) {
    const b = Object.assign(document.createElement('button'), { type: 'button', className: 'sf-thumb', title: `${label}。${title}` });
    b.innerHTML = `<i aria-hidden="true">${draw(data)}</i><span></span>`;
    b.querySelector('svg').setAttribute('viewBox', '228 64 1040 657');   // 小さくても形が見えるよう、波から束までの上の所だけを切り取る
    b.lastChild.textContent = label;
    b.setAttribute('aria-label', `見本：${label}`);
    b.addEventListener('click', () => open(data, `見本：${label}`));
    $('samples').append(b);
}
$('off').hidden = true;
$('tool').hidden = false;

const last = kept();
if (last) {
    story.value = last.story ?? '';
    range.value = last.range ?? '';
    if (last.value && !check(last.value).length) show(last.value); else main('draw');
}
// 説明の章を指すリンクで来たときは、窓を開いて、その章を見せる
const goal = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
if (goal && help.contains(goal)) {
    help.showModal();
    if (goal.matches('details')) goal.open = true;
    goal.scrollIntoView();
}
