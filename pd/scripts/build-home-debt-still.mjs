// HOME の図「理解負債とは」の静止画（描画の最初の場面）を作る。動かない環境と、描画が始まる前に出す。
// 使い方：node pd/scripts/build-home-debt-still.mjs
import { writeFileSync } from 'node:fs';
import { frameLines, camera, project } from '../src/ui/hero-debt-figure.mjs';

// 縦横の比を 1.45 : 2.3 にし、描画の縮尺（幅で決まるときも高さで決まるときも）と、object-fit: contain の縮尺をそろえる。
const W = 1200, H = W * 1.45 / 2.3;
const to = project(camera(0), W, H);
const r = n => Math.round(n * 10) / 10;
const paths = frameLines(0).map(l => {
  const d = l.pts.map((p, i) => { const [x, y] = to(p); return (i ? 'L' : 'M') + r(x) + ' ' + r(y); }).join(' ');
  return `    <path d="${d}" stroke="${l.gold ? '#8a7040' : '#0f172a'}" stroke-opacity="${r(l.a * 100) / 100}" stroke-width="${l.w}"${l.dash ? ' stroke-dasharray="4 3"' : ''}/>`;
});
const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}">
  <!-- 会計の貸借対照表（左に資産 V、右に負債 B と純資産 E）。src/ui/hero-debt-figure.mjs の最初の場面。 -->
  <g fill="none" stroke-linecap="round" stroke-linejoin="round">
${paths.join('\n')}
  </g>
</svg>
`;
writeFileSync(new URL('../assets/img/home-debt-first.svg', import.meta.url), svg);
console.log('wrote pd/assets/img/home-debt-first.svg', paths.length, 'paths');
