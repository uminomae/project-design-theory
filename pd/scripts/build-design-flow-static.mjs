// デザインフローの図の静的な写しを、JSON（pd/src/content/design-flow.json）から作る。JSON の正本は pd/knowledge/research/home-flow-map/DESIGN-FLOW.md（pd/scripts/build-design-flow-json.py が JSON を作る）。
//
//   node pd/scripts/build-design-flow-static.mjs          # 写しを書き直す（印のある置き場の全部）
//   node pd/scripts/build-design-flow-static.mjs --check  # 写しが JSON と食い違えば 1 で終わる（scripts/check.sh）
//   node pd/scripts/build-design-flow-static.mjs --ogp    # 共有画像 pd/assets/ogp/design-flow.png も作り直す（rsvg-convert が要る）
//   node pd/scripts/build-design-flow-static.mjs --ogp-make  # 作り方の図の共有画像 pd/assets/ogp/design-flow-make.png を作り直す（図が縦長なので、三つの動作の字を左に大きく添える）
//
// 何のためか：図は pd/src/ui/design-flow.js が JS で描くので、そのままでは静的な HTML に図もリンクも無く、
// 検索エンジンと AI が読めない。そこで、同じ関数（renderDesignFlow）で日本語の図を描き、置き場の中の印
// <!--design-flow:static-->…<!--/design-flow:static--> のあいだに先に入れておく。JS は、言語が変わったときと、
// 小窓に写されて id が外れたときだけ描き直す（容器の data-design-flow-rendered="ja" で見分ける）。
// 素朴体験の図（design-flow-naive.json・正本 NAIVE-FLOW.md）は、印 <!--design-flow:naive-->…<!--/design-flow:naive--> に同じく入れる（id は dfn-。2026-12-09）。
// デザインフローの作り方の図（design-flow-make.json。正本はこの JSON）は、印 <!--design-flow:make-->…<!--/design-flow:make--> に同じく入れる（id は dfm-。2026-12-25）。
// 作り方の図の題も JSON の title から入れる：読み物は印 <!--design-flow:make_title-->…<!--/design-flow:make_title-->、HOME は h3 と site-data.mjs の overview.make.title（日英）。
// 三段のループ図（design-levels.svg。正本はこの SVG）は、印 <!--design-flow:levels-->…<!--/design-flow:levels--> に同じく入れる。何のページか・何の目次かを、冒頭で示す図（2026-12-25）。
// As-Is から To-Be へ進む途中の三つの輪の図（asis-tobe-loops.svg。正本はこの SVG。広い幅と狭い幅の二枚）は、印 <!--design-flow:loops-->…<!--/design-flow:loops--> に同じく入れる（2026-12-30）。
// 図の説明文（図の下に見せる文・題の隣の i の小窓の箇条）の正本は src/content/figure-notes.json の一つ。HOME の印（home_…）・site-data.mjs の figure-notes の印（日英）・読み物の印（flow_cap・flow_read・make_note・make_read）へ写す（2026-12-25）。
// 新しいページに図を置くとき：md に置き場（<div data-design-flow="make" data-design-flow-rendered="ja">）と印を書き、雛形で design-flow.js を読む。印のあるファイルは自動で拾う（一覧に足さなくてよい）。
// ブログの記事（blog/）は、書いた時点の記録なので拾わない。図は画像で貼り、あとから図が変わっても直さない（2026-12-25）。
// 独立ページ（reader/design-flow.html）のリンクの一覧も、印 design-flow:links で同じく作る。desc の印も使えるが、独立ページの「図の読み方」は正本の md に「です・ます」で書く（2026-12-09）。
// リンク先は、置き場のページからの相対の道にする（HOME は reader/…、読み物は ../reader/…）。
// 読み物の md を直したら、続けて python3 pd/scripts/build-reader-lp.py で HTML を作り直す（この --check は両方を見る）。
import { readFileSync, readdirSync, writeFileSync } from 'node:fs';
import { execFileSync } from 'node:child_process';
import { fileURLToPath, pathToFileURL } from 'node:url';
import path from 'node:path';

const here = path.dirname(fileURLToPath(import.meta.url));
const pd = path.resolve(here, '..');
const repo = path.resolve(pd, '..');

// 必ず印がある置き場（印が消えたら止める）。prefix は、そのページからサイトの根（pd/）への道
const REQUIRED = [
    { file: 'pd/index.html', prefix: '' },
    { file: 'pd/knowledge/research/susumekata/READER-susumekata.md', prefix: '../' },
    { file: 'pd/reader/susumekata.html', prefix: '../' },
    { file: 'pd/knowledge/research/design-flow/READER-design-flow.md', prefix: '../' },
    { file: 'pd/reader/design-flow.html', prefix: '../' },
    { file: 'pd/knowledge/research/asis-tobe-loops/READER-asis-tobe-loops.md', prefix: '../' },
    { file: 'pd/reader/asis-tobe-loops.html', prefix: '../' },
];

