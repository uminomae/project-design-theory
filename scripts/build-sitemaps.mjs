#!/usr/bin/env node
// 四つの sitemap（pd/sitemap.xml＝サイトの根・cs/・ks/・as/）を、公開する全ページから作る。
//
//   node scripts/build-sitemaps.mjs           作り直して書く
//   node scripts/build-sitemaps.mjs --check   古い・漏れがあれば 1 で終わる（check.sh）
//
// sitemap は公開する全ページを持つ。検索に出さない（noindex の）ページも入れる。noindex を外した途端に検索で働くようにする
// 前準備で、LLM も sitemap から全ページを辿れる（pjdhiro 2026-12-10・docs/seo-pages.md・docs/rules/decisions.md）。
// 検索に出すかどうかは、各ページの <meta name="robots"> だけが決める。sitemap に入っていても noindex は検索に出ない。
//
// 入れるもの：下の SITES の場所の html（直下だけ）と、HOME の知の窓（pd/content/knowledge/<名>-ja.md・-en.md）と llms。
// 外すもの：転送のページ（meta refresh）と、下の EXCLUDE（理由つき）。公開に出るディレクトリの html で、
// どちらにも当たらないものがあれば --check が止める（新しい置き場を作ったら、ここに入れるか外すかを決める）。
//
// lastmod は中身が変わったときだけ進む。ページの article:modified_time（画面の最終更新。無ければ JSON-LD の dateModified）
// があればその日。無いページは、未コミットの直しがあれば今日、前の sitemap を書いた commit から変わっていなければ前の日付、
// 変わっていれば最後の commit の日（cs/scripts/generate-static-nav.mjs から移した決まり）。
// 最終更新の日付を持つページの日付のずれは --check が止める。日付を持たないページのずれは知らせるだけ。

import { execFileSync } from 'node:child_process';
import { existsSync, readFileSync, writeFileSync } from 'node:fs';
import { join } from 'node:path';

const ROOT = execFileSync('git', ['rev-parse', '--show-toplevel'], { encoding: 'utf8' }).trim();
const BASE = 'https://uminomae.github.io/project-design-theory/';
const TODAY = new Date().toISOString().slice(0, 10);

// 場所ごとの sitemap。pages は repo の根からの html のパス（* は直下だけ）。url は公開の URL の頭。
// pd の sitemap はサイトの根に出るので、/blog/ も持つ（pages.yml が blog/ をそのまま /blog/ に出す）。
const SITES = [
  {
    sitemap: 'pd/sitemap.xml',
    head: 'pd/index.html',
    pages: ['pd/reader/*.html', 'pd/ai-collab/*.html', 'pd/joushiki/*.html', 'pd/translations/*.html', 'blog/index.html', 'blog/posts/*.html'],
    knowledge: 'pd/content/knowledge',
    text: [['pd/llms.txt', '0.8'], ['pd/llms-full.txt', '0.7']],
    images: { 'pd/index.html': ['assets/ogp/design-flow.png'] },
    priority: { 'pd/reader/love-driven-dev.html': '0.9', 'pd/reader/love-driven-dev-en.html': '0.9' },
  },
  { sitemap: 'cs/sitemap.xml', head: 'cs/index.html', pages: ['cs/*.html', 'cs/reader/*.html'], text: [['cs/llms.txt', '0.5'], ['cs/llms-full.txt', '0.5']] },
  { sitemap: 'ks/sitemap.xml', head: 'ks/index.html', pages: ['ks/*.html'], text: [['ks/llms.txt', '0.5'], ['ks/llms-full.txt', '0.5']] },
  { sitemap: 'as/sitemap.xml', head: 'as/index.html', pages: ['as/*.html'], text: [['as/llms.txt', '0.5'], ['as/llms-full.txt', '0.5']] },
];

