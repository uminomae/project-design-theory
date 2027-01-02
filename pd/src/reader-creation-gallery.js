// reader-creation-gallery.js — 「創造の現状分析を描く」のギャラリーの動き（2027-01-02・#306）。
// カードが画面に近づいたら、その作品の値（content/creation-gallery/<id>.json）だけを読み、アプリと同じ図の部品で描く。HTML は pd/scripts/creation_gallery_markup.py が組む。
// 値には引用を入れていない（あらすじの文を載せないため）。検査も、引用の有無だけは見ない。
import { check, draw, drawNarrow, titleOf } from './creation-figure.js';

const $ = (id) => document.getElementById(id);
const zoom = $('sg-zoom'), help = $('sg-help'), small = matchMedia('(max-width: 700px)');
const fit = (d) => (small.matches ? drawNarrow : draw)(d);   // 受け取った字は、部品の中で全部エスケープしている
let shown = null;

function open(d, title) {
    shown = d;
    $('sg-zoomfig').innerHTML = fit(d);
    zoom.setAttribute('aria-label', title);
    zoom.showModal();
    zoom.scrollTop = 0;
}

async function fill(card) {
    const box = card.querySelector('.sg-fig'), work = card.querySelector('h2').textContent;
    try {
        const res = await fetch(card.dataset.src);
        if (!res.ok) throw new Error(res.status);
        const d = await res.json(), bad = check(d, { quotes: false });
        if (bad.length) throw new Error(bad[0]);
        const b = Object.assign(document.createElement('button'), { type: 'button', className: 'sg-open', title: '図を大きく見る' });
        b.innerHTML = draw(d) + '<span class="sg-plus" aria-hidden="true"><svg viewBox="0 0 24 24"><path d="M4 9V4H9M15 4H20V9M20 15V20H15M9 20H4V15"/></svg></span>';
        b.setAttribute('aria-label', `『${work}』${titleOf(d)}の図を大きく見る`);
        const svg = b.querySelector('svg');
        svg.setAttribute('aria-hidden', 'true');
        svg.setAttribute('preserveAspectRatio', 'xMidYMin slice');   // 入れ子の多い図は縦に長いので、カードでは上の範囲だけを見せる
        b.addEventListener('click', () => open(d, `『${work}』${titleOf(d)}`));
        box.replaceChildren(b);
    } catch {
        box.textContent = '図を読み込めませんでした。ページを読み直してください。';
    }
}

const near = new IntersectionObserver((seen) => {
    for (const { isIntersecting, target } of seen) if (isIntersecting) { near.unobserve(target); fill(target); }
}, { rootMargin: '400px' });
const cards = [...document.querySelectorAll('.sg-card')], list = document.querySelector('.sg-list'), bar = $('sg-bar');
cards.forEach((c) => near.observe(c));

// 並べ替えと絞り込み。同じ組の中は「どれか」、組どうしは「どちらも」。何も選ばなければ全部を出す
const on = (key) => [...bar.querySelectorAll(`[data-${key}][aria-pressed="true"]`)].map((b) => b.dataset[key]);
const ORDERS = {
    yomi: (a, b) => a.dataset.yomi.localeCompare(b.dataset.yomi, 'ja'),
    old: (a, b) => a.dataset.year - b.dataset.year,
    new: (a, b) => b.dataset.year - a.dataset.year,
};
function arrange() {
    const [sort] = on('sort'), pubs = on('pub'), tens = on('ten');
    list.append(...[...cards].sort(ORDERS[sort]));
    for (const c of cards) c.hidden = !((!pubs.length || pubs.includes(c.dataset.pub)) && (!tens.length || tens.includes(`${Math.floor(c.dataset.year / 10) * 10}`)));
    const n = cards.filter((c) => !c.hidden).length;
    $('sg-filter').classList.toggle('is-on', pubs.length + tens.length > 0);
    $('sg-count').textContent = n < cards.length ? `${cards.length} 作のうち ${n} 作` : `${n} 作`;
}
bar.addEventListener('click', ({ target }) => {
    const b = target.closest('button');
    if (!b) return;
    if (b.dataset.sort) bar.querySelectorAll('[data-sort]').forEach((x) => x.setAttribute('aria-pressed', x === b));
    else b.setAttribute('aria-pressed', b.getAttribute('aria-pressed') !== 'true');
    arrange();
});
bar.hidden = false;
arrange();

$('sg-info').hidden = false;
$('sg-info').addEventListener('click', () => { help.showModal(); help.scrollTop = 0; });
for (const box of [zoom, help]) box.addEventListener('click', (e) => { if (e.target === box || e.target.closest('[data-close]')) box.close(); });
zoom.addEventListener('close', () => { if (!zoom.open) { shown = null; $('sg-zoomfig').textContent = ''; } });
small.addEventListener('change', () => { if (shown) $('sg-zoomfig').innerHTML = fit(shown); });
