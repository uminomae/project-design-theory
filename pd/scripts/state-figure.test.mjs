/**
 * 心の状態遷移の図の部品（pd/src/state-figure.js）の試験。
 * 使い方：node --test pd/scripts/state-figure.test.mjs
 *
 * 公開ページの文と Claude に渡す文を仕様として引き（文が変わったら落ちる）、図の部品がそのとおりかを見る。
 * 値と判定の正本（state-core.json・build-state-core-svg.py）とも照らす。
 */
import { readFile } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { PROPS, LEVELS, MAX_SCENES, judge, check, draw, drawNarrow, overlap, wrap, widthOf, missingQuotes } from '../src/state-figure.js';

const at = p => new URL(`../${p}`, import.meta.url);
const read = p => readFile(at(p), 'utf8');
const json = async p => JSON.parse(await read(p));
const DIR = 'knowledge/research/state-figure/';
const melos = await json(`${DIR}sample-melos.json`), frieren = await json(`${DIR}sample-frieren.json`), mitsui = await json(`${DIR}sample-mitsui.json`);
const core = await json('knowledge/research/project-pattern-state/state-core.json');
const page = async n => (await read(`reader/${n}.html`)).replace(/<[^>]+>/g, '');
const says = (body, s) => assert.ok(body.includes(s), `ページの文が変わった：${s}`);
const texts = svg => [...svg.matchAll(/<text[^>]*>([^<]*)<\/text>/g)].map(m => m[1]);
const circles = svg => [...svg.matchAll(/<circle[^>]* r="42"[^>]*>/g)].map(m => m[0]);

const scene = (名, 囚われ, 圧, more = {}) => ({ 名, 添え: '', 恐れ: '値打ちが無いと見られること', 囚われ: [囚われ, ''], 耐性: ['ぎりぎり', ''], 圧: [圧, ''], 支え: 'いない', ...more });
const fall = (more = {}) => ({ 能動: ['続ける', ''], 静か: false, 動き: 'Falling', なる: ['揺れる', ''], ...more });
const story = (場面, 矢印, 目標 = { はじめ: '届ける', あと: null }) => ({ 人: '人', 問い: '問い', 幅: '一日', 目標, 場面, 矢印 });

test('状態の名前は、図の正本のコードと、全部の組で同じ', () => {
  const script = fileURLToPath(at('scripts/build-state-core-svg.py'));
  const pairs = LEVELS.囚われ.slice(0, 3).flatMap(h => LEVELS.圧.slice(0, 4).map(p => [h, p]));
  const code = 'import importlib.util,json,sys\ns=importlib.util.spec_from_file_location("c",sys.argv[1]);m=importlib.util.module_from_spec(s);s.loader.exec_module(m)\nprint(json.dumps([list(m.PROPS),[m.judge(*p) for p in json.loads(sys.argv[2])]]))';
  const [props, names] = JSON.parse(execFileSync('python3', ['-I', '-B', '-c', code, script, JSON.stringify(pairs)], { encoding: 'utf8' }));
  assert.deepEqual(PROPS, props);
  pairs.forEach((p, i) => assert.equal(judge(...p), names[i] ?? '名前が無い', p.join('・')));
});

test('見本の値は、正本の場面の値と同じ', () => {
  for (const [name, d] of [['メロス', melos], ['フリーレン', frieren]]) {
    const q = core.事例[name], use = Object.entries(q.場面).filter(([k]) => !(q.図.省く ?? []).includes(k));
    use.forEach(([k, v], i) => {
      const s = d.場面[i];
      assert.deepEqual([s.囚われ[0], s.圧[0]], v.判定, k);
      assert.deepEqual([s.恐れ, s.囚われ[1], s.耐性[1], s.圧[1], s.支え], PROPS.map(p => v[p]), k);
    });
  }
});

