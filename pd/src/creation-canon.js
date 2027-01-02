// creation-canon.js — 五つの語の定義と判定のルールを、正本（cs/knowledge/schema/five-stages.md）から取り出し、ページの文がもとにした版と同じかを見る（2027-01-02・#306）。
// 取り出し方と印の作り方は pd/scripts/creation_prompt.py と同じ。二つが合うことは creation-figure.test.mjs が見る。
// 正本を読むだけで、入れた文章も値も、どこへも送らない。

/** 正本の文から、一文の定義と判定のルールを取り出す。形が違えば null */
export function canonOf(md) {
  const defs = [...md.matchAll(/^\| [1-5] \| (.) \| \w+ \| (.+?) \|/gm)], rules = [...md.matchAll(/<!--JUDGE-RULES:START-->\n([\s\S]*?)\n<!--JUDGE-RULES:END-->/g)];
  if (defs.map(m => m[1]).join('') !== '場波縁渦束' || rules.length !== 1) return null;
  return { 定義: defs.map(m => `- ${m[1]}：${m[2]}`).join('\n'), 判定のルール: rules[0][1] };
}

/** 中身から作る短い印。字が一つでも変われば、印も変わる */
export async function stampOf(canon) {
  const sum = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(`${canon.定義}\n${canon.判定のルール}`));
  return [...new Uint8Array(sum)].slice(0, 6).map(b => b.toString(16).padStart(2, '0')).join('');
}

/** ページの文の版と、いまの正本を比べる。'一致'・'ずれ'・'不明'（正本を読めない）のどれかを返す */
export async function compare(url, stamp) {
  try {
    const res = await fetch(url, { cache: 'no-cache' });
    const canon = res.ok ? canonOf((await res.text()).replaceAll('\r', '')) : null;
    return canon ? (await stampOf(canon) === stamp ? '一致' : 'ずれ') : '不明';
  } catch { return '不明'; }
}
