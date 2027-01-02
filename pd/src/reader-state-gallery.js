// reader-state-gallery.js — 「心の状態遷移を描く」のギャラリーの動き（2027-01-02・#304）。
// カードが画面に近づいたら、その作品の値（content/state-gallery/<id>.json）だけを読み、アプリと同じ図の部品で描く。HTML は pd/scripts/state_gallery_markup.py が組む。
import { check, drawNarrow, hasTouch, draw, nameOf } from './state-figure.js';
import { drawTouch } from './state-figure-touch.js';

const $ = (id) => document.getElementById(id);
const zoom = $('sg-zoom'), help = $('sg-help'), small = matchMedia('(max-width: 700px)');
const wide = (d) => (hasTouch(d) ? drawTouch : draw)(d);
const fit = (d) => (small.matches ? drawNarrow : wide)(d);   // 受け取った字は、部品の中で全部エスケープしている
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
        const d = await res.json(), bad = check(d);
        if (bad.length) throw new Error(bad[0]);
        const b = Object.assign(document.createElement('button'), { type: 'button', className: 'sg-open', title: '図を大きく見る' });
        b.innerHTML = wide(d);
        b.setAttribute('aria-label', `『${work}』${d.人}の図を大きく見る`);
        const svg = b.querySelector('svg'), { width } = svg.viewBox.baseVal;
        svg.setAttribute('aria-hidden', 'true');
        // 五つの値の表は、大きくした図で見せる。カードでは、表の上までを切り取る
        const table = [...svg.querySelectorAll('rect')].find((r) => +r.getAttribute('width') === width - 32);
        if (table) svg.setAttribute('viewBox', `0 0 ${width} ${table.getAttribute('y')}`);
        b.addEventListener('click', () => open(d, `『${work}』${d.人}の心の状態遷移`));
        box.replaceChildren(b);
        card.querySelector('.sg-states').textContent = d.場面.map(nameOf).join(' → ');
        card.querySelectorAll('[data-scene]').forEach((s) => { s.textContent += `（${nameOf(d.場面[s.dataset.scene - 1]).replace('（仮）', '・仮')}）`; });
    } catch {
        box.textContent = '図を読み込めませんでした。ページを読み直してください。';
    }
}

const near = new IntersectionObserver((seen) => {
    for (const { isIntersecting, target } of seen) if (isIntersecting) { near.unobserve(target); fill(target); }
}, { rootMargin: '400px' });
document.querySelectorAll('.sg-card').forEach((c) => near.observe(c));

$('sg-info').hidden = false;
$('sg-info').addEventListener('click', () => { help.showModal(); help.scrollTop = 0; });
for (const box of [zoom, help]) box.addEventListener('click', (e) => { if (e.target === box || e.target.closest('[data-close]')) box.close(); });
zoom.addEventListener('close', () => { if (!zoom.open) { shown = null; $('sg-zoomfig').textContent = ''; } });
small.addEventListener('change', () => { if (shown) $('sg-zoomfig').innerHTML = fit(shown); });