// ほかの置き場は、読み物の正本と、組んだ HTML から、印のあるものを拾う
function findPlaces() {
    const known = new Set(REQUIRED.map((p) => p.file));
    const candidates = [];
    const research = 'pd/knowledge/research';
    for (const dir of readdirSync(path.join(repo, research), { withFileTypes: true })) {
        if (!dir.isDirectory()) continue;
        for (const name of readdirSync(path.join(repo, research, dir.name))) {
            if (/^READER-.*\.md$/.test(name)) candidates.push(`${research}/${dir.name}/${name}`);
        }
    }
    for (const dir of ['pd/reader', 'pd/ai-collab', 'pd/joushiki']) {
        for (const name of readdirSync(path.join(repo, dir))) if (name.endsWith('.html')) candidates.push(`${dir}/${name}`);
    }
    return candidates
        .filter((file) => !known.has(file) && /<!--design-flow:\w+-->/.test(readFileSync(path.join(repo, file), 'utf8')))
        .map((file) => ({ file, prefix: '../' }));
}
const FILES = [...REQUIRED, ...findPlaces()];

// design-flow.js は読み込むと図を据えに行くので、据える先の無い document を置いてから読む
globalThis.document = {
    readyState: 'loading',
    addEventListener() {},
    documentElement: { lang: 'ja' },
};
const mod = await import(pathToFileURL(path.join(pd, 'src/ui/design-flow.js')).href);
// 図の説明文は figure-notes.json の一つ。写すときは、先に図の JSON（読み上げ用の説明 desc）へ入れてから読む。フローと素朴体験の図は build-design-flow-json.py が、作り方の図は下で入れる（2026-12-25）
const check = process.argv.includes('--check');
const stale = [];
const notes = JSON.parse(readFileSync(path.join(pd, 'src/content/figure-notes.json'), 'utf8'));
if (!check) execFileSync('python3', ['-I', path.join(pd, 'scripts/build-design-flow-json.py')], { stdio: 'inherit' });
const data = JSON.parse(readFileSync(path.join(pd, 'src/content/design-flow.json'), 'utf8'));
const naive = JSON.parse(readFileSync(path.join(pd, 'src/content/design-flow-naive.json'), 'utf8'));
const make = JSON.parse(readFileSync(path.join(pd, 'src/content/design-flow-make.json'), 'utf8'));
if (JSON.stringify(make.desc) !== JSON.stringify(notes.make.desc)) {
    if (check) stale.push('pd/src/content/design-flow-make.json：desc が figure-notes.json と食い違う');
    else {
        const file = path.join(pd, 'src/content/design-flow-make.json');
        const { ja, en } = notes.make.desc;
        const line = `  "desc": {"ja": ${JSON.stringify(ja)}, "en": ${JSON.stringify(en)}},`;
        writeFileSync(file, readFileSync(file, 'utf8').replace(/^  "desc": .*$/m, () => line));
        make.desc = notes.make.desc;
        console.log('書いた：pd/src/content/design-flow-make.json（desc）');
    }
}
const levels = readFileSync(path.join(pd, 'src/content/design-levels.svg'), 'utf8').trim();
const loops = readFileSync(path.join(pd, 'src/content/asis-tobe-loops.svg'), 'utf8').trim();
const siteRoot = pathToFileURL(pd + '/').href;

function esc(value) {
    return String(value).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
}

function drawStatic(prefix, set = data, tag = 'dfs-') {
    const box = { innerHTML: '', dataset: {} };
    mod.renderDesignFlow(box, set, 'ja');
    // 描くたびに id の番号が進むので、静的な写しは dfs-（素朴体験の図は dfn-）にそろえる（JS が描く df1- などと重ならない）
    return box.innerHTML.split(siteRoot).join(prefix).replace(/\bdf\d+-/g, tag);
}

function linkList(prefix) {
    const items = data.texts.filter((t) => t.href).map((t) =>
        `<li><a href="${esc(prefix + t.href)}">${esc(t.ja.replace(/<br>/g, '').replace(/↗$/, ''))}</a></li>`);
    return `<ul class="df-links">${items.join('')}</ul>`;
}

