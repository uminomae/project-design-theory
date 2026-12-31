// reader-state-figure.js — 「心の状態遷移を描く」のページの動き（2026-12-31）。
// 入れた物語に頼む文を付けてコピーし、claude.ai を開く。返った値（JSON）を受け取り、図の部品（state-figure.js）で描く。
// 画面には文章を出さず、説明は i の窓（#sf-help）に置く。サイトは何も受け取らない。Claude を呼ぶのは、読む人が claude.ai で送ったときだけ。HTML は pd/scripts/state_figure_markup.py が組む。
import { check, draw, drawNarrow, missingQuotes } from './state-figure.js';

const $ = (id) => document.getElementById(`sf-${id}`);
const story = $('story'), zoom = $('zoom'), help = $('help'), small = matchMedia('(max-width: 700px)');
const fit = (d) => (small.matches ? drawNarrow : draw)(d);   // 受け取った字は、部品の中で全部エスケープしている
const say = (id, s, bad = false) => { $(id).textContent = s; $(id).classList.toggle('is-bad', bad); };

const URL_IN = /https?:\/\/[^\s<>「」（）]+/;
const FROM_URL = `次の URL を開いて、そこに書かれている文章を終わりまで読み、それを【読む文章】とする。作品の案内のページ（青空文庫の図書カードなど）なら、そこから本文のページへ進んで読む。覚えていることや、検索で見つけた別のページで代えない。開けないとき、文章が終わりまで読めないときは、{"描けない":"わけを一文で"} だけを返す。`;
const IN_CHAT = '【返し方】JSON は、そのままコピーできるよう、コードブロックに一つだけ入れる。';
const FIX = (bad) => `次の所が、図に描けません。値の読みは変えず、形を直して、JSON の全体を返してください。囚われの動きが合わないときは、文章に戻って読み直してください。\n- ${bad.join('\n- ')}`;
const urlOf = (text) => (text.length < 400 ? text.match(URL_IN)?.[0] : undefined);   // 短い書き込みの中の URL は、読む先と見る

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

$('ask').addEventListener('click', (event) => {
    const text = story.value.trim();
    if (!text && !fixing) {
        event.preventDefault();
        say('asksay', '物語を入れてください。', true);
        story.focus();
        return;
    }
    const url = urlOf(text), prompt = $('prompt').textContent;
    const ask = fixing ?? `${prompt}\n${url ? `${FROM_URL}\n${url}` : text}\n\n${IN_CHAT}`;
    $('next').hidden = false;
    $('ask').classList.remove('is-primary');
    if (copy(ask)) {
        keep({ story: text });
        return say('asksay', fixing ? '同じチャットに貼ってください。' : '');
    }
    event.preventDefault();
    say('asksay', 'コピーできませんでした。下の文をコピーして、claude.ai に貼ってください。', true);
});
story.addEventListener('input', () => { fixing = null; say('asksay', ''); $('ask').classList.add('is-primary'); });

const parse = (s) => { try { return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); } catch { return null; } };