test('ページの「丸が状態、まっすぐな矢印が能動、破線の矢印が Falling」のとおりに描く', async () => {
  says(await read('reader/state-loop-cases.html'), '左下が現状、右上が目標・成果。丸が状態、まっすぐな矢印が能動、破線の矢印が Falling。');
  const svg = draw(melos);
  assert.equal(circles(svg).length, melos.場面.length + 1);                       // 状態の丸と、目標の丸
  for (const w of ['現状（As-Is）', '目標・成果（To-Be）', 'はじめの目標', 'いつも', '抱えて', '？']) assert.ok(texts(svg).includes(w), w);
  assert.equal((svg.match(/stroke="#2e3a6e" stroke-width="8" marker-end/g) ?? []).length, 1 + 3);   // 凡例と、能動の三本
  assert.equal((svg.match(/stroke-width="3" stroke-dasharray="3 6"/g) ?? []).length, 1);            // まどろむ（静か）
  assert.equal((svg.match(/stroke-width="8" stroke-dasharray="14 7"/g) ?? []).length, 1 + 1);       // 凡例と、変わっているの一本
});

test('ページの「分からないものは読めない」「表に無ければ名前が無い」のとおりに見せる', async () => {
  const loop = await page('psyche-asis-loop');
  says(loop, '分からないものは「読めない」と書いて、空けておきます。');
  says(loop, '表に無ければ「名前が無い」');
  assert.equal(judge('中くらい', '超える'), '名前が無い');
  assert.equal(judge('中くらい', '読めない'), '読めない');
  assert.equal(judge('強い', '読めない'), '守っている');
  const d = story([scene('一', '中くらい', '超える'), scene('二', '読めない', '迫る')], [fall()]);
  assert.ok(texts(draw(d)).includes('名前が') && texts(draw(d)).includes('？'));
});

test('ページの「目標は、途中で変わることもあります」のとおり、変わる形と変わらない形を描く', async () => {
  says(await page('state-loop'), '目標は、途中で変わることもあります。');
  const s = [scene('一', '中くらい', '小さい'), scene('二', '中くらい', '迫る')];
  assert.ok(!texts(draw(story(s, [fall()]))).includes('はじめの目標'));
  assert.ok(texts(draw(story(s, [fall()], { はじめ: '届ける', あと: '待つ', 変わる場面: 2 }))).includes('はじめの目標'));
});

test('決まった物語の形でなくても、字が重ならずに描ける', () => {
  const kinds = {
    '恐れが途中で替わる': story([scene('一', '中くらい', '小さい'), scene('二', '中くらい', '迫る', { 恐れ: '見捨てられること' })], [fall()]),
    '終わりで囚われが強まる': story([scene('一', 'ゆるい', '小さい'), scene('二', '中くらい', '迫る'), scene('三', '強い', '超える')], [fall(), fall()]),
    '一度もゆるまない': story([scene('一', '強い', '超える'), scene('二', '強い', '小さい')], [fall({ 能動: null })]),
    '六つの場面と、上限の長さの字': story(Array.from({ length: MAX_SCENES }, (_, i) => scene('十字の長さの場面の名', '中くらい', '迫る', { 添え: '十字の長さのそのとき', 支え: 'いるが、活用しているかは、この文章からは読めない' })),
      Array.from({ length: MAX_SCENES - 1 }, () => fall({ 能動: ['七字のしたこと', '九字の長さの添え語'], なる: ['七字のなること', '十字の長さの添えの語'] })), { はじめ: '九字の長さの目標だ', あと: '九字の長さの変わる', 変わる場面: 4, 変わり方: '十字の長さの変わり方' }),
  };
  for (const [k, d] of [...Object.entries(kinds), ['メロス', melos], ['フリーレン', frieren], ['三井', mitsui]]) {
    assert.deepEqual(check(d), [], k);
    assert.equal(overlap(d), 0, k);
    for (const svg of [draw(d), drawNarrow(d)]) assert.ok(!/NaN|undefined|null/.test(svg), k);
  }
  assert.ok(texts(draw(kinds['恐れが途中で替わる'])).includes('見捨てられること'));
});

test('五つのプロパティが欠けたら描かない。ゆるんでいない「変わっている」も返す', () => {
  for (const p of PROPS) {
    const d = structuredClone(melos); delete d.場面[1][p];
    assert.ok(check(d).some(s => s.includes(p)), p);
    assert.throws(() => draw(d));
  }
  const 値 = scene('', 'ゆるい', '小さい');
  assert.ok(check(story([scene('一', 'ゆるい', '小さい'), scene('二', '強い', '超える')], [fall({ 動き: '変わっている', 値 })])).some(s => s.includes('ゆるんでいない')));
  for (const bad of [null, [], {}, { 描けない: 'わけ' }, story([scene('一', '弱い', '小さい')], [])]) assert.ok(check(bad).length);
});

