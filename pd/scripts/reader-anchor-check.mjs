#!/usr/bin/env node
// reader-anchor-check.mjs — READER 公開ページの内部アンカー健全性チェック (#8)
//
// 動機: energy-flow READER で本文の「§2/§3/§4/§5」等の相互参照がプレーンテキストの
// ままクリックできない欠陥が公開まで通ってしまった（回遊性/内部リンク健全性が
// 品質ループのブラインドスポットだった）。その回帰を構造的に防ぐ。
//
// 検査対象: reader/*.html と translations/*.html（訳のページ・2026-11-30）の内部リンク href="#..." が、同ページ内の実在 id に
// 解決するか。解決しない（宙に浮いた）リンクがあれば FAIL する。
// ページをまたぐリンク href="<ほかの読み物>.html#..." も、行き先のページの実在 id に
// 解決するかを見る（2026-11-10・#111。Love駆動開発の章題が変わって、ほかの読み物からの
// リンク 5 本が切れたまま PASS していた）。行き先のファイルが reader/ に無いものも FAIL。
// build-reader-lp.py は pandoc の gfm_auto_identifiers で見出し id を振るため、
// 正本 MD 側で節見出しに合わせて手書きした <a href="#..."> がズレると壊れる。
//
// exit 0 = OK / exit 1 = 破損アンカーあり

import { readFileSync, readdirSync, existsSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { join, dirname } from 'node:path';
import { fileURLToPath } from 'node:url';

const pdRoot = join(dirname(fileURLToPath(import.meta.url)), '..');
// 訳のページは translations/ にある（2026-11-30）。reader/ と translations/ を一緒に見る。
// ページの鍵は「ディレクトリ/名前.html」。
// AI協働のノートは ai-collab/ にある（2026-12-18）
const DIRS = ['reader', 'ai-collab', 'joushiki', 'translations'].filter((d) => existsSync(join(pdRoot, d)));

if (!DIRS.includes('reader')) {
  console.log('SKIP — reader/ なし');
  process.exit(0);
}

// git が追うファイルと add 前の新しいファイルだけ（.gitignore で無視されたものは見ない。2026-12-17）
const known = new Set(execFileSync('git', ['ls-files', '-z', '--cached', '--others', '--exclude-standard', '--', ...DIRS], { cwd: pdRoot, encoding: 'utf8' }).split('\0').filter(Boolean));
const files = DIRS.flatMap((d) => readdirSync(join(pdRoot, d)).filter((x) => x.endsWith('.html')).map((x) => `${d}/${x}`)).filter((f) => known.has(f));
if (!files.length) {
  console.log('SKIP — reader/*.html なし');
  process.exit(0);
}

const decode = (x) => { try { return decodeURIComponent(x); } catch { return x; } };
// 属性のクオート（" / '）と大小文字（id/ID・href/HREF）を許容して捕捉する。
// ダブルクオート小文字限定だと、将来 build や手書きが href='#..' や HREF を出した
// 場合に壊れアンカーを見逃す（偽陰性）——今回直した「観点の穴」の縮小版を塞ぐ。
const pages = new Map();
for (const f of files) {
  const html = readFileSync(join(pdRoot, f), 'utf8');
  const ids = new Set(
    [...html.matchAll(/\bid\s*=\s*(["'])(.*?)\1/gi)].map((m) => m[2]),
  );
  pages.set(f, { html, ids });
}

let broken = 0;
let totalLinks = 0;
let totalCross = 0;
for (const f of files) {
  const { html, ids } = pages.get(f);
  // 内部リンク（href="#..." で "#" 単独は除外）。decodeURIComponent で
  // %エンコードされたマルチバイト id にも対応する。
  const hrefs = [...html.matchAll(/\bhref\s*=\s*(["'])#(.*?)\1/gi)]
    .map((m) => decode(m[2]))
    .filter((h) => h);
  totalLinks += hrefs.length;
  const missing = hrefs.filter((h) => !ids.has(h)).map((h) => `#${h}`);
  // ページをまたぐリンク（同じディレクトリの <名前>.html#id と、../reader/・../translations/ の <名前>.html#id。URL は見ない）。
  const here = f.split('/')[0];
  const cross = [...html.matchAll(/\bhref\s*=\s*(["'])(?:\.\/|\.\.\/(reader|ai-collab|joushiki|translations)\/)?([^"'\/:#?]+\.html)#(.*?)\1/gi)]
    .map((m) => [`${m[2] || here}/${decode(m[3])}`, decode(m[4])])
    .filter(([, h]) => h);
  totalCross += cross.length;
  for (const [page, h] of cross) {
    const target = pages.get(page);
    if (!target) missing.push(`${page}#${h}（行き先のページが無い）`);
    else if (!target.ids.has(h)) missing.push(`${page}#${h}`);
  }
  if (missing.length) {
    broken += missing.length;
    console.log(`  [FAIL] ${f}: ${missing.length} 件の破損アンカー`);
    for (const h of [...new Set(missing)]) console.log(`         → ${h}`);
  } else {
    console.log(`  [PASS] ${f}: 内部アンカー ${hrefs.length} 件・ページをまたぐアンカー ${cross.length} 件すべて解決`);
  }
}

console.log('');
if (broken) {
  console.log(`NG — 破損アンカー ${broken} 件（正本 MD のリンクを、行き先の見出し id に合わせて修正）`);
  process.exit(1);
}
console.log(`OK — reader ${files.length} ページ・内部アンカー ${totalLinks} 件・ページをまたぐアンカー ${totalCross} 件すべて解決`);
process.exit(0);
