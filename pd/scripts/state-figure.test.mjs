/**
 * 心の状態遷移の図の部品（pd/src/state-figure.js）の試験。
 * 使い方：node --test pd/scripts/state-figure.test.mjs
 *
 * 公開ページの文と Claude に渡す文を仕様として引き（文が変わったら落ちる）、図の部品がそのとおりかを見る。
 * 値と判定の正本（state-core.json・build-state-core-svg.py）とも照らす。
 */
import { readFile, readdir } from 'node:fs/promises';
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';
import { test } from 'node:test';
import { PROPS, LEVELS, ACCEPT, MAX_SCENES, MAX_TOUCH, MOST_TOUCH, tidy, FROM, PLAN, CREDIT, judge, nameOf, check, draw, drawNarrow, hasTouch, touchesOf, overlap, wrap, widthOf, missingQuotes } from '../src/state-figure.js';
import { drawTouch } from '../src/state-figure-touch.js';
import { checkBand, drawBand, meanOf, nearName } from '../src/state-band.js';
import { toCsv, toXlsx, toCjml } from '../src/state-figure-export.js';

const at = p => new URL(`../${p}`, import.meta.url);
const read = p => readFile(at(p), 'utf8');
const json = async p => JSON.parse(await read(p));
const DIR = 'knowledge/research/state-figure/';
const melos = await json(`${DIR}sample-melos.json`), frieren = await json(`${DIR}sample-frieren.json`), mitsui = await json(`${DIR}sample-mitsui.json`), ryouri = await json(`${DIR}sample-ryouriten.json`);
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
  pairs.forEach((p, i) => assert.equal(judge(...p), names[i], p.join('・')));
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

