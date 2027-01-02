/**
 * 描いた値を、ほかの道具に渡すファイルの文字にする（2027-01-01・#304）。値は変えず、並べ替えるだけ。
 * toXlsx・toCsv：一行目が場面、一列目が行の名の表。中身は同じ。Smaply・UXPressia の「Excel から取り込む」の形に合わせる。
 * どちらも一マスを一枚の札にするので、一マスには一つのことだけを入れ、空の行は出さない（2027-01-02）。
 * toCjml：xCJML（CJML v2.0 の XML）。CJML Editor が読む形。v3 のデータ形式は、2027-01-01 には公開の準備中だった。
 * 形式の調べと、落ちるものは pd/knowledge/research/cjml-state/README.md の「書き出し」にある。
 */
import { PROPS, PLAN, nameOf, touchesOf, hasAccept, quoted, cell as valueOf, pairText } from './state-figure.js';
import { isOff } from './state-figure-touch.js';
import { xlsx, xml } from './state-figure-xlsx.js';

const join = (a, mark = '。') => (Array.isArray(a) ? a : [a]).filter(Boolean).join(mark);
const who = (d, t) => ({ 相手: d.相手, 本人: d.人, ほか: 'ほかの者' })[t.から];

const said = t => (t?.言葉?.trim() ? quoted(t.言葉) : '');

/** 表計算が式として読まないよう、式の印で始まる字の前に ' を置く */
const cell = v => `"${String(v ?? '').replace(/^(?=[=+\-@\t\r])/, "'").replaceAll('"', '""')}"`;

function rowsOf(d) {
  const S = d.場面, most = Math.max(0, ...S.map(s => s.接点?.length ?? 0));
  const moves = S.map((_, i) => d.矢印[i]);
  return [
    ['場面', ...S.map(s => s.名)],
    ['場面の様子', ...S.map(s => s.添え)],
    // 本人の言葉は行を分ける。接点の後ろに続けると、始めた側が言ったように読めるため
    ...Array.from({ length: most }, (_, k) => [
      [`接点 ${k + 1}`, ...S.map(s => s.接点?.[k]).map(t => (t ? `${t.名}（${who(d, t)}から・${t.形}・${PLAN[t.予定]}）` : ''))],
      [`接点 ${k + 1}：${d.人}の言葉`, ...S.map(s => said(s.接点?.[k]))],
    ]).flat(),
    ['心の状態', ...S.map(nameOf)],
    ...PROPS.map(p => [p, ...S.map(s => valueOf(s, p))]),
    ...(hasAccept(d) ? [['受容の深さ', ...S.map(s => (s.受容 ? pairText(s.受容) : ''))]] : []),
    ['次の場面へ：したこと', ...moves.map(m => (m?.能動 ? join(m.能動) : ''))],
    ['次の場面へ：なったこと', ...moves.map(m => (m ? join(m.なる) : ''))],
    ...PROPS.map(p => [`変わっている瞬間：${p}`, ...moves.map(m => (m?.動き === '変わっている' && m.値 ? valueOf(m.値, p) : ''))]),
    ['目標', ...S.map((_, i) => (i === 0 ? d.目標.はじめ : d.目標.あと && i === d.目標.変わる場面 - 1 ? d.目標.あと : ''))],
    ...[['人', d.人], ['問い', d.問い], ['時間の幅', d.幅]].map(([name, v]) => [name, ...S.map((_, i) => (i === 0 ? v : ''))]),
  ].filter((r, i) => i === 0 || r.slice(1).some(v => String(v ?? '').trim()));
}

export const toXlsx = d => xlsx(rowsOf(d), '心の状態遷移');
export function toCsv(d) {
  return `\uFEFF${rowsOf(d).map(r => r.map(cell).join(',')).join('\r\n')}\r\n`;   // 頭の印（BOM）は、Excel で字が化けないため
}

const CHANNEL = { 電話: 'telephone', メール: 'email', 手紙: 'letter', 声: 'faceToFace' };   // ほかの形は、形式に当たる名が無い

