/**
 * 接点の列と、心の状態の列を、順番でそろえて二段に並べた図を描く（検討のための試し。公開ページには使っていない）。
 * 使い方：node pd/knowledge/research/cjml-state/build-two-rows.mjs
 *   fig-two-rows.svg  … 二段の図
 *   fig-app-as-is.svg … 同じ値を、手を加えていないアプリの部品（pd/src/state-figure.js）に通した図
 * 状態の名前は、アプリの judge が値から出す。ここでは書かない。
 */
import { readFileSync, writeFileSync } from 'node:fs';
import { check, draw, judge } from '../../../src/state-figure.js';

const at = f => new URL(f, import.meta.url);
const d = JSON.parse(readFileSync(at('sample-ryouriten.json'), 'utf8'));
const bad = check(d);
if (bad.length) throw new Error(bad.join('／'));

// だれから：店・客・外。種：札（読む言葉）・声・動作。外れ：null（予定どおり）・failing（相手が応じず、成り立たない）・adhoc（予定に無い）
const POINTS = [
  ['T1', '店', '札', 'お入り|ください', null], ['T2', '客', '動作', '戸を|押して入る', null], ['T3', '店', '札', '注文の|多い店です', null],
  ['T4', '店', '札', '髪を整え、|泥を落せ', null], ['T5', '店', '札', '鉄砲と|弾丸を置け', null], ['T6', '店', '札', '帽子、外套、|靴をとれ', null],
  ['T7', '店', '札', '金物類を|置け', null], ['T8', '店', '札', 'クリーム|を塗れ', null], ['T9', '店', '札', '香水を|振りかけろ', null],
  ['D1', '店', '札', '塩を|もみ込め', 'failing'], ['D2', '客', '動作', 'うしろの|戸を押す', 'adhoc'], ['D3', '店', '札', 'おなかに|おはいり', 'failing'],
  ['D4', '店', '声', '「早く」と|呼ぶ', 'adhoc'], ['D5', '外', '動作', '犬が|飛び込む', 'adhoc'], ['D6', '外', '声', '猟師が|呼ぶ', 'adhoc'],
];
// 本人の言葉：[始まりの列, 使う列の数, 原文]。「|」は、図の中で折る所
const WORDS = [[0, 1, 'ああ|困ったなあ'], [1, 2, 'ただで|ご馳走するんだぜ'], [3, 1, 'なかなか|はやって|るんだ'], [4, 1, '作法の|厳しい|家だ'], [5, 2, 'よほど偉いひとが|始終来ているんだ'],
  [8, 1, 'じつに|用意|周到だね'], [9, 1, 'まちがえ|たんだ'], [10, 1, 'どうも|おかしいぜ'], [11, 1, '遁げ……。'], [12, 2, 'うわあ。'], [15, 1, 'おおい、|ここだぞ']];
const SPANS = [[0, 0], [1, 9], [10, 10], [11, 13], [14, 15]];   // 場面ごとの、始まりと終わりの列。列 0 は、店に着く前

const W = 1440, H = 820, L = 104, S = (W - L - 8) / 16;
const INK = '#0f172a', MID = '#334155', NAVY = '#2e3a6e', RUST = '#a04a2a', LINE = '#c3ccd8', COLOR = { 店: '#0f766e', 客: '#c2570c', 外: '#6d4aa3' };
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const X = i => L + S * (i + .5), o = [];
const text = (x, y, s, { size = 16, fill = INK, bold, anchor = 'middle' } = {}) => o.push(`<text x="${x.toFixed(0)}" y="${y.toFixed(0)}" font-size="${size}" fill="${fill}" text-anchor="${anchor}"${bold ? ' font-weight="700"' : ''}>${esc(s)}</text>`);
const line = (x1, y1, x2, y2, c, w, dash = '') => o.push(`<path d="M${x1.toFixed(0)},${y1} L${x2.toFixed(0)},${y2}" stroke="${c}" stroke-width="${w}" fill="none"${dash ? ` stroke-dasharray="${dash}"` : ''}/>`);

text(20, 38, '『注文の多い料理店』：接点の列と、心の状態の列', { size: 24, bold: true, anchor: 'start' });
text(20, 64, '左から右へ、起きた順。時刻は書かれていないので、幅は長さを表さない。状態の当てはめは Claude の読みで、診断ではない', { size: 16, fill: MID, anchor: 'start' });

const Y = { plan: 190, sep: 232, off: 276, words: 410, band: 500, move: 600 };
SPANS.forEach(([a], i) => i && line(L + S * a, 96, L + S * a, 650, '#94a3b8', 1.5, '3 5'));
for (const [y, a, b] of [[Y.plan, '接点', 'やりとり'], [Y.words - 10, '言葉', '本人の'], [Y.band + 34, '状態', '心の']]) { text(20, y - 2, b, { size: 16, fill: MID, anchor: 'start' }); text(20, y + 20, a, { size: 20, bold: true, anchor: 'start' }); }