// 公開に出るが、読むページではないもの。[パスの頭か名, 理由]
const EXCLUDE = [
  ['pd/404.html', '見つからないときのページ'],
  ['pd/reader/archive/', 'しまった読み物'],
  ['pd/src/', '背景・シェーダーの試しの道具'],
  ['pd/content/experiments/', '試作'],
  ['pd/assets/', '素材'],
  ['blog/_template/', '雛形（pages.yml が出さない）'],
  ['cs/archive/', '今までの repo の古い資料'],
  ['ks/archive/', '今までの repo の古い資料'],
  ['as/archive/', '今までの repo の古い資料'],
  ['cs/evidence/', '原典の写し（他者の文）'],
  ['cs/scripts/', '生成の雛形'],
  ['ks/content/', 'devlog の生成の控え'],
  ['ks/threejs/', '試作'],
  ['cs/dev-components.html', '部品の見本（作り手の道具）'],
  ['as/dev-components.html', '部品の見本（作り手の道具）'],
  ['ks/design-system.html', '部品の見本（作り手の道具）'],
  ['cs/clear-storage.html', '手元の保存を消す道具'],
];
// 公開に出るディレクトリ（pages.yml の Assemble site）。ここの html は、入れるか外すかのどちらかに当たる。
const DEPLOYED = ['pd/index.html', 'pd/404.html', 'pd/src/', 'pd/content/', 'pd/assets/', 'pd/reader/', 'pd/ai-collab/', 'pd/joushiki/', 'pd/translations/', 'as/', 'ks/', 'cs/', 'blog/'];

const args = process.argv.slice(2);
const CHECK = args.includes('--check');

