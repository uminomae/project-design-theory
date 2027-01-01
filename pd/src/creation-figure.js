/**
 * 創造の現状分析の値（場・波・縁・渦・束）を検査する。図を描く部分は、形が決まってから足す。
 *
 * 受け取る形と、Claude に渡す文は pd/knowledge/research/creation-figure/ にある。
 * 五つの語は、いつもこの順に見せるが、順に進むとは決めない。どの出来事に見えたかは、値の「出来事」が持つ。
 *
 *   check(読み)              → 直してほしい所の一覧（空なら描ける）
 *   missingQuotes(読み, 文章) → 文章に見つからない引用
 */
export const STAGES = ['場', '波', '縁', '渦', '束'];
export const SEEN = ['見える', '一部', '読めない'];
export const ORDERS = ['起きた順', '文章の順'];
export const MIN_EVENTS = 3, MAX_EVENTS = 7;

const isText = v => typeof v === 'string' && v.trim() !== '';
const isBlank = v => v == null || (typeof v === 'string' && v.trim() === '');

/** 図に描けない所を、読める文で返す。空なら描ける */
export function check(d) {
  if (!d || typeof d !== 'object' || Array.isArray(d)) return ['値の形が違う'];
  const out = [], events = Array.isArray(d.出来事) ? d.出来事 : [];
  const need = (v, name) => { if (!isText(v)) out.push(`${name}が無い`); };
  const quotes = (v, at, min) => {
    if (!Array.isArray(v) || !v.every(isText)) out.push(`${at}：引用の形が違う`);
    else if (v.length < min) out.push(`${at}：引用が無い`);
  };
  const numbers = (v, at, min, low = 1) => {
    if (!Array.isArray(v) || !v.every(n => Number.isInteger(n) && n >= low && n <= events.length)) out.push(`${at}：出来事の番号が、並べた出来事に無い`);
    else if (v.length < min) out.push(`${at}：出来事の番号が無い`);
  };
  need(d.生まれるもの, '生まれるもの');
  need(d.範囲?.時間, '時間の範囲');
  need(d.範囲?.空間, '空間の範囲');
  if (!ORDERS.includes(d.並び)) out.push(`並びは「${ORDERS.join('」か「')}」`);
  if (events.length < MIN_EVENTS || events.length > MAX_EVENTS) out.push(`出来事が ${events.length} 個ある。${MIN_EVENTS}〜${MAX_EVENTS} 個で描く`);
  events.forEach((e, i) => { need(e?.名, `出来事 ${i + 1}：名`); need(e?.引用, `出来事 ${i + 1}：引用`); });
  for (const k of STAGES) {
    const s = d.段?.[k];
    if (!s || typeof s !== 'object') { out.push(`${k}が無い`); continue; }
    if (!SEEN.includes(s.読み)) { out.push(`${k}：読みは「${SEEN.join('」「')}」のどれか`); continue; }
    if (s.読み !== '見える') need(s.見えない所, `${k}：見えない所`);
    else if (!isBlank(s.見えない所)) out.push(`${k}：見えない所があるのに「見える」になっている`);
    if (s.読み === '読めない') {
      if (!isBlank(s.中身) || s.引用?.length || s.出来事?.length) out.push(`${k}：「読めない」なのに、中身が書いてある`);
      continue;
    }
    need(s.中身, `${k}：中身`);
    need(s.わけ, `${k}：わけ`);
    quotes(s.引用, k, 1);
    numbers(s.出来事, k, 1, k === '場' ? 0 : 1);   // 0 は、並べた出来事の前から
    // 縁と渦は、二つが言えないと定義に足りない。渦は、見分けられるものを四つまで並べる
    if (['縁', '渦'].includes(k) && s.読み === '見える' && !(Array.isArray(s.二つ) && s.二つ.length >= 2 && s.二つ.length <= (k === '渦' ? 4 : 2) && s.二つ.every(isText))) out.push(`${k}：二つが言えないのに「見える」になっている`);
  }
  const list = (v, name, max) => { if (!Array.isArray(v) || v.length > max) { out.push(`${name}は、${max} 個までの並び`); return []; } return v; };
  list(d.収まらない所, '収まらない所', 2).forEach((q, i) => { need(q?.中身, `収まらない所 ${i + 1}：中身`); numbers(q?.出来事 ?? [], `収まらない所 ${i + 1}`, 0); });
  list(d.別の範囲, '別の範囲', 2).forEach((q, i) => { need(q?.範囲, `別の範囲 ${i + 1}：範囲`); need(q?.見えるもの, `別の範囲 ${i + 1}：見えるもの`); });
  need(d.気づき, '気づき');
  if (!list(d.次の問い, '次の問い', 2).every(isText) || !d.次の問い?.length) out.push('次の問いが無い');
  return out;
}

// 比べる前に、空白とふりがな（《…》・かなだけの括弧）を外す
const plain = s => s.replace(/《[^》]*》|[（(][ぁ-ゖァ-ヺー\s]+[）)]|[｜|\s]/g, '');
const strip = s => plain(s).replace(/^「|」$/g, '').replace(/。$/, '');

/** 引用のうち、読んだ文章に無いもの。Claude が言い換えた引用を見つける */
export function missingQuotes(d, source) {
  const body = plain(source);
  const all = [...d.出来事.map(e => e.引用), ...STAGES.flatMap(k => d.段[k].引用 ?? [])];
  return [...new Set(all.filter(q => !q.split(/…+/).every(t => body.includes(strip(t)))))];
}