// 図の説明文（figure-notes.json）。HTML の小さな部品（リンク）をそのまま書けるので、エスケープしない
const readItems = (name, place) => notes[name].read.filter((item) => item.on.includes(place));
const capOf = (name, lang) => notes[name].cap[lang] + (notes[name].note ? (lang === 'en' ? ' ' : '') + notes[name].note[lang] : '');
const readList = (name) => `<ul>${readItems(name, 'page').map((item) => `<li>${item.ja}</li>`).join('')}</ul>`;
const homeButton = (name) => `<button type="button" class="info-i" data-figure-reading="pd-${name}-reading" aria-haspopup="dialog" data-i18n-aria-label-key="overview.${name}.readTitle" aria-label="${esc(notes[name].readTitle.ja)}"></button>`;
const homeCap = (name) => `<figcaption class="pd-flow__cap" data-i18n-key="overview.${name}.cap">${capOf(name, 'ja')}</figcaption>`;
const homeDialog = (name) => `<dialog id="pd-${name}-reading" class="fig-reading" aria-labelledby="pd-${name}-reading-title">
        <div class="fig-reading__inner">
            <div class="howto-modal__header">
                <h2 id="pd-${name}-reading-title" data-i18n-key="overview.${name}.readTitle">${notes[name].readTitle.ja}</h2>
                <button class="modal__close" type="button" data-i18n-aria-label-key="modal.close" aria-label="閉じる">
                    <svg width="16" height="16" viewBox="0 0 16 16" fill="none"><path d="M4 4l8 8M12 4l-8 8" stroke="currentColor" stroke-width="1.3" stroke-linecap="round"/></svg>
                </button>
            </div>
            <ul class="fig-reading__list">
${readItems(name, 'home').map((item, i) => `                <li data-i18n-key="overview.${name}.read${i + 1}">${item.ja}</li>`).join('\n')}
            </ul>
        </div>
    </dialog>`;
// 小窓を持つ図だけ（素朴体験の図は、添え書きも i も置かない）
const NOTE_NAMES = Object.keys(notes).filter((name) => notes[name].read);

const BLOCKS = {
    flow_title: () => esc(data.title.ja),
    flow_cap: () => capOf('flow', 'ja'),
    flow_read: () => readList('flow'),
    make_note: () => notes.make.note.ja,
    make_read: () => readList('make'),
    home_flow_i: () => homeButton('flow'),
    home_make_i: () => homeButton('make'),
    home_flow_cap: () => homeCap('flow'),
    home_make_cap: () => homeCap('make'),
    home_readings: () => NOTE_NAMES.map(homeDialog).join('\n    '),
    static: (prefix) => drawStatic(prefix),
    desc: () => `<p>${esc(data.desc.ja)}</p>`,
    links: (prefix) => linkList(prefix),
    naive: (prefix) => drawStatic(prefix, naive, 'dfn-'),
    make: (prefix) => drawStatic(prefix, make, 'dfm-'),
    make_title: () => esc(make.title.ja),
    levels: () => levels,
    loops: () => loops,
};

// HOME の題は言語の切り替え（data-i18n-key）で出すので、印でなく、鍵の所を JSON の title で置き換える
const TITLE_KEY = 'overview.make.title';
function syncHomeTitle(check) {
    const jobs = [
        ['pd/index.html', new RegExp(`(data-i18n-key="${TITLE_KEY}">)[^<]*(<)`, 'g'), [esc(make.title.ja)]],
        ['pd/src/content/site-data.mjs', new RegExp(`("${TITLE_KEY}": ")[^"\\n]*(")`, 'g'), [make.title.ja, make.title.en]],
    ];
    for (const [file, pattern, values] of jobs) {
        const full = path.join(repo, file);
        const text = readFileSync(full, 'utf8');
        let i = 0;
        const out = text.replace(pattern, (whole, before, after) => `${before}${values[i++] ?? ''}${after}`);
        if (i !== values.length) stale.push(`${file}：${TITLE_KEY} が ${values.length} か所でない（${i} か所）`);
        else if (out !== text && check) stale.push(`${file}：作り方の図の題が JSON と食い違う`);
        else if (out !== text) {
            writeFileSync(full, out);
            console.log(`書いた：${file}（題）`);
        }
    }
}

// HOME の言語の切り替えの文（site-data.mjs）の、figure-notes の印のあいだを書き直す
function syncNoteTexts(check) {
    const file = 'pd/src/content/site-data.mjs';
    const full = path.join(repo, file);
    const text = readFileSync(full, 'utf8');
    let out = text;
    for (const lang of ['ja', 'en']) {
        const lines = NOTE_NAMES.flatMap((name) => [
            ['cap', capOf(name, lang)],
            ['readTitle', notes[name].readTitle[lang]],
            ...readItems(name, 'home').map((item, i) => [`read${i + 1}`, item[lang]]),
        ].map(([key, value]) => {
            if (!value) stale.push(`figure-notes.json：${name} の ${key} に ${lang} が無い`);
            return `    "overview.${name}.${key}": ${JSON.stringify(value ?? '')},\n`;
        }));
        const pattern = new RegExp(`(/\\* figure-notes:${lang} \\*/\\n)[\\s\\S]*?(    /\\* /figure-notes:${lang} \\*/)`);
        if (!pattern.test(out)) stale.push(`${file}：印 figure-notes:${lang} が見つからない`);
        out = out.replace(pattern, (whole, before, after) => before + lines.join('') + after);
    }
    if (out === text) return;
    if (check) stale.push(`${file}：図の説明文が figure-notes.json と食い違う`);
    else {
        writeFileSync(full, out);
        console.log(`書いた：${file}（図の説明文）`);
    }
}

