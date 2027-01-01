/**
 * 公開ページに置く二段の図（接点と、心の状態）を、アプリと同じ部品で描き出す。
 * 使い方：node pd/scripts/build-state-touch-svg.mjs            描き直す
 *         node pd/scripts/build-state-touch-svg.mjs --check    値か部品と食い違えば 1
 * 値の正本は pd/knowledge/research/state-figure/sample-ryouriten.json。SVG は手で直さない。
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { drawNarrow } from '../src/state-figure.js';
import { drawTouch } from '../src/state-figure-touch.js';

const at = p => new URL(`../${p}`, import.meta.url);
const d = JSON.parse(readFileSync(at('knowledge/research/state-figure/sample-ryouriten.json'), 'utf8'));
let old = 0;
for (const [f, svg] of [['state-touch-ryouriten', drawTouch(d)], ['state-touch-ryouriten-narrow', drawNarrow(d)]]) {
  const file = at(`assets/img/${f}.svg`), body = `${svg}\n`;
  if (!process.argv.includes('--check')) writeFileSync(file, body);
  else if (readFileSync(file, 'utf8') !== body) { console.error(`古い図：pd/assets/img/${f}.svg`); old = 1; }
}
process.exitCode = old;