/** 本人の言葉をやりとりの中身（message）に入れるのは、本人が始めた、動作でないやりとりだけ。
 * ほかは、始めた側が言ったように読めるので、だれの言葉かを添えて comment に置く（2027-01-02）。
 * 体験の欄は、本人が体験を述べた所か決められないので、空ける。
 * 接点が二つより少ないと形式に合わないので、null を返す */
export function toCjml(d) {
  if (touchesOf(d).length < 2) return null;
  const phase = d.場面.map((s, i) => `P${i + 1}_${s.名.replace(/[^\p{L}\p{N}]/gu, '')}`), all = touchesOf(d);
  const ID = { 相手: 'partner', 本人: 'person', ほか: 'other' };
  const actor = (tag, id, name) => `<${tag} actorID="${id}"><actorName>${xml(name)}</actorName></${tag}>`;
  let n = 0;
  const points = d.場面.flatMap((s, i) => (s.接点 ?? []).map(t => {
    const off = isOff(t), sent = t.から === '本人' && t.形 !== '動作';   // CJML Editor は、番号の頭の D を見て、予定から外れた段に置く
    return `<actualCommunicationPoint>
        <touchpointID>${off ? 'D' : 'T'}${++n}</touchpointID>
        <belongsTo phaseIDref="${phase[i]}"/>${t.予定 === 'unread' ? '' : `
        <compliance>${t.予定}</compliance>`}
        <initiator><refersTo actorIDref="${ID[t.から]}"/><initiatorLabel>${xml(t.名)}</initiatorLabel></initiator>
        <receiver><refersTo actorIDref="${t.から === '本人' ? 'partner' : 'person'}"/></receiver>
        <channel><channelName>${CHANNEL[t.形] ?? 'unknownChannel'}</channelName></channel>${sent && said(t) ? `
        <message><messageContent>${xml(said(t))}</messageContent></message>` : ''}
        <comment>${xml(`${!sent && said(t) ? `${d.人}の言葉：${said(t)}。` : ''}形：${t.形}。心の状態：${nameOf(s)}${t.予定 === 'unread' ? '。予定かは読めない' : ''}`)}</comment>
      </actualCommunicationPoint>`;
  }));
  // 頭の注記は CJML Editor が読み込むのに要る（無いと止まる）
  return `<?xml version="1.0" encoding="UTF-8"?>
<!-- Created by: https://uminomae.github.io/project-design-theory/reader/state-figure.html -->
<CJML version="2.0">
  <actualJourney>
    <journeyID>${xml(d.人)}</journeyID>
    <journeyTitle>${xml(`${d.人}の道のりと、心の状態（文章からの読み）`)}</journeyTitle>
    <journeyShortSummary>${xml(`問い：${d.問い}。目標：${d.目標.はじめ}${d.目標.あと ? ` → ${d.目標.あと}` : ''}`)}</journeyShortSummary>
    <journeyPhases>
${d.場面.map((s, i) => `      <journeyPhase phaseID="${phase[i]}"><phaseName>${xml(s.名)}</phaseName><phaseDescription>${xml([`心の状態：${nameOf(s)}`, ...PROPS.map(p => `${p}：${join(s[p])}`), ...(s.受容 ? [`受容の深さ：${join(s.受容)}`] : [])].join('／'))}</phaseDescription></journeyPhase>`).join('\n')}
    </journeyPhases>
    <actors>
      ${actor('endUser', 'person', d.人)}
      ${actor('serviceProvider', 'partner', d.相手)}${all.some(t => t.から === 'ほか') ? `\n      ${actor('external', 'other', 'ほかの者')}` : ''}
    </actors>
    <touchpoints>
      ${points.join('\n      ')}
    </touchpoints>
    <comment>値は Claude の読みで、確かめた事実ではない。時刻は分からないので書いていない。本人から始めたやりとりの受け手は、どれも代表の相手とした</comment>
  </actualJourney>
</CJML>
`;
}