// 上の段。予定どおりの接点は線の上、外れた接点は破線の下に置く
line(X(1), Y.plan, X(9), Y.plan, MID, 2);
for (let i = 9; i < 15; i++) line(X(i), i === 9 ? Y.plan : Y.off, X(i + 1), Y.off, MID, 2);
line(L, Y.sep, W - 8, Y.sep, MID, 1.5, '9 6');
text(L + 4, Y.sep - 8, '店の予定', { size: 15, fill: MID, anchor: 'start' });
text(L + 4, Y.sep + 20, '外れた', { size: 15, fill: MID, anchor: 'start' });
POINTS.forEach(([id, who, kind, label, off], k) => {
  const x = X(k + 1), y = off ? Y.off : Y.plan, c = COLOR[who];
  o.push(kind === '動作' ? `<rect x="${(x - 25).toFixed(0)}" y="${y - 23}" width="50" height="46" rx="10" fill="#fff" stroke="${c}" stroke-width="5"/>` : `<circle cx="${x.toFixed(0)}" cy="${y}" r="25" fill="#fff" stroke="${c}" stroke-width="5"/>`);
  text(x, y + 6, kind, { size: 16, fill: c, bold: true });
  if (off === 'failing') { line(x - 27, y - 27, x + 27, y + 27, '#b91c1c', 4); line(x - 27, y + 27, x + 27, y - 27, '#b91c1c', 4); }
  const rows = label.split('|');
  if (off) { text(x, y + 46, id, { size: 14, fill: MID }); rows.forEach((r, i) => text(x, y + 65 + 19 * i, r, { size: 15 })); }
  else { rows.forEach((r, i) => text(x, y - 36 - 19 * (rows.length - 1 - i), r, { size: 15 })); text(x, y - 38 - 19 * rows.length, id, { size: 14, fill: MID }); }
});

// 本人の言葉（CJML が体験を書く所）。満足の点数は、本人の申告が無いので付けない
for (const [i, n, s] of WORDS) `「${s}」`.split('|').forEach((r, k) => text(L + S * (i + n / 2), Y.words - 18 + 20 * k, r, { size: 15, fill: MID }));

// 下の段。状態は、いくつもの接点にまたがる帯になる
d.場面.forEach((s, i) => {
  const [a, b] = SPANS[i], x = L + S * a + 3, w = S * (b - a + 1) - 6, name = judge(s.囚われ[0], s.圧[0]), open = name === '読めない', mid = x + w / 2;
  o.push(`<rect x="${x.toFixed(0)}" y="${Y.band}" width="${w.toFixed(0)}" height="68" rx="16" fill="${open ? '#fff' : '#eef2f7'}" stroke="${open ? MID : INK}" stroke-width="3"${open ? ' stroke-dasharray="7 5"' : ''}/>`);
  const rows = w < 100 ? (name === 'いつも通り' ? ['いつも', '通り'] : [name.slice(0, -2), name.slice(-2)]) : [open ? '？（読めない）' : name];
  rows.forEach((r, k) => text(mid, Y.band + 41 - 11 * (rows.length - 1) + 22 * k, r, { size: 19, bold: true }));
});
d.矢印.forEach((m, i) => {
  const x = L + S * SPANS[i + 1][0], end = i === 1, p = { anchor: end ? 'end' : 'start' }, tx = x + (end ? -8 : 8);
  o.push(`<path d="M${(x - 7).toFixed(0)},${Y.band + 26} l14,8 l-14,8 z" fill="${RUST}"/>`);
  text(tx, Y.move, m.能動 ? `したこと：${m.能動[0]}` : 'したこと：無し', { ...p, fill: NAVY, bold: true });
  text(tx, Y.move + 24, `なったこと：${m.なる[0]}`, { ...p, fill: RUST, bold: true });
});

// 凡例と、記法の出どころ
o.push(`<rect x="20" y="672" width="${W - 40}" height="128" rx="10" fill="#f8fafc" stroke="${LINE}"/>`);
let x = 40;
for (const [who, s] of [['店', '店から始めた'], ['客', '二人から始めた'], ['外', '店の外の者から始めた']]) { o.push(`<circle cx="${x + 12}" cy="702" r="11" fill="#fff" stroke="${COLOR[who]}" stroke-width="5"/>`); text(x + 32, 708, s, { anchor: 'start' }); x += 62 + s.length * 16; }
o.push(`<rect x="${x}" y="691" width="24" height="22" rx="5" fill="#fff" stroke="${MID}" stroke-width="3"/>`); text(x + 34, 708, '言葉のやりとりでない動作', { anchor: 'start' }); x += 250;
line(x, 692, x + 20, 712, '#b91c1c', 4); line(x, 712, x + 20, 692, '#b91c1c', 4); text(x + 30, 708, '成り立たなかった接点（failing）', { anchor: 'start' });
text(40, 742, '上の段の記法は、CJML v3.0（© SINTEF、CC BY-SA 4.0、cjml.no）に倣った。変えた所：絵の記号を字に替え、体験の吹き出しを一行に並べ、心の状態の段を足した。', { size: 15, fill: MID, anchor: 'start' });
text(40, 764, 'この図も CC BY-SA 4.0 とする。', { size: 15, fill: MID, anchor: 'start' });
text(40, 786, '物語と「」の言葉は、宮沢賢治『注文の多い料理店』（青空文庫）。接点の名は短く言い直し、細かい札は省いた。店の予定は、札の並びからの Claude の読み。', { size: 15, fill: MID, anchor: 'start' });

const alt = `『注文の多い料理店』の図。上の段に店と二人の接点 15 個、下の段に心の状態。${d.場面.map(s => `${s.名}は${judge(s.囚われ[0], s.圧[0])}`).join('、')}。守っている状態は、予定どおりの接点 9 個にまたがる。`;
writeFileSync(at('fig-two-rows.svg'), `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" font-family="Hiragino Kaku Gothic ProN, Noto Sans JP, Meiryo, sans-serif" role="img" aria-label="${esc(alt)}"><rect width="${W}" height="${H}" fill="#fff"/>${o.join('\n')}</svg>\n`);
writeFileSync(at('fig-app-as-is.svg'), `${draw(d)}\n`);