test('受け取った字は、図の中で命令として働かない', () => {
  const d = structuredClone(melos); d.人 = '"><script>x</script>'; d.場面[0].名 = '<img onerror=x>';
  for (const svg of [draw(d), drawNarrow(d)]) assert.ok(!/<script|<img/.test(svg));
});

test('折った行は幅に収まり、字は落ちない', () => {
  const s = '「間に合う、間に合わぬは問題でないのだ」と言って、日が沈むまで走りつづけるのをやめない。';
  const rows = wrap(s, 140, 14);
  assert.equal(rows.join(''), s);
  for (const r of rows) assert.ok(widthOf(r, 14) <= 140 && !/^[、。」]/.test(r), r);
});

test('文章に無い引用を見つける。ふりがなは外して比べる', () => {
  const d = story([scene('一', '中くらい', '小さい', { 支え: '「佳い友」' }), scene('二', '中くらい', '迫る', { 支え: '「よき友人」' })], [fall()]);
  assert.deepEqual(missingQuotes(d, 'あの佳《よ》い友（とも）が'), ['よき友人']);
});

test('Claude に渡す文は、図の部品と同じ言葉で頼む', async () => {
  const ask = await read(`${DIR}ask-figure.txt`);
  LEVELS.囚われ.slice(0, 3).concat(LEVELS.耐性.slice(0, 3), LEVELS.圧.slice(0, 4), PROPS, ['読めない', 'Falling', '変わっている', '変わる場面', '静か']).forEach(w => assert.ok(ask.includes(w), w));
  assert.ok(ask.trimEnd().endsWith('【読む文章】'));
});

test('試作とサイトのページの一覧は、値の言葉も状態の名前も、コードと同じ', async () => {
  for (const app of [await readFile(new URL('../../docs/tools/state-figure-app.html', import.meta.url), 'utf8'), await read(`${DIR}READER-state-figure.md`)]) {   // 試作と、サイトのページの正本
  const plain = app.replace(/<[^>]+>/g, '');
  const rows = [...app.matchAll(/<tr data-hold="([^"]+)" data-press="([^"]+)">(?:<th scope="row">|<td>)([^<]+)</g)];
  assert.equal(rows.length, 5);
  const seen = new Map();
  for (const [, holds, presses, name] of rows) for (const h of holds.split(' ')) for (const p of presses.split(' ')) { assert.equal(judge(h, p), name, `${h}・${p}`); seen.set(`${h}|${p}`, name); }
  // 一覧に無い組は、「？」（読めない）だけ
  for (const h of LEVELS.囚われ) for (const p of LEVELS.圧) if (!seen.has(`${h}|${p}`)) assert.equal(judge(h, p), '読めない', `${h}・${p}`);
  const words = k => LEVELS[k].slice(0, -1);
  for (const w of [words('囚われ').reverse(), words('耐性'), words('圧')]) says(plain, w.join(' / '));
  const model = await page('state-loop');
  for (const s of ['すらすら答える', '言葉に詰まる', 'むっとして、話を変える', '「まだ決まっていません」と言い、一緒に考える']) { says(model, s); says(app, s); }
  }
});

test('リンクに入れる英語の文は、決めた言葉を全部持ち、URL を付けても長さの限りに収まる', async () => {
  const link = (await read(`${DIR}ask-figure-link.txt`)).trim(), js = await read('src/reader-state-figure.js');
  for (const w of [...PROPS, ...Object.values(LEVELS).flat(), '人', '問い', '幅', '目標', 'はじめ', 'あと', '変わる場面', '変わり方', '場面', '名', '添え', '矢印', '能動', '静か', '動き', 'なる', '値', 'Falling', '変わっている', '描けない']) assert.ok(link.includes(w), w);
  const [, from] = js.match(/FROM_URL = '([^']+)'/), max = Number(js.match(/URL_MAX = (\d+)/)[1]);
  const url = `https://claude.ai/new?q=${encodeURIComponent(`${link}\n${from}\n`)}`;
  assert.ok(url.length + 700 <= max, `リンクが ${url.length} 字`);
});
