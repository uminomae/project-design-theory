import test from 'node:test';
import assert from 'node:assert/strict';
import { readFileSync } from 'node:fs';
import { resolve } from 'node:path';

const indexHtml = readFileSync(resolve(process.cwd(), 'index.html'), 'utf8');

test('graphic switcher exposes Fujin-Raijin and The Observed in markup', () => {
    const modeMatches = [...indexHtml.matchAll(/data-graphic-mode="([^"]+)"/g)].map((match) => match[1]);
    assert.deepEqual(modeMatches, ['raijin', 'mirareru']);
    assert.match(indexHtml, /data-i18n="graphicModeRaijin"/);
    assert.match(indexHtml, /data-i18n="graphicModeMirareru"/);
    assert.doesNotMatch(indexHtml, /data-graphic-mode="uzu"/);
});

test('control-guide markup keeps an explanatory comment for hidden state', () => {
    assert.match(indexHtml, /control-guide は camera 操作がある背景用の説明枠/);
});

test('index does not read the old image cards or the other repo', () => {
    assert.doesNotMatch(indexHtml, /id="image-card-grid"/);
    assert.doesNotMatch(indexHtml, /uminomae\.github\.io\/pjdhiro/);
});

// 2026-12-18：上の帯のリンクの列を外し、ほかのサイトへの道は右上の頭の部品の Menu（pd/src/site-bar.js・項目は site-data.mjs）に任せた
test('top of page uses the shared site bar and keeps the title strip', () => {
    assert.match(indexHtml, /<script type="module" src="\.\.\/src\/site-bar\.js"><\/script>/);
    assert.match(indexHtml, /data-site-bar-lang="query"/);
    assert.match(indexHtml, /<header id="kesson-topbar" class="site-masthead"/);
    assert.match(indexHtml, /id="topbar-main-title"/);
    assert.match(indexHtml, /id="lang-toggle"/);
    assert.doesNotMatch(indexHtml, /id="font-size-down"/);
});

test('hero overlay includes about trigger and modal shell', () => {
    assert.match(indexHtml, /id="about-trigger"/);
    assert.match(indexHtml, /class="about-trigger"/);
    assert.match(indexHtml, /id="about-overlay"/);
    assert.match(indexHtml, /id="about-body"/);
    assert.match(indexHtml, /data-md-ja="\.\/assets\/about\/ja\.md"/);
    assert.match(indexHtml, /data-md-en="\.\/assets\/about\/en\.md"/);
});

test('reports scope note avoids published and integrated wording', () => {
    // The scope note is rendered by JS (reports/render.js), not in static HTML.
    // Verify the static HTML does not contain the old wording.
    assert.doesNotMatch(indexHtml, /公開中ですが、統合版ではありません/);
});

test('unused site offcanvas (SECTIONS / MODEL) is removed', () => {
    assert.doesNotMatch(indexHtml, /id="siteOffcanvas"/);
    assert.doesNotMatch(indexHtml, /offcanvas-model-link/);
});

test('three.js is loaded from the vendored copy, not from a CDN', () => {
    assert.match(indexHtml, /"three": "\.\/vendor\/three@0\.183\.0\/build\/three\.module\.js"/);
    assert.match(indexHtml, /"three\/addons\/": "\.\/vendor\/three@0\.183\.0\/examples\/jsm\/"/);
    assert.doesNotMatch(indexHtml, /cdn\.jsdelivr\.net\/npm\/three@/);
});
