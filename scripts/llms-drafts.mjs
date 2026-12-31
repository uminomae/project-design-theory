#!/usr/bin/env node
// 工事中（noindex）の公開ページを、llms.txt・llms-full.txt の「工事中」の節に並べる。
//
//   node scripts/llms-drafts.mjs           節を作り直して書く
//   node scripts/llms-drafts.mjs --check   節が古いか、noindex のページが工事中の節の外（検索に出す節）にあれば 1 で終わる
//
// noindex は検索エンジンに出さないためだけのもの。LLM には、工事中と分かる別の節で読めるようにする
// （docs/rules/writing.md §6-7・docs/seo-pages.md・2026-12-09）。HOME の JSON-LD・#seo-content-summary には入れない。sitemap は全ページを持つ（scripts/build-sitemaps.mjs・2026-12-10）。
// 題は <title>、説明は <meta name="description"> から取る（説明を食い違わせない）。節はマーカーの間で、手で直さない。
// マーカーが無いファイルで工事中のページがあれば、ファイルの終わりに節を足す。

import { readFileSync, writeFileSync, readdirSync, existsSync } from 'node:fs';
import { join } from 'node:path';
import { execFileSync } from 'node:child_process';

const ROOT = execFileSync('git', ['rev-parse', '--show-toplevel'], { encoding: 'utf8' }).trim();
const BASE = 'https://uminomae.github.io/project-design-theory/';

// 場所ごとに、見るディレクトリ（直下の html だけ）と、書く llms のファイル。
const SITES = [
  { dir: 'pd', url: BASE, pageDirs: ['reader', 'ai-collab', 'joushiki', 'translations'], files: ['llms.txt', 'llms-full.txt'] },
  { dir: 'cs', url: `${BASE}cs/`, pageDirs: ['reader'], files: ['llms.txt', 'llms-full.txt'] },
  { dir: 'as', url: `${BASE}as/`, pageDirs: ['.'], files: ['llms.txt', 'llms-full.txt'] },
  { dir: 'ks', url: `${BASE}ks/`, pageDirs: ['.'], files: ['llms.txt', 'llms-full.txt'] },
];

const START = 'draft-pages:start';
const END = 'draft-pages:end';
const BLOCK_RE = new RegExp(`<!-- ${START}[^\\n]*-->[\\s\\S]*?<!-- ${END} -->\\n?`);

const decode = (s) => s
  .replace(/&quot;/g, '"').replace(/&#39;|&#x27;|&apos;/g, "'")
  .replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&nbsp;/g, ' ').replace(/&amp;/g, '&');
const mdLabel = (s) => s.replace(/([\[\]])/g, '\\$1');

function collect(site) {
  const pages = [];
  for (const sub of site.pageDirs) {
    const abs = join(ROOT, site.dir, sub);
    if (!existsSync(abs)) continue;
    for (const name of readdirSync(abs).filter((n) => n.endsWith('.html')).sort()) {
      const html = readFileSync(join(abs, name), 'utf8');
      if (!/<meta\s+name=["']robots["'][^>]*content=["'][^"']*noindex/i.test(html)) continue;
      if (/http-equiv=["']refresh["']/i.test(html)) continue; // 転送だけのページは読ませない
      // 検索の対象の外に置いただけのページ（工事中ではない。data-scope="search-out"）は、今までどおり上の節に置く（2026-12-10）
      if (/<meta\s+name=["']robots["'][^>]*data-scope=["']search-out["']/i.test(html)) continue;
      const rel = sub === '.' ? name : `${sub}/${name}`;
      const rawTitle = decode((html.match(/<title>([^<]*)<\/title>/) || [])[1] || rel).trim();
      const title = rawTitle.replace(/\s*[|｜]\s*(Project Design|プロジェクトデザイン論?|創造の探索|創造とは|Exploring Creation|What Is Creation|意識とは|欠損駆動思考|pjdhiro)[^|｜]*$/, '').trim();
      const desc = decode((html.match(/<meta\s+name=["']description["']\s+content=["']([^"']*)["']/) || [])[1] || '').trim();
      pages.push({ url: `${site.url}${rel}`, title, desc });
    }
  }
  return pages;
}

function render(pages) {
  const lines = [
    `<!-- ${START} — scripts/llms-drafts.mjs が生成。手で直さない -->`,
    '## Under Construction (工事中：下書き・検索には出さない)',
    '',
    'These pages are public drafts under construction. They carry noindex so that search engines do not list them, but LLMs may read them. Their content is not settled and may change. The pages in the sections above are the ones offered to search engines.',
    '工事中（下書き）の公開ページです。検索エンジンには出さないため noindex を付けていますが、LLM は読んでかまいません。中身は固まっておらず、変わることがあります。上の節に並べたページが、検索に出しているページです。',
    '',
  ];
  for (const p of pages) lines.push(`- [${mdLabel(p.title)}](${p.url})${p.desc ? ` — ${p.desc}` : ''}`);
  lines.push(`<!-- ${END} -->`, '');
  return lines.join('\n');
}

const check = process.argv.includes('--check');
const sites = SITES.map((s) => ({ ...s, pages: collect(s) }));
const allDraftUrls = sites.flatMap((s) => s.pages.map((p) => p.url));
const problems = [];
let total = 0;

for (const site of sites) {
  total += site.pages.length;
  for (const f of site.files) {
    const path = join(ROOT, site.dir, f);
    if (!existsSync(path)) continue;
    const text = readFileSync(path, 'utf8');
    const has = BLOCK_RE.test(text);
    let next = text;
    if (site.pages.length) {
      const block = render(site.pages);
      next = has ? text.replace(BLOCK_RE, block) : `${text.replace(/\n*$/, '\n')}\n${block}`;
    } else if (has) {
      next = text.replace(BLOCK_RE, '');
    }
    // 工事中の節の外（検索に出す節）に、noindex のページを一覧の項目として置いていないか（どの場所のページも見る）。
    // 見るのは一覧の形（「- URL: …」「- [題](…)」「- 名: [日本語](…)」）だけ。FAQ や案内の文の中で、工事中と断って
    // 指すもの（申し送り・人間関係のスキルなど。decisions.md の機械が読む入口の案内の行）は止めない。
    const outside = next.replace(BLOCK_RE, '');
    for (const url of allDraftUrls) {
      const u = `${url.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')}(?![\\w.-])`;
      const re = new RegExp(`^\\s*-\\s+(?:URL:\\s*${u}|\\[[^\\]]*\\]\\(${u}|[^:\\n]{0,80}:\\s*\\[[^\\]]*\\]\\(${u})`, 'm');
      if (re.test(outside)) problems.push(`${site.dir}/${f}: noindex のページが、工事中の節の外の一覧にある：${url}（工事中の節だけに置く。検索に出すなら noindex を外す）`);
    }
    if (next !== text) {
      if (check) problems.push(`${site.dir}/${f}: 工事中の節が古い（node scripts/llms-drafts.mjs で作り直す）`);
      else { writeFileSync(path, next); console.log(`書いた：${site.dir}/${f}`); }
    }
  }
}

console.log(`工事中（noindex）のページ：${total} 枚（${sites.map((s) => `${s.dir} ${s.pages.length}`).join('・')}）`);
for (const p of problems) console.log(`  ${p}`);
if (problems.length) process.exit(1);
