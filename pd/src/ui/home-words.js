// home-words.js — HOME の章「言葉から探す」（2026-12-27）。言葉の欄と、ゆっくり回る図だけを見せる、サイトの入口（ファサード）。
// 並べ替え・平面・置いた根拠は、図だけのページ（reader/uml-overview.html）に任せ、ここには足さない。
// 並べ方は uml-overview.json の一つ目。言葉に添える文は ../content/home-words.json（pd/scripts/build-home-words.py が作る）。
// ひらがなの読みも同じ JSON にあり、元は手で直す ../content/word-readings.json。
import { KINDS, el, button, pageLink, drawBall } from './uml-overview-parts.js';
import { arrange, settle } from './uml-overview-layout.js';
import { prepare } from './uml-overview.js';

const TEXT = {
  ja: {
    word: '言葉', hint: '例：信頼・しんらい', often: 'つながりの多い言葉', hits: '当てはまる言葉', rest: 'ほかに当てはまる言葉', clear: '選んだ言葉を消す', stop: '回転を止める', turn: '回転させる',
    lead: '図の中の言葉を押すか、上の欄に言葉を入れます。', inner: 'Falling（引かれてなってしまうこと）に近い言葉ほど、内側に置いています。',
    none: 'この言葉の名のページは、見つかりませんでした。本文の中までは、「サイト内を探す」で引けます。', find: 'サイト内を探す',
    open: (n) => `「${n}」のページを開く`, go: 'ページを開く', near: 'つながる言葉', apart: 'この言葉は、まだ図の中の言葉とつながっていません。', more: 'つながりの中身を、「UML 全体図 - 目次」で見る',
    ball: '言葉のつながりの、三次元の図。指かマウス、矢印キーで回せます。中身は、上の言葉の欄からも読めます',
    kind: (k) => k,
  },
  en: {
    word: 'Word', hint: 'e.g. 信頼 / しんらい', often: 'Most connected words', hits: 'Matching words', rest: 'Other matching words', clear: 'Clear the chosen word', stop: 'Stop rotating', turn: 'Rotate',
    lead: 'Press a word in the map, or type one in the box above. The words and their pages are in Japanese.', inner: 'Words closer to Falling (what we are drawn into) sit further inside.',
    none: 'No page is named with this word. “Search this site” also looks inside the text.', find: 'Search this site',
    open: (n) => `Open the page “${n}”`, go: 'Open the page', near: 'Connected words', apart: 'This word is not yet connected to the words in the map.', more: 'See what each connection means (UML overview map)',
    ball: 'A three-dimensional map of connected words. Rotate it with a finger, a mouse or the arrow keys. The same words can be reached from the word box above',
    kind: (k) => ({ 一般的な概念: 'General concept', このサイトの言葉: 'Word of this site', 一般的ではない他者の論: 'Less common theory by others', 'やり方・手順': 'Method' })[k],
  },
};

/* 字の違いをならす：全角と半角・大文字と小文字・ひらがなとカタカナ・区切りの印のあるなし */
const plain = (s) => s.normalize('NFKC').toLowerCase().replace(/[ぁ-ゖ]/g, (c) => String.fromCharCode(c.charCodeAt(0) + 96)).replace(/[\s・=()/、。]+/g, '');

