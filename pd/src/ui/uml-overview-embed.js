// uml-overview-embed.js — 読み物の本文に、UML全体図の三次元の図だけを埋め込む（2026-12-29）。
// <div data-uml-overview-embed="並べ方の id"> を図に置き換える。並べ替え・平面・線の中身は、図だけのページ（reader/uml-overview.html）に任せる。
import { KINDS, el, button, pageLink, drawBall } from './uml-overview-parts.js';
import { arrange, settle } from './uml-overview-layout.js';
import { prepare } from './uml-overview.js';

async function mount(place) {
  const [base, d] = await prepare();
  const view = settle(d.views.find((v) => v.id === place.dataset.umlOverviewEmbed) || d.views[0], base), a = arrange(view, base);
  const at = Object.fromEntries(base.nodes.map((n) => [n.name, n])), near = {};
  a.links.forEach((l) => { (near[l.a] ||= new Set()).add(l.b); (near[l.b] ||= new Set()).add(l.a); });
  let chosen = '', turning = !matchMedia('(prefers-reduced-motion: reduce)').matches;

  const tag = el('p', 'uo-embed__tag');
  tag.setAttribute('aria-live', 'polite');
  const middle = view.layers[0].classes.length === 1 ? view.layers[0].classes[0].class : '';
  const ball = drawBall({ center: middle, core: 'まんなか', ball: { shells: a.shells }, links: a.links, nodes: base.nodes.filter((n) => a.ball[n.name]).map((n) => ({ name: n.name, type: n.type, ball: a.ball[n.name] })) }, (name) => pick(name === chosen ? '' : name), () => {});
  ball.canvas.setAttribute('aria-label', 'UML全体図の、三次元の図。指かマウス、矢印キーで回せます。中身は、UML 全体図の案内のページで、字の一覧からも読めます');
  function pick(name) {
    chosen = at[name] ? name : '';
    ball.select(chosen, near[chosen] || new Set());
    tag.replaceChildren(...(chosen ? [el('b', '', chosen), ` つながる相手 ${near[chosen]?.size || 0}　`, pageLink('ページを開く', at[chosen].path)] : ['言葉を押すと、つながる線が濃く出ます。']));
  }
  const spin = button('hw-spin', '', () => { turning = !turning; show(); });
  const show = () => { spin.textContent = turning ? '回転を止める' : '回転させる'; ball.turn(turning); };
  const root = el('div', 'pr is-ready hw uo-embed', ball.canvas, tag,
    el('div', 'hw-foot', el('p', 'pr-kinds', ...KINDS.map(([name, key, sign]) => el('span', '', el('b', `pr-c-${key}`, sign), ` ${name}`))), spin));
  place.replaceWith(root);
  show();
  pick('');
}

/* 図の部品と JSON は重いので、近づいてから読む */
document.querySelectorAll('[data-uml-overview-embed]').forEach((place) => {
  const watch = new IntersectionObserver((seen) => {
    if (!seen.some((e) => e.isIntersecting)) return;
    watch.disconnect();
    mount(place).catch((error) => console.error(error));
  }, { rootMargin: '900px 0px' });
  watch.observe(place);
});