function receive(raw) {
    if (raw.trim().startsWith($('prompt').textContent.slice(0, 30))) return say('drawsay', 'まだ、頼む文のままです。Claude の返事をコピーしてください。', true);
    const d = parse(raw);
    if (!d || typeof d !== 'object') return say('drawsay', '返事を読み取れません。{ から } までをコピーしてください。', true);
    if (d.描けない) return say('drawsay', `Claude の返事：${d.描けない}`, true);
    const bad = check(d);
    if (bad.length) {
        fixing = FIX(bad);
        $('ask').classList.add('is-primary');
        return say('drawsay', `描けません（${bad[0]}）。もう一度「Claude に読ませる」を押すと、直しを頼めます。`, true);
    }
    fixing = null;
    const text = story.value.trim(), lost = text && !urlOf(text) ? missingQuotes(d, text) : [];
    say('asksay', '');
    say('drawsay', lost.length ? `文章に見つからない引用：「${lost.join('」「')}」` : '', Boolean(lost.length));
    $('back').hidden = $('asktext').hidden = true;
    $('next').hidden = !lost.length;   // 描けたら、手順をしまう
    $('ask').classList.add('is-primary');
    keep({ story: text, value: d });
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
    const typed = $('back').value.trim();
    if (typed) return receive(typed);
    try {
        receive(await navigator.clipboard.readText());
    } catch {
        say('drawsay', '');
        $('back').hidden = false;
        $('back').focus();
    }
});
// 欄の外に貼り付けたときも、返事として受け取る
document.addEventListener('paste', (event) => {
    if (event.target.closest?.('textarea, input, dialog, [contenteditable]')) return;
    const text = event.clipboardData?.getData('text') ?? '';
    if (text.includes('{')) { $('next').hidden = false; receive(text); }
});
$('back').addEventListener('input', () => { if ($('back').value.trim()) receive($('back').value); else say('drawsay', ''); });

function open(d, title) {
    zoomed = d;
    $('zoomfig').innerHTML = fit(d);
    $('zoomcap').textContent = title;
    zoom.showModal();
    zoom.scrollTop = 0;
}
$('big').addEventListener('click', () => open(shown, `${shown.人}の心の状態遷移`));
$('save').addEventListener('click', () => {
    const a = document.createElement('a');
    a.href = URL.createObjectURL(new Blob([fit(shown)], { type: 'image/svg+xml' }));
    a.download = `${shown.人}の心の状態遷移.svg`;
    a.click();
    setTimeout(() => URL.revokeObjectURL(a.href), 1000);
});
$('reset').addEventListener('click', () => {
    keep(null);
    shown = fixing = null;
    story.value = $('back').value = $('fig').textContent = '';
    say('asksay', '');
    say('drawsay', '');
    for (const id of ['next', 'tools', 'back', 'asktext']) $(id).hidden = true;
    $('ghost').style.display = '';
    $('ask').classList.add('is-primary');
    story.focus();
});
$('info').addEventListener('click', () => { help.showModal(); help.scrollTop = 0; });
for (const box of [zoom, help]) {
    box.addEventListener('click', (event) => { if (event.target === box || event.target.closest('[data-close]')) box.close(); });
}
zoom.addEventListener('close', () => { if (!zoom.open) { zoomed = null; $('zoomfig').textContent = ''; } });   // 閉じてすぐ開き直したときは、消さない
small.addEventListener('change', () => { if (shown) $('fig').innerHTML = fit(shown); if (zoomed) $('zoomfig').innerHTML = fit(zoomed); });

// 見本。描いた図と取り違えないよう、小さな絵で並べ、図は窓の中だけで見せる
JSON.parse($('data').textContent).forEach(({ label, title, data }) => {
    const b = Object.assign(document.createElement('button'), { type: 'button', className: 'sf-thumb', title });
    b.innerHTML = `<i aria-hidden="true">${draw(data)}</i><span></span>`;
    b.querySelector('svg').setAttribute('viewBox', '690 26 580 520');   // 小さくても形が見えるよう、終わりの丸と目標の所だけを切り取る
    b.lastChild.textContent = label;
    b.addEventListener('click', () => open(data, label));
    $('samples').append(b);
});
$('off').hidden = true;
$('tool').hidden = false;

const last = kept();
if (last) {
    story.value = last.story ?? '';
    if (last.value && !check(last.value).length) show(last.value); else $('next').hidden = false;
}
// 説明の章を指すリンクで来たときは、窓を開いて、その章を見せる
const goal = location.hash.length > 1 && document.getElementById(decodeURIComponent(location.hash.slice(1)));
if (goal && help.contains(goal)) {
    help.showModal();
    if (goal.matches('details')) goal.open = true;
    goal.scrollIntoView();
}