function fill(text, prefix) {
    let count = 0;
    const out = text.replace(/<!--design-flow:(\w+)-->[\s\S]*?<!--\/design-flow:\1-->/g, (whole, name) => {
        if (!BLOCKS[name]) return whole;
        count += 1;
        return `<!--design-flow:${name}-->${BLOCKS[name](prefix)}<!--/design-flow:${name}-->`;
    });
    return { out, count };
}

for (const { file, prefix } of FILES) {
    const full = path.join(repo, file);
    const text = readFileSync(full, 'utf8');
    const { out, count } = fill(text, prefix);
    if (!count) {
        stale.push(`${file}：印 <!--design-flow:…--> が見つからない`);
        continue;
    }
    if (out === text) continue;
    if (check) stale.push(`${file}：図か説明文の写しが JSON と食い違う`);
    else {
        writeFileSync(full, out);
        console.log(`書いた：${file}`);
    }
}
syncHomeTitle(check);
syncNoteTexts(check);

// rsvg-convert は CSS 変数と color-mix を読めないので、既定の色に直し、混ぜた色を計算して入れる（読めないと箱が黒くなる）
function plainColors(svg) {
    const rgb = (hex) => (hex.length === 4 ? [...hex.slice(1)].map((c) => c + c) : hex.slice(1).match(/../g)).map((c) => parseInt(c, 16));
    let out = svg.replace(/var\(--[\w-]+, (#[0-9a-f]{3,6})\)/g, '$1');
    for (let before = ''; before !== out;) {
        before = out;
        out = out.replace(/color-mix\(in srgb, (#[0-9a-f]{3,6}) (\d+)%, (#[0-9a-f]{3,6})\)/g, (whole, a, n, b) => {
            const [p, q] = [rgb(a), rgb(b)];
            return '#' + p.map((v, i) => Math.round((v * n + q[i] * (100 - n)) / 100).toString(16).padStart(2, '0')).join('');
        });
    }
    if (/color-mix|var\(/.test(out)) throw new Error('共有画像：直せない色の指定が残っている');
    return out;
}

// 共有画像（1200×630）。白い地に図を置く
function writeOgp(name, set, { center = 600, side = '' } = {}) {
    const svg = plainColors(drawStatic('', set).match(/<svg[\s\S]*<\/svg>/)[0]
        .replace(/ style="[^"]*"/, '')
        .replace(/fill="currentColor"/g, 'fill="#1d1b17"')
        .replace(/<style>[\s\S]*?<\/style>/, ''));
    const [, , vw, vh] = set.viewBox;
    const h = 600;
    const w = Math.round((vw / vh) * h);
    const page = `<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" font-family="Hiragino Sans, Hiragino Kaku Gothic ProN, sans-serif">`
        + `<rect width="1200" height="630" fill="#fbfaf7"/>`
        + side
        + svg.replace('<svg ', `<svg x="${center - w / 2}" y="15" width="${w}" height="${h}" `)
        + '</svg>';
    const tmp = path.join(process.env.TMPDIR || '/tmp', `${name}-ogp.svg`);
    writeFileSync(tmp, page);
    execFileSync('rsvg-convert', ['-w', '1200', '-h', '630', '-o', path.join(pd, `assets/ogp/${name}.png`), tmp]);
    console.log(`書いた：pd/assets/ogp/${name}.png`);
}
if (process.argv.includes('--ogp')) writeOgp('design-flow', data);
if (process.argv.includes('--ogp-make')) {
    const words = ['指し示す', 'つなぐ', '名付ける'];
    const side = words.map((word, i) => `<text x="120" y="${195 + i * 155}" font-size="104" font-weight="600" fill="#b04050">${word}</text>`).join('');
    writeOgp('design-flow-make', make, { center: 890, side });
}

if (stale.length) {
    console.error(stale.join('\n'));
    console.error('直し方：node pd/scripts/build-design-flow-static.mjs のあと python3 pd/scripts/build-reader-lp.py');
    process.exit(1);
}