test('ページの「分からないものは読めない」と、モデルのページの仮の名前のとおりに見せる', async () => {
  const loop = await page('psyche-asis-loop');
  says(loop, '分からないものは「読めない」と書いて、空けておきます。');
  says(loop, '表に無ければ「名前が無い」');
  const model = await page('state-loop');
  says(model, '持ちこたえられない（仮）「圧」が「耐性」を超え'); says(model, '葛藤している（仮）');
  assert.equal(judge('中くらい', '超える'), '持ちこたえられない（仮）');
  assert.equal(judge('中くらい', '読めない'), '読めない');
  assert.equal(judge('強い', '読めない'), '守っている');
  const d = story([scene('一', '中くらい', '超える'), scene('二', '読めない', '迫る')], [fall()]);
  assert.ok(texts(draw(d)).includes('持ちこたえ') && texts(draw(d)).includes('？'));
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
  // 比べるのは、すぐ前の場面と、矢印の瞬間。次が読めなくても引けるが、次で強まっていれば返す
  const change = (前, 瞬間, 次) => check(story([scene('一', 前, '小さい'), scene('二', 次, '小さい')], [fall({ 動き: '変わっている', 値: scene('', 瞬間, '小さい') })]));
  for (const ok of [['強い', '中くらい', 'ゆるい'], ['強い', '中くらい', '中くらい'], ['中くらい', 'ゆるい', '読めない']]) assert.deepEqual(change(...ok), [], ok.join('→'));
  for (const [set, w] of [[['中くらい', '中くらい', 'ゆるい'], 'ゆるんでいない'], [['中くらい', '強い', 'ゆるい'], 'ゆるんでいない'], [['強い', 'ゆるい', '強い'], '強まっている'], [['読めない', 'ゆるい', 'ゆるい'], '言えない'], [['強い', '読めない', 'ゆるい'], '言えない']]) assert.ok(change(...set).some(s => s.includes(w)), set.join('→'));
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

test('仮に置いた「中くらい」は、名前に（仮）が付き、ほかの判定の根拠にならない', () => {
  const temp = (more) => scene('仮の所', '中くらい', '小さい', { 囚われ: ['中くらい', '仮。守り方は見えない'], ...more });
  const turn = 囚われ => fall({ 動き: '変わっている', 値: scene('', 囚われ, '小さい') });
  assert.equal(nameOf(temp()), 'いつも通り（仮）');
  for (const svg of [draw(story([temp(), scene('二', '強い', '迫る')], [fall()])), drawNarrow(story([temp(), scene('二', '強い', '迫る')], [fall()]))]) assert.ok(texts(svg).join('').includes('（仮）'));
  const bad = (d, w) => assert.ok(check(d).some(s => s.includes(w)), `${w}：${check(d)}`);
  bad(story([temp({ 圧: ['迫る', ''] }), scene('二', '強い', '迫る')], [fall()]), '圧が小さい場面だけ');
  bad(story([temp(), scene('二', 'ゆるい', '小さい')], [turn('ゆるい')]), '仮に置いた囚われ');
  assert.deepEqual(check(story([scene('一', '強い', '迫る'), temp()], [turn('ゆるい')])), []);      // 次が仮なら、強まり直したとは見ない
  // 置きまちがいは、値を足さずに直し、知らせて描く。元の読みは変えない
  const odd = story([temp({ 圧: ['迫る', ''] }), scene('二', 'ゆるい', '小さい')], [turn('ゆるい')]), { d, notes } = tidy(odd);
  assert.deepEqual([d.場面[0].囚われ[0], d.矢印[0].動き, '値' in d.矢印[0], notes.length], ['読めない', 'Falling', false, 2]);
  assert.deepEqual(check(d), []);
  assert.equal(odd.矢印[0].動き, '変わっている');
  const fine = story([scene('一', '強い', '迫る'), scene('二', 'ゆるい', '小さい')], [turn('ゆるい')]);
  assert.deepEqual(tidy(fine), { d: fine, notes: [] });
  for (const x of [null, [], {}, { 場面: '字', 矢印: [null] }, { 場面: [null] }]) assert.ok(check(tidy(x).d).length);
});

test('終わりの、全部が読めない場面だけは、六つに数えない', () => {
  const six = Array.from({ length: 6 }, (_, i) => scene(`十字の長さの場面の名${i}`, '中くらい', '迫る')), moves = Array.from({ length: 6 }, () => fall());
  const end = scene('終わり', '読めない', '読めない', { 恐れ: '読めない', 耐性: ['読めない', ''], 支え: '読めない' });
  const d = story([...six, end], moves);
  assert.deepEqual(check(d), []);
  assert.equal(overlap(d), 0);
  assert.ok(check(story([...six, scene('七', '中くらい', '迫る')], moves)).some(s => s.includes('場面が 7 個')));
  assert.ok(check(story([null, null], [fall()])).length > 0);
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

test('頼む文の出力の例は、JSON として読め、場面を一つ足せば図に描ける', async () => {
  for (const f of ['ask-figure.txt', 'ask-figure-link.txt', 'ask-touch-link.txt']) {
    const text = await read(`${DIR}${f}`), from = text.search(/^\{\s*"人"/m), d = JSON.parse(text.slice(from, text.indexOf(']\n}', from) > 0 ? text.indexOf(']\n}', from) + 3 : text.indexOf('}]}\n', from) + 3));
    d.場面.push(structuredClone(d.場面[0]));
    d.場面[1].囚われ = ['ゆるい', ''];
    d.目標.変わる場面 = 2;
    if (!Object.keys(d.矢印[0].値).length) d.矢印[0].値 = structuredClone(d.場面[1]);   // 長さの余りが無い文は、値の中身を省き「場面と同じ形」と書く
    for (const p of ['恐れ', '支え']) d.矢印[0].値[p] ||= '字';
    assert.deepEqual(check(d), [], f);
  }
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

test('詳しい手順は、二つのリンクの文から同じ公開の URL で呼ばれ、決めた言葉だけで書いてある', async () => {
  const url = 'https://raw.githubusercontent.com/uminomae/project-design-theory/main/pd/knowledge/research/state-figure/ask-detail.txt';
  for (const f of ['ask-figure-link.txt', 'ask-touch-link.txt']) assert.ok((await read(`${DIR}${f}`)).includes(`First open ${url} `), f);
  const detail = await read(`${DIR}ask-detail.txt`);
  for (const w of [...PROPS, ...LEVELS.囚われ, ...LEVELS.圧, '変わっている', 'Falling', '頼む文に従います']) assert.ok(detail.includes(w), w);
  assert.ok((await read(`${DIR}READER-state-figure.md`)).includes(url));
  // 恐れへ辿る 81 の状況は、心の現状分析手法のページが見せる表の写し。元を直したら、ここも直す
  const grid = JSON.parse(await read('src/content/enneagram-81.json'));
  grid.types.forEach((t, i) => {
    assert.ok(detail.includes(`${t.n} 恐れ：${t.fear}／願い：${t.desire}`), t.name);
    assert.ok(detail.includes(grid.titles[i].map((s, k) => `${k + 1}${s}`).join('・')), t.name);
  });
  for (const f of ['ask-figure.txt', 'ask-figure-link.txt', 'ask-touch-link.txt', 'ask-detail.txt']) for (const w of ['推測：', '出どころは読めない']) assert.ok((await read(`${DIR}${f}`)).includes(w), `${f}：${w}`);
});

test('リンクに入れる英語の文は、決めた言葉を全部持ち、URL を付けても長さの限りに収まる', async () => {
  const link = (await read(`${DIR}ask-figure-link.txt`)).trim(), js = await read('src/reader-state-figure.js');
  for (const w of [...PROPS, ...Object.values(LEVELS).flat(), '人', '問い', '幅', '目標', 'はじめ', 'あと', '変わる場面', '変わり方', '場面', '名', '添え', '矢印', '能動', '静か', '動き', 'なる', '値', 'Falling', '変わっている', '描けない']) assert.ok(link.includes(w), w);
  const [, from] = js.match(/FROM_URL = '([^']+)'/), max = Number(js.match(/URL_MAX = (\d+)/)[1]);
  const url = `https://claude.ai/new?q=${encodeURIComponent(`${link}\n${from}\n`)}`;
  assert.ok(url.length + 300 <= max, `リンクが ${url.length} 字`);
});

/* ---------- 接点（相手とのやりとり）と、二段の図（#304） ---------- */
const touch = (more = {}) => ({ 名: '声をかける', から: '相手', 形: '声', 予定: 'planned', 言葉: '', ...more });
/** 字の箱。折り返しと置き場所が、隣とぶつからないかを見る */
const boxes = svg => [...svg.matchAll(/<text x="(-?\d+)" y="(-?\d+)" font-size="([\d.]+)"[^>]*text-anchor="(\w+)"[^>]*>([^<]*)</g)].map(([, x, y, size, anchor, s]) => {
  const w = widthOf(s.replace(/&[a-z]+;/g, 'x'), +size), left = anchor === 'middle' ? x - w / 2 : anchor === 'end' ? x - w : +x;
  return { s, box: [left, y - size * .8, left + w, +y + size * .1] };
});
const clash = list => list.flatMap((a, i) => list.slice(i + 1).filter(b => Math.min(a.box[2], b.box[2]) - Math.max(a.box[0], b.box[0]) > 1 && Math.min(a.box[3], b.box[3]) - Math.max(a.box[1], b.box[1]) > 1).map(b => `${a.s}／${b.s}`));
const full = (counts, more) => ({ ...story(counts.map((n, i) => scene('十字の長さの場面の名', ['中くらい', '強い'][i % 2], '迫る', { 接点: Array.from({ length: n }, () => touch({ 名: '十字の長さの接点の名', 言葉: '「十六字の長さの、本人の言葉なのだ」', ...more })) })),
  counts.slice(1).map(() => fall({ 能動: ['七字のしたこと', ''], なる: ['七字のなること', ''] }))), 相手: '六字の相手だ' });

test('接点の無い値は、今までと同じ図のまま。接点があれば、二段の図になる', () => {
  for (const d of [melos, frieren, mitsui, ryouri]) assert.ok(hasTouch(d), d.人);
  const none = { ...melos, 場面: melos.場面.map(({ 接点, ...s }) => s) };   // 見本の「心の状態だけ」の段と同じ外し方
  const bare = structuredClone(melos); bare.場面.forEach(s => { s.接点 = []; });
  assert.ok(!hasTouch(bare) && !hasTouch(none));
  assert.deepEqual(check(bare), []);
  const ids = svg => svg.replace(/s[fn]\d+/g, 'id');
  assert.equal(ids(draw(bare)), ids(draw(none)));
  assert.equal(ids(drawNarrow(bare)), ids(drawNarrow(none)));
});

test('ページの「ほかの道具へ渡す」のとおり、表は 1 行目が場面・1 列目が行の名、CJML は接点の全部を持つ', async () => {
  says(await page('state-figure'), '1 行目が場面、1 列目が行の名（接点・心の状態・五つの値など）');
  for (const d of [melos, frieren, mitsui, ryouri]) {
    const rows = toCsv(d).slice(1).trimEnd().split('\r\n').map(r => r.slice(1, -1).split('","'));
    assert.deepEqual(rows[0], ['場面', ...d.場面.map(s => s.名)]);
    assert.ok(rows.every(r => r.length === d.場面.length + 1), d.人);
    for (const w of ['接点 1', '心の状態', ...PROPS]) assert.ok(rows.some(r => r[0] === w), w);
    const x = toCjml(d), all = re => [...x.matchAll(re)].map(m => m[1]);
    assert.deepEqual(all(/<initiatorLabel>([^<]*)</g), touchesOf(d).map(t => t.名));
    // 予定は CJML の言葉のまま渡し、読めないものは書かない。番号の頭の D は、CJML Editor が外れた段に置く印
    assert.deepEqual(all(/<compliance>(\w+)</g), touchesOf(d).map(t => t.予定).filter(p => p !== 'unread'));
    assert.equal(all(/<touchpointID>(D)/g).length, touchesOf(d).filter(t => ['adhoc', 'missing', 'failing'].includes(t.予定)).length);
    // 本人の言葉を、やりとりの中身に入れるのは、本人が始めた、動作でないものだけ。ほかは、だれの言葉かを添えて注記に置く
    const spoken = touchesOf(d).filter(t => t.言葉), sent = spoken.filter(t => t.から === '本人' && t.形 !== '動作');
    assert.deepEqual(all(/<messageContent>([^<]*)</g), sent.map(t => t.言葉));
    assert.deepEqual(all(new RegExp(`<comment>${d.人}の言葉：(「.*?」)。形`, 'g')), spoken.filter(t => !sent.includes(t)).map(t => t.言葉));
    assert.ok(!x.includes('touchpointExperience'));
    const row = k => rows.find(r => r[0] === k);
    assert.deepEqual(['人', '問い', '時間の幅'].map(k => row(k)[1]), [d.人, d.問い, d.幅]);
    d.矢印.forEach((m, i) => PROPS.forEach(p => assert.equal(Boolean(row(`変わっている瞬間：${p}`)?.[i + 1]), m.動き === '変わっている', p)));
    assert.ok(!rows.flat().some(v => /^(強い|尽きる|中くらい)。\1/.test(v)), d.人);   // 値の言葉を、図と同じに、重ねて書かない
    // 一マスに一つのこと。本人の言葉は接点と別の行に置き、空の行は出さない。行の数は UXPressia の上限（500 未満）に収まる
    d.場面.forEach((s, i) => s.接点.forEach((t, k) => {
      assert.ok(!row(`接点 ${k + 1}`)[i + 1].includes('」') || t.名.includes('」'), t.名);
      assert.equal(row(`接点 ${k + 1}：${d.人}の言葉`)?.[i + 1] ?? '', t.言葉);
    }));
    assert.ok(rows.every(r => r.slice(1).some(Boolean)) && rows.length < 500, d.人);
    const names = all(/phaseID="([^"]+)"/g);
    assert.ok(new Set(names).size === d.場面.length && all(/phaseIDref="([^"]+)"/g).every(r => names.includes(r)));
  }
});

test('Excel の表は、ZIP として開け、CSV と同じマスを持つ', async () => {
  const code = `import sys,zipfile,io,json,re,xml.etree.ElementTree as E
z=zipfile.ZipFile(io.BytesIO(sys.stdin.buffer.read())); assert z.testzip() is None
n={'m':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
w=[''.join(t.text or '' for t in s.iter('{%s}t'%n['m'])) for s in E.fromstring(z.read('xl/sharedStrings.xml')).findall('m:si',n)]
[E.fromstring(z.read(f)) for f in z.namelist()]
print(json.dumps({c.get('r'):w[int(c.find('m:v',n).text)] for c in E.fromstring(z.read('xl/worksheets/sheet1.xml')).iter('{%s}c'%n['m'])}))`;
  const open = d => JSON.parse(execFileSync('python3', ['-I', '-c', code], { input: toXlsx(d), encoding: 'utf8' }));
  for (const d of [melos, frieren, mitsui, ryouri]) {
    const rows = toCsv(d).slice(1).trimEnd().split('\r\n').map(r => r.slice(1, -1).split('","'));
    assert.deepEqual(open(d), Object.fromEntries(rows.flatMap((r, y) => r.map((v, x) => [`${'ABCDEFG'[x]}${y + 1}`, v])).filter(([, v]) => v)), d.人);
  }
  const odd = open(story([scene('=A&<b>"\u0001', '中くらい', '迫る'), scene('二', '中くらい', '迫る')], [fall()]));
  assert.equal(odd.B1, '=A&<b>"');   // 字のマスなので、式にならず、印の前に ' も要らない
});

test('書き出しは、字に印が混ざっても壊れず、接点が足りなければ CJML を出さない', () => {
  const odd = { ...story([scene('=A&<b>"', '中くらい', '迫る', { 接点: [touch({ 名: '<x>&\u0001' }), touch()] }), scene('（）', '中くらい', '迫る')], [fall()]), 相手: 'A&B' };
  assert.ok(toCsv(odd).includes(`"'=A&<b>"""`));
  const x = toCjml(odd);
  for (const w of ['<initiatorLabel>&lt;x&gt;&amp;</initiatorLabel>', '<actorName>A&amp;B</actorName>', 'phaseID="P2_"']) assert.ok(x.includes(w), w);
  assert.equal(toCjml(story([scene('一', '中くらい', '迫る', { 接点: [touch()] }), scene('二', '中くらい', '迫る')], [fall()])), null);
});

test('二段の図に、接点・言葉・状態・五つの値・出どころが、全部入る', () => {
  assert.deepEqual(check(ryouri), []);
  for (const svg of [drawTouch(ryouri), drawNarrow(ryouri)]) {
    const all = texts(svg).join('');
    for (const t of touchesOf(ryouri)) { assert.ok(all.includes(t.名), t.名); assert.ok(all.includes(t.言葉), t.言葉); }
    for (const w of [...PROPS, PLAN.failing, 'CC BY-SA 4.0', 'SINTEF', '現状（As-Is）', '目標・成果（To-Be）', 'ギャップ'].slice(0, svg.includes('viewBox="0 0 430') ? 8 : undefined)) assert.ok(all.includes(w), w);
    assert.ok(all.includes(CREDIT));
  }
});

test('二段の図は、接点の数や字の長さが変わっても、字が重ならず、はみ出さない', () => {
  const kinds = { 料理店: ryouri, '接点が一つ': full([1, 0]), '一場面に九つ': full([9, 1]), '六場面で十六': full([1, 5, 1, 1, 7, 1]), '全部が外れる': full([2, 3], { 予定: 'failing' }), '起きない・読めない': full([2, 2], { 予定: 'missing' }), '空の場面が多い': full([0, 1, 0, 0, 1, 0], { 予定: 'unread' }) };
  for (const [k, d] of Object.entries(kinds)) {
    assert.deepEqual(check(d), [], k);
    for (const svg of [drawTouch(d), drawNarrow(d)]) {
      const list = boxes(svg), W = Number(svg.match(/viewBox="0 0 (\d+)/)[1]);
      assert.deepEqual(clash(list), [], k);
      for (const q of list) assert.ok(q.box[0] >= 0 && q.box[2] <= W, `${k}：${q.s}`);
      assert.ok(!/NaN|undefined|null/.test(svg), k);
    }
  }
});

test('接点の形が違えば、図にせず、直す所を返す', () => {
  const two = (t, more) => ({ ...story([scene('一', '中くらい', '小さい', { 接点: t }), scene('二', '中くらい', '迫る')], [fall()]), 相手: '店', ...more });
  const bad = (d, w) => assert.ok(check(d).some(s => s.includes(w)), `${w}：${check(d)}`);
  bad(two([touch({ から: '店' })]), 'からは');
  bad(two([touch({ から: 'toString' })]), 'からは');
  bad(two([touch({ 予定: '予定どおり' })]), '予定は');
  bad(two([touch({ 名: '' })]), '名が無い');
  bad(two('札'), '接点の形');
  bad(two([null]), '名が無い');
  bad(two([touch()], { 相手: '' }), '相手が無い');
  bad(two(Array.from({ length: MOST_TOUCH + 1 }, () => touch())), `${MAX_TOUCH} 個まで`);
  const many = two(Array.from({ length: MAX_TOUCH + 2 }, () => touch()));      // 少し超えたときは、描いて知らせる
  assert.deepEqual(check(many), []);
  assert.match(tidy(many).notes.join(), new RegExp(`接点が ${MAX_TOUCH + 2} 個`));
  assert.ok(drawTouch(many).startsWith('<svg'));
  const d = two([touch({ 名: '<img onerror=x>', 形: '"><script>', 言葉: '<script>' })], { 相手: '<img>' });
  for (const svg of [drawTouch(d), drawNarrow(d)]) assert.ok(!/<script|<img/.test(svg));
  assert.deepEqual(missingQuotes(two([touch({ 言葉: '無い言葉' })]), 'ある文章'), ['無い言葉']);
});

test('接点も読む頼む文は、値の見分け方がいつもの文と同じで、リンクに収まる', async () => {
  const link = (await read(`${DIR}ask-touch-link.txt`)).trim(), base = (await read(`${DIR}ask-figure-link.txt`)).trim(), ja = await read(`${DIR}ask-touch.txt`), js = await read('src/reader-state-figure.js');
  const part = (s, a, b) => s.slice(s.indexOf(a), s.indexOf(b));
  const rule = part(base, '[DECIDE FIRST]', '\n[OUTPUT]');
  assert.ok(rule.includes('[FIVE VALUES]') && rule.includes('[ARROWS]'));
  assert.equal(part(link, '[DECIDE FIRST]', '\n[接点]'), rule);
  for (const w of [...Object.keys(FROM), ...Object.keys(PLAN), '接点', '相手', '形', '動作', '予定', '言葉', String(MAX_TOUCH)]) { assert.ok(link.includes(w), w); assert.ok(ja.includes(w), w); }
  for (const w of Object.values(LEVELS).flat()) assert.ok(link.includes(w), w);
  const [, from] = js.match(/FROM_URL = '([^']+)'/), max = Number(js.match(/URL_MAX = (\d+)/)[1]);
  const url = `https://claude.ai/new?q=${encodeURIComponent(`${link}\n${from}\n`)}`;
  assert.ok(url.length + 300 <= max, `リンクが ${url.length} 字`);   // 青空文庫の URL は 100 字に満たない。長い URL は、コピーして貼る道へ回る
});

test('公開ページに置いた二段の図は、今の値と部品で描いたもの', () => {
  execFileSync('node', [fileURLToPath(at('scripts/build-state-touch-svg.mjs')), '--check']);
});

test('現在地の一文が、副題・説明文・i の窓の始めで同じ', async () => {
    const page = await read('reader/state-figure.html'), now = page.match(/<p class="sf-sub">([^<]+)<\/p>/)[1];
    for (const key of ['name="description"', 'property="og:description"', 'name="twitter:description"']) assert.ok(page.includes(`<meta ${key} content="${now}です。`), key);
    assert.ok((await read('knowledge/research/state-figure/READER-state-figure.md')).includes(`\n${now}です。`));
});

test('デザインシステム：色・字の大きさ・角は頭の変数だけで、文書・図の定数と同じ', async () => {
    const css = await read('src/styles/state-figure.css'), doc = await read('knowledge/research/state-figure/DESIGN-SYSTEM.md');
    const head = css.match(/\.sf-screen \{\n([\s\S]*?)\n\}/)[0], rest = css.replace(head, '').replace(/\/\*[\s\S]*?\*\//g, '');
    assert.deepEqual(rest.match(/#[0-9a-f]{3,6}\b(?=[;\s,)])/gi) ?? [], []);
    assert.deepEqual(rest.match(/font(?:-size)?: (?:italic )?(?:\d{3} )?[\d.]+(?:rem|px|em)/g) ?? [], []);
    assert.deepEqual(rest.match(/border-radius: (?!var|50%|0)[^;]+/g) ?? [], []);
    const v = Object.fromEntries([...head.matchAll(/(--sf-[\w-]+): (#[0-9a-f]{6})/g)].map(m => [m[1], m[2]]));
    for (const [k, c] of Object.entries(v)) assert.ok(doc.includes(`\`${k}\` | ${c} |`), k);
    const js = await read('src/state-figure.js');
    for (const k of ['ink', 'mid', 'paper', 'pale', 'act', 'fall', 'from-partner', 'from-self', 'from-other']) assert.ok(js.includes(`'${v[`--sf-${k}`]}'`), k);
});

test('予定から外れた段に置くのは、adhoc・missing・failing。画面と CJML形式で同じ', async () => {
    const { isOff } = await import('../src/state-figure-touch.js'), { toCjml: out } = await import('../src/state-figure-export.js');
    assert.deepEqual(Object.keys(PLAN).filter(k => isOff({ 予定: k })), ['adhoc', 'missing', 'failing']);
    const d = JSON.parse(await read('knowledge/research/state-figure/sample-mitsui.json'));
    const off = out(d).match(/<touchpointID>D\d+/g).length;
    assert.equal(off, touchesOf(d).filter(isOff).length);
});

test('文章に URL が混じっても、文章を捨てない。題と URL だけなら URL を読む', async () => {
    const src = await read('src/reader-state-figure.js');
    const urlOf = new Function(`${src.match(/const URL_IN = .*/)[0]}\n${src.match(/const urlOf = .*/)[0]}\nreturn urlOf;`)();
    assert.equal(urlOf('葬送のフリーレン第１話\nhttps://example.com/a'), 'https://example.com/a');
    assert.equal(urlOf(`${'受付で待たされて、画面のとおりに進めたのに戻されました。'.repeat(4)}https://example.com/a`), undefined);
});

test('入れた文章の入ったリンクを、アクセス解析に渡さない（開発版・安定版）', async () => {
    for (const f of ['src/reader-state-figure.js', 'src/state-figure-stable/reader-state-figure.js'])
        assert.match(await read(f), /\$\('ask'\)\.addEventListener\('click', \(event\) => \{\n\s+event\.stopPropagation\(\);/, f);
});

test('受容の深さは、添えるだけで、五つの値・状態の名前・矢印を変えない', async () => {
  const S = [scene('一', 'ゆるい', '続くが、収まる'), scene('二', 'ゆるい', '小さい')], plainD = story(S, [fall()]);
  const d = structuredClone(plainD);
  d.場面[0].受容 = ['感情が動いている・腹に落ちている', '悲しみと共にいる'];
  assert.equal(PROPS.length, 5);
  assert.deepEqual(check(d), []);
  assert.deepEqual(d.場面.map(nameOf), plainD.場面.map(nameOf));
  const joined = svg => texts(svg).join('');
  for (const f of [draw, drawNarrow]) {
    assert.ok(texts(f(d)).includes('受容') && joined(f(d)).includes('悲しみと共にいる'));
    assert.ok(!texts(f(plainD)).includes('受容'));
  }
  assert.ok(toCsv(d).includes('感情が動いている・腹に落ちている。悲しみと共にいる'));
  assert.ok(toCsv(d).includes('受容の深さ') && !toCsv(plainD).includes('受容の深さ'));
  for (const bad of [['受け入れた', ''], ['否認・現実逃避・読めない', ''], '否認']) {
    const b = structuredClone(d); b.場面[0].受容 = bad;
    assert.ok(check(b).some(s => s.includes('受容')));
    const { d: fixed, notes } = tidy(b);                                          // 図は止めずに、外して知らせる
    assert.ok(!('受容' in fixed.場面[0]) && notes.some(s => s.includes('受容')));
    assert.deepEqual(check(fixed), []);
  }
  const detail = await read(`${DIR}ask-detail.txt`), ja = await read(`${DIR}ask-figure.txt`), names = await page('acceptance-names');
  for (const w of ACCEPT) { assert.ok(detail.includes(`  ${w}：`), w); assert.ok(ja.includes(w), w); if (w !== '読めない') says(names, w); }
  for (const f of ['ask-figure-link.txt', 'ask-touch-link.txt']) assert.ok((await read(`${DIR}${f}`)).includes('"受容"'), f);
});

test('帯の図は、二回以上読めない値を「読めない」にし、形の違う値を断る', async () => {
  const { 読み: d } = await json(`${DIR}gallery/frieren.json`);
  assert.equal(meanOf([null, [1, 2], null]), null);
  assert.deepEqual(meanOf([[1, 3], null, [3, 5]]), [2, 4]);
  const near = structuredClone(d);
  Object.assign(near.五つの幅[0], { 囚われ: [[7, 8], [1, 2], [1, 2]], 耐性: [[5, 5], [5, 5], [5, 5]], 圧: [[6, 6], [6, 6], [6, 6]] });
  assert.equal(nearName(near, 0), '揺れているか守っている');
  for (const bad of [[[5, 3], null, null], [[0, 11], null, null], [[1, 2]], [[1.5, 2], null, null]]) {
    const b = structuredClone(d); b.五つの幅[0].圧 = bad;
    assert.equal(checkBand(b).length, 1);
  }
});

test('ギャラリーの読みは、どれも検査と字数と接点の数を通り、参照のページと選んだ理由を持つ', async () => {
  const files = (await readdir(at(`${DIR}gallery/`))).filter(f => f.endsWith('.json'));
  assert.ok(files.length);
  for (const f of files) {
    const { よみ, 原作, 向き = [], 参照, 選んだ理由, 範囲, 例 = [], 読み: d } = await json(`${DIR}gallery/${f}`);
    assert.deepEqual(check(d), [], f);
    assert.deepEqual(checkBand(d), [], f);
    d.五つの幅.forEach((s, i) => PROPS.forEach(p => assert.equal(Boolean(meanOf(s[p])), Boolean(s.根拠[p]), `${f} ${i + 1} ${p}：根拠`)));
    for (const svg of [drawBand(d, 340), drawBand(d, 1000), drawBand(d, 1000, { mini: true })]) assert.ok(!/NaN|undefined/.test(svg), f);
    assert.deepEqual(tidy(structuredClone(d)).notes, [], f);
    assert.equal(overlap(d), 0, f);
    assert.ok(touchesOf(d).length <= MOST_TOUCH, f);
    assert.ok(範囲 && 参照.length && 参照.every(r => r.名 && r.url.startsWith('https://')), f);
    assert.ok(選んだ理由.length && 選んだ理由.every(r => ['好きな作品', '名指し', '起業家に人気'].includes(r.種類) || (['映画化', '技術者に人気'].includes(r.種類) && r.名 && r.url.startsWith('https://'))), `${f}：選んだ理由`);
    assert.ok(向き.every(x => ['エンジニア', '起業家', 'デザイナー'].includes(x)), `${f}：向き`);
    assert.match(よみ, /^[ぁ-ゖー]+$/, `${f}：よみ`);   // 並べ替えと絞り込みの材料
    assert.ok(Number.isInteger(原作.年) && 原作.url.startsWith('https://') && (原作.形 === '漫画' ? 原作.出版社 : 原作.形 === 'アニメ' && !原作.出版社), `${f}：原作`);
    for (const { 場, 場面, 文 } of 例) {   // 現実の場面の例：「たとえば」で始め、140 字程度まで。図の続いた場面に当たる
      assert.ok(場 && 文.startsWith('たとえば、') && [...文].length <= 150, `${f} ${場}`);
      assert.ok(場面.length > 1 && 場面.every((n, i) => d.場面[n - 1] && (!i || n === 場面[i - 1] + 1)), `${f} ${場}`);
    }
    drawTouch(d);
    drawNarrow(d);
  }
});
