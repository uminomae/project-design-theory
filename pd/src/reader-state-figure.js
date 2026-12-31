// reader-state-figure.js — 「心の状態遷移を描く」のページの動き（2026-12-31）。
// 貼った物語に頼む文を付けてコピーし、claude.ai を開く。返った値（JSON）を受け取り、図の部品（state-figure.js）で描く。
// サイトは何も受け取らない。Claude を呼ぶのは、読む人が claude.ai で送ったときだけ。HTML は pd/scripts/state_figure_markup.py が組む。
import { check, draw, drawNarrow, missingQuotes } from './state-figure.js';

const $ = (id) => document.getElementById(`sf-${id}`);
const story = $('story'), zoom = $('zoom'), small = matchMedia('(max-width: 700px)');
const fit = (d) => (small.matches ? drawNarrow : draw)(d);   // 受け取った字は、部品の中で全部エスケープしている
const say = (id, s, bad = false) => { $(id).textContent = s; $(id).classList.toggle('is-bad', bad); };

const URL_IN = /https?:\/\/[^\s<>「」（）]+/;
const FROM_URL = `次の URL を開いて、そこに書かれている文章を終わりまで読み、それを【読む文章】とする。作品の案内のページ（青空文庫の図書カードなど）なら、そこから本文のページへ進んで読む。覚えていることや、検索で見つけた別のページで代えない。開けないとき、文章が終わりまで読めないときは、{"描けない":"わけを一文で"} だけを返す。`;
const IN_CHAT = '【返し方】JSON は、そのままコピーできるよう、コードブロックに一つだけ入れる。';
const FIX = (bad) => `次の所が、図に描けません。値の読みは変えず、形を直して、JSON の全体を返してください。囚われの動きが合わないときは、文章に戻って読み直してください。\n- ${bad.join('\n- ')}`;
const urlOf = (text) => (text.length < 400 ? text.match(URL_IN)?.[0] : undefined);   // 短い書き込みの中の URL は、読む先と見る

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
        say('asksay', '先に、物語の URL か文章を貼ってください。', true);
        story.focus();
        return;
    }
    const url = urlOf(text), prompt = $('prompt').textContent;
    const ask = fixing ?? `${prompt}\n${url ? `${FROM_URL}\n${url}` : text}\n\n${IN_CHAT}`;
    if (copy(ask)) return say('asksay', fixing ? '直しを頼む文をコピーしました。値を返したチャットに貼って、送ってください。' : 'コピーしました。開いた Claude に貼って、送ってください。1〜2 分で値が返ります。');
    event.preventDefault();
    say('asksay', 'コピーできませんでした。下の文を全部選んでコピーし、claude.ai に貼ってください。', true);
});
story.addEventListener('input', () => { fixing = null; say('asksay', ''); });

const parse = (s) => { try { return JSON.parse(s.slice(s.indexOf('{'), s.lastIndexOf('}') + 1)); } catch { return null; } };

function receive(raw) {
    const d = parse(raw);
    if (!d || typeof d !== 'object') return say('drawsay', '値を読み取れません。{ から } までを全部コピーしてから、もう一度押してください。', true);
    if (d.描けない) return say('drawsay', `Claude からの返事：${d.描けない}　物語の文章を 1 に貼って、もう一度試せます。`, true);
    const bad = check(d);
    if (bad.length) {
        fixing = FIX(bad);
        return say('drawsay', `このままでは図に描けません（${bad[0]}）。2 のボタンをもう一度押すと、直しを頼む文がコピーされます。`, true);
    }
    fixing = null;
    const text = story.value.trim(), lost = text && !urlOf(text) ? missingQuotes(d, text) : null;
    say('drawsay', lost === null ? '描きました。引用が元の文章にあるかは、確かめていません。'
        : lost.length ? `描きました。貼った文章に見つからない引用があります：「${lost.join('」「')}」` : '描きました。引用は、貼った文章にある字でした。', Boolean(lost?.length));
    show(d);
}

let shown = null, zoomed = null;
function show(d) {
    shown = d;
    $('fig').innerHTML = fit(d);
    $('cap').textContent = `${d.人}。くり返し出てくる問い：${d.問い}`;
    $('result').hidden = false;
    $('result').focus({ preventScroll: true });
    $('result').scrollIntoView({ behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth', block: 'start' });
}

$('draw').addEventListener('click', async () => {
    const typed = $('back').value.trim();
    if (typed) return receive(typed);
    try {
        receive(await navigator.clipboard.readText());
    } catch {
        say('drawsay', 'コピーした値を読めませんでした。下の欄に貼ってください。', true);
        $('back').focus();
    }
});
$('back').addEventListener('input', () => { if ($('back').value.trim()) receive($('back').value); else say('drawsay', ''); });

function open(d, title) {
    zoomed = d;
    $('zoomfig').innerHTML = fit(d);
    $('zoomcap').textContent = title;
    zoom.showModal();
    zoom.scrollTop = 0;
}
$('big').addEventListener('click', () => open(shown, $('cap').textContent));
$('close').addEventListener('click', () => zoom.close());
zoom.addEventListener('click', (event) => { if (event.target === zoom) zoom.close(); });
zoom.addEventListener('close', () => { if (!zoom.open) { zoomed = null; $('zoomfig').textContent = ''; } });   // 閉じてすぐ開き直したときは、消さない
small.addEventListener('change', () => { if (shown) $('fig').innerHTML = fit(shown); if (zoomed) $('zoomfig').innerHTML = fit(zoomed); });

// 見本。描いた図と取り違えないよう、小さく並べ、押したときだけ窓で開く
for (const { label, title, data } of JSON.parse($('data').textContent)) {
    const b = document.createElement('button'), pic = document.createElement('i');
    b.type = 'button';
    b.className = 'sf-thumb';
    b.setAttribute('aria-label', `見本を開く：${title}`);
    pic.innerHTML = draw(data);
    pic.setAttribute('aria-hidden', 'true');
    b.append(pic, ...label.map((s) => Object.assign(document.createElement('b'), { textContent: s })));
    b.addEventListener('click', () => open(data, `見本：${title}`));
    $('samples').append(b);
}
$('off').hidden = true;
$('tool').hidden = false;