const git = (a) => execFileSync('git', a, { cwd: ROOT, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'] }).trim();
const gitOk = (a) => { try { execFileSync('git', a, { cwd: ROOT, stdio: 'ignore' }); return true; } catch { return false; } };
const esc = (s) => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

// git の索引と、まだ add していない（無視されていない）ファイル。消したが commit していないものは外す
const FILES = git(['ls-files', '--cached', '--others', '--exclude-standard']).split('\n').filter((f) => f && existsSync(join(ROOT, f)));

function match(pattern) {
  if (!pattern.includes('*')) return FILES.includes(pattern) ? [pattern] : [];
  const dir = pattern.slice(0, pattern.lastIndexOf('/') + 1);
  const ext = pattern.slice(pattern.lastIndexOf('*') + 1);
  return FILES.filter((f) => f.startsWith(dir) && !f.slice(dir.length).includes('/') && f.endsWith(ext));
}

const excludedBy = (f) => EXCLUDE.find(([p]) => (p.endsWith('/') ? f.startsWith(p) : f === p));
const read = (f) => readFileSync(join(ROOT, f), 'utf8');
const isRedirect = (html) => /<meta[^>]+http-equiv=["']refresh["']/i.test(html);
const isNoindex = (html) => /<meta[^>]+name=["']robots["'][^>]*content=["'][^"']*noindex/i.test(html);
function pageDate(html) {
  const m = html.match(/<meta[^>]+property=["']article:modified_time["'][^>]+content=["'](\d{4}-\d{2}-\d{2})/i)
    || html.match(/"dateModified"\s*:\s*"(\d{4}-\d{2}-\d{2})/);
  return m ? m[1] : null;
}

// ファイルのパス → 公開の URL
function urlOf(f) {
  if (f.startsWith('pd/')) {
    const rel = f.slice(3);
    return BASE + (rel === 'index.html' ? '' : rel);
  }
  return BASE + f.replace(/(^|\/)index\.html$/, '$1');
}

function previous(sitemapText) {
  const map = new Map();
  for (const m of sitemapText.matchAll(/<loc>([^<]+)<\/loc>\s*<lastmod>([^<]+)<\/lastmod>/g)) map.set(m[1].replace(/&amp;/g, '&'), m[2]);
  return map;
}

function gitDate(file, prevDate, since) {
  if (git(['status', '--porcelain', '--', file])) return TODAY;
  if (prevDate && since && gitOk(['diff', '--quiet', since, '--', file])) return prevDate;
  return git(['log', '-1', '--format=%cs', '--', file]) || TODAY;
}

const problems = [];
const notes = [];
const covered = new Set();

function build(site) {
  const sitemapPath = join(ROOT, site.sitemap);
  const before = existsSync(sitemapPath) ? readFileSync(sitemapPath, 'utf8') : '';
  const prev = previous(before);
  const since = git(['log', '-1', '--format=%H', '--', site.sitemap]) || null;

  const entries = [];
  const add = (loc, file, priority, html) => {
    const declared = html ? pageDate(html) : null;
    const lastmod = declared || gitDate(file, prev.get(loc), since);
    entries.push({ loc, file, priority, lastmod, declared: Boolean(declared), images: (site.images || {})[file] || [] });
  };

  const head = read(site.head);
  covered.add(site.head);
  add(urlOf(site.head), site.head, '1.0', head);

  const pages = [];
  for (const pattern of site.pages) {
    for (const f of match(pattern)) {
      if (f === site.head) continue;
      covered.add(f);
      if (excludedBy(f)) continue;
      const html = read(f);
      if (isRedirect(html)) continue;
      pages.push({ f, html, noindex: isNoindex(html) });
    }
  }
  pages.sort((a, b) => Number(a.noindex) - Number(b.noindex) || a.f.localeCompare(b.f));
  for (const p of pages) add(urlOf(p.f), p.f, (site.priority || {})[p.f] || (p.noindex ? '0.5' : '0.8'), p.html);

  // HOME の知の窓（?knowledge=<名>、英語は &lang=en）。正本の md ごとに一つ
  if (site.knowledge) {
    for (const f of match(`${site.knowledge}/*.md`)) {
      const m = f.match(/\/([a-z0-9-]+)-(ja|en)\.md$/);
      if (!m) continue;
      add(`${BASE}?knowledge=${m[1]}${m[2] === 'en' ? '&lang=en' : ''}`, f, '0.5', null);
    }
  }

  for (const [f, priority] of site.text) if (FILES.includes(f)) add(urlOf(f), f, priority, null);

  const lines = ['<?xml version="1.0" encoding="UTF-8"?>'];
  const hasImages = entries.some((e) => e.images.length);
  lines.push(`<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"${hasImages ? ' xmlns:image="http://www.google.com/schemas/sitemap-image/1.1"' : ''}>`);
  for (const e of entries) {
    lines.push('  <url>', `    <loc>${esc(e.loc)}</loc>`, `    <lastmod>${e.lastmod}</lastmod>`, `    <priority>${e.priority}</priority>`);
    for (const img of e.images) lines.push('    <image:image>', `      <image:loc>${esc(BASE + img)}</image:loc>`, '    </image:image>');
    lines.push('  </url>');
  }
  lines.push('</urlset>');
  const after = `${lines.join('\n')}\n`;

  if (before !== after) {
    const was = new Set(prev.keys());
    const now = new Set(entries.map((e) => e.loc));
    const missing = [...now].filter((l) => !was.has(l));
    const extra = [...was].filter((l) => !now.has(l));
    const dateOff = entries.filter((e) => was.has(e.loc) && prev.get(e.loc) !== e.lastmod);
    if (missing.length) problems.push(`${site.sitemap}：入っていないページ ${missing.length}（${missing.slice(0, 5).join(' ')}${missing.length > 5 ? ' ほか' : ''}）`);
    if (extra.length) problems.push(`${site.sitemap}：もう無いページ ${extra.length}（${extra.slice(0, 5).join(' ')}）`);
    const hard = dateOff.filter((e) => e.declared);
    const soft = dateOff.filter((e) => !e.declared);
    if (hard.length) problems.push(`${site.sitemap}：最終更新の日付と lastmod が違う ${hard.length}（${hard.map((e) => `${e.file} ${prev.get(e.loc)}→${e.lastmod}`).join(' ')}）`);
    if (soft.length) notes.push(`${site.sitemap}：最終更新の日付を持たないページの lastmod が進む ${soft.length}（${soft.map((e) => `${e.file} ${prev.get(e.loc)}→${e.lastmod}`).join(' ')}）`);
    if (!missing.length && !extra.length && !hard.length && !soft.length) problems.push(`${site.sitemap}：形が今の生成と違う`);
  }
  return { site, before, after, count: entries.length };
}

const results = SITES.map(build);

// 公開に出るディレクトリの html で、入れるか外すかが決まっていないもの
const loose = FILES.filter((f) => f.endsWith('.html') && DEPLOYED.some((d) => (d.endsWith('/') ? f.startsWith(d) : f === d)))
  .filter((f) => !covered.has(f) && !excludedBy(f));
if (loose.length) problems.push(`入れるか外すかが決まっていない公開の html ${loose.length}（${loose.join(' ')}）：scripts/build-sitemaps.mjs の SITES か EXCLUDE に足す`);

for (const r of results) console.log(`${r.site.sitemap}: ${r.count} URL`);
for (const n of notes) console.log(`知らせ：${n}`);

if (CHECK) {
  if (problems.length) {
    for (const p of problems) console.log(`NG：${p}`);
    console.log('直し方：node scripts/build-sitemaps.mjs');
    process.exitCode = 1;
  } else {
    console.log('sitemap は今の公開ページと合っている');
  }
} else {
  for (const r of results) if (r.before !== r.after) writeFileSync(join(ROOT, r.site.sitemap), r.after);
  const changed = results.filter((r) => r.before !== r.after).map((r) => r.site.sitemap);
  console.log(changed.length ? `書いた：${changed.join(', ')}` : '変わりなし');
  if (loose.length) { console.error(problems[problems.length - 1]); process.exitCode = 1; }
}
