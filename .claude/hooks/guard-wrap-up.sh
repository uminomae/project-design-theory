#!/usr/bin/env bash
# wrap_up（次の一手の箱）と AskUserQuestion を出す前に見る（2026-12-14）。
# 1. 欄にかなが一字も無ければ止める：pjdhiro への返事は日本語（メモリ「返答は日本語」）。長いセッションの後半で、
#    箱の recap・ask・ボタンが英語になるのを、確認の文では四度止められなかった。
# 2. wrap_up に問い（ask）があれば、止めずに知らせを返す：頼まれた作業の範囲に残った小さな項目を「しますか」と聞いていないか
#    （corrections.md の型 P・docs/rules/records/corrections-repeats.md の 2026-12-14）。判断は判断のページで聞く（stance 2-8）。
python3 -c '
import json, re, sys
d = json.load(sys.stdin)
tool = d.get("tool_name", "")
inp = d.get("tool_input", {}) or {}
kana = re.compile(r"[぀-ヿ]")
texts = []
if tool.endswith("wrap_up"):
    texts += [("recap", inp.get("recap") or ""), ("ask", inp.get("ask") or "")]
    for a in inp.get("actions") or []:
        if isinstance(a, dict) and a.get("label") and not a.get("action"):
            texts.append(("ボタン", a["label"]))
elif tool == "AskUserQuestion":
    for q in inp.get("questions") or []:
        texts.append(("問い", q.get("question", "")))
        for o in q.get("options") or []:
            texts.append(("選択肢", o.get("label", "")))
bad = [f"{k}「{v[:40]}」" for k, v in texts if len(v.strip()) > 3 and not kana.search(v)]  # A・OK のような短い札は見ない
if bad:
    sys.stderr.write("止めました：pjdhiro への箱と問いは日本語で書く（メモリ「返答は日本語」）。かなが無い欄：" + "・".join(bad) + "\n")
    sys.exit(2)
if tool.endswith("wrap_up") and (inp.get("ask") or "").strip():
    print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", "additionalContext":
        "知らせ（型 P）：この問いは、取り消せない・価値判断・新しいページを初めて読者に出すか・しっくり感のどれかに当たるか。頼まれた作業の範囲に残った項目なら、聞かずに済ませて伝える。develop への取り込みの許可を聞く問いは、これに当たらないので、そのまま聞く。専門の語には何のためのものかを一言添える。"}}, ensure_ascii=False))
'