/** place の中身を、言葉の欄と図に置き換える。返すのは、言語を替える関数 */
export async function mountWords(place, lang) {
  const [[base, d], { says, kana }] = await Promise.all([prepare(), fetch(new URL('../content/home-words.json', import.meta.url), { cache: 'no-cache' }).then((r) => { if (!r.ok) throw new Error(`home-words.json: ${r.status}`); return r.json(); })]);
  const view = settle(d.views[0], base), a = arrange(view, base);
  const at = Object.fromEntries(base.nodes.map((n) => [n.name, n]));
  const near = Object.fromEntries(base.nodes.map((n) => [n.name, new Set()]));
  base.links.forEach((l) => { near[l.a].add(l.b); near[l.b].add(l.a); });
  const names = Object.keys(at), often = names.slice().sort((p, q) => near[q].size - near[p].size).slice(0, 6);
  const ways = Object.fromEntries(names.map((n) => [n, [n, ...(kana[n] || [])].map(plain)])); // 名と、その読み
  const inBall = (n) => (a.ball[n] ? n : a.ball[a.inside[n]] ? a.inside[n] : ''); // 図では、ほかの言葉の中に含めているものがある（自己受容は受容の中）
  let t = TEXT[lang] || TEXT.ja, chosen = '', turning = !matchMedia('(prefers-reduced-motion: reduce)').matches;

  const input = el('input', 'hw-input'), word = el('span'), label = el('label', 'hw-label', word, input);
  input.type = 'search';
  input.autocomplete = 'off';
  input.enterKeyHint = 'search';
  /* 消す印は、いつも出しておく。押すと、選んだ言葉と欄の字を消して、図の全体に戻る */
  const clear = button('hw-clear', '❌', () => { input.value = ''; pick(''); showHits(); });
  const hits = el('div', 'hw-hits'), info = el('div', 'pr-info hw-info'), kinds = el('p', 'pr-kinds'), tag = el('p', 'hw-tag'); // tag：狭い画面で、図の上端に重ねる、選んだ言葉とページへの入口
  hits.setAttribute('aria-live', 'polite');
  info.setAttribute('aria-live', 'polite');
  const middle = view.layers[0].classes.length === 1 ? view.layers[0].classes[0].class : '';
  const ball = drawBall({ center: middle, ball: { shells: a.shells }, links: a.links, nodes: base.nodes.filter((n) => a.ball[n.name]).map((n) => ({ name: n.name, type: n.type, ball: a.ball[n.name] })) }, (name) => { input.value = name; pick(name); }, () => {});
  const spin = button('hw-spin', '', () => { turning = !turning; ball.turn(turning); spin.textContent = turning ? t.stop : t.turn; });

  const go = (name) => { const b = button('pr-go', name, () => { const inside = info.contains(b); input.value = name; pick(name); if (inside) info.querySelector('.pr-info__title').focus({ preventScroll: true }); }); b.lang = 'ja'; return b; };
  const list = (title, words) => [el('p', 'hw-head', title), el('div', 'hw-words', ...words.map(go))];

  /* 欄の字に当てはまる言葉：名か読みが同じ → その頭 → その中 → 添える文の中。同じ順のものは、つながりの多いものから */
  function found(q) {
    const one = (k) => (k === q ? 0 : k.startsWith(q) ? 1 : k.includes(q) ? 2 : 9);
    const rank = (n) => { const r = Math.min(...ways[n].map(one)); return r < 9 ? r : plain(says[n] || '').includes(q) ? 3 : 9; };
    const got = names.map((n) => [n, rank(n)]).filter(([, r]) => r < 9).sort((p, o) => p[1] - o[1] || near[o[0]].size - near[p[0]].size).map(([n]) => n);
    const typing = q.replace(/([ァ-ヺー])[a-z]+$/, '$1'); // かなに変わる前のローマ字が末尾に残っているあいだ（「しんr」）は、その手前までで探す
    return got.length || typing === q ? got : found(typing);
  }
  function showHits() {
    const q = plain(input.value), got = q ? found(q).filter((n) => n !== chosen).slice(0, 8) : often;
    if (q && !got.length && !chosen) {
      const open = button('pr-go', t.find, () => document.querySelector('.site-find__trigger')?.click());
      hits.replaceChildren(el('p', 'hw-head', t.none), el('div', 'hw-words', open));
    } else hits.replaceChildren(...(got.length ? list(!q ? t.often : chosen ? t.rest : t.hits, got) : []));
  }
  function show() {
    const n = at[chosen];
    tag.replaceChildren(...(at[chosen] ? [el('b', '', chosen), pageLink(t.go, at[chosen].path)] : []));
    tag.hidden = !at[chosen];
    if (!n) { info.replaceChildren(el('p', '', t.lead), el('p', '', t.inner)); return; }
    const title = el('p', 'pr-info__title', n.name), say = el('p', '', says[n.name] || ''), open = pageLink(t.open(n.name), n.path), more = pageLink(t.more, 'reader/uml-overview.html');
    title.tabIndex = -1;
    title.lang = say.lang = 'ja';
    open.className = 'hw-open';
    more.setAttribute('href', `${more.getAttribute('href')}?select=${encodeURIComponent(n.name)}`);
    const mates = [...near[chosen]];
    info.replaceChildren(title, el('p', '', el('small', '', t.kind(n.type))), say, el('p', '', open), ...(mates.length ? [...list(t.near, mates), el('p', 'hw-more', more)] : [el('p', '', t.apart)]));
    info.scrollTop = 0;
  }
  /* 押しても画面を動かさない：自動で送らず、図より上の高さも変えない（当てはまる言葉は、打ったときと消したときだけ変わる） */
  function pick(name) {
    chosen = at[name] ? name : '';
    const spot = inBall(chosen);
    ball.select(spot, new Set(spot ? [...near[chosen], ...near[spot]].map(inBall).filter(Boolean) : []));
    show();
  }
  /* 名か読みがちょうど同じになったら選ぶ。まだ途中のときは、図をそのままにして、当てはまる言葉だけを出す */
  input.addEventListener('input', () => {
    const q = plain(input.value), same = names.find((n) => ways[n].includes(q));
    if (same || chosen) pick(same || '');
    showHits();
    show();
  });
  input.addEventListener('keydown', (e) => {
    if (e.key !== 'Enter' || e.isComposing) return;
    e.preventDefault();
    const [first] = plain(input.value) ? found(plain(input.value)) : [];
    if (first) { input.value = first; pick(first); input.blur(); }
  });

  const root = el('div', 'pr is-ready hw', el('div', 'hw-top', label, clear), hits,
    el('div', 'pr-see', el('div', 'pr-see__fig', ball.canvas, tag, el('div', 'hw-foot', kinds, spin)), info));
  function speak(next) {
    t = TEXT[next] || TEXT.ja;
    word.textContent = t.word;
    input.placeholder = t.hint;
    clear.setAttribute('aria-label', t.clear);
    clear.title = t.clear;
    spin.textContent = turning ? t.stop : t.turn;
    ball.canvas.setAttribute('aria-label', t.ball);
    kinds.replaceChildren(...KINDS.map(([name, key, sign]) => el('span', '', el('b', `pr-c-${key}`, sign), ` ${t.kind(name)}`)));
    showHits();
    show();
  }
  speak(lang);
  place.replaceChildren(root);
  return speak;
}
