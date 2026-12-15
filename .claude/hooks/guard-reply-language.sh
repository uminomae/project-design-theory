#!/usr/bin/env bash
# 返事の言語を見る hook（型 Q・2026-12-16・docs/rules-rework/PLAN.md の手順 5）。
# pjdhiro への返事は日本語（メモリ「返答は日本語」）。確認の文を 7 回書き直しても、12 月に 7 回、
# 途中経過の一行・締めの返事・要約から再開した直後の返事が英語（ロシア語も一度）に流れた。文では止まらないので、機械で止める。
#
# - PreToolUse（すべての道具）：道具を呼ぶ直前に書いた途中経過の文（直前の道具の結果か pjdhiro の発言のあとの文）を見る。
#   日本語でない行があれば、その呼び出しを止める。止められたら、途中経過を日本語で書き直してから呼び直す。
#   ただし会話の記録（transcript）には、道具を呼ぶ前の文が書かれないことがある（2026-12-16 に確かめた。書かれた文だけを見る）。
# - Stop：締めの返事（hook に渡る last_assistant_message。無ければ記録の最後の道具の結果のあとの文）を見る。
#   日本語でない行があれば、終わらせずに日本語で書き直させる。
#   書き直しのあと（stop_hook_active）は止めない（輪にしない）。
# wrap_up・AskUserQuestion の欄は guard-wrap-up.sh が見る。
# 判定：コードの塊・`…`・URL・パスを外し、かな（ひらがな・カタカナ）の無い行に、ラテン文字かキリル文字の語が 4 つ以上あれば
# 日本語でない行とする。文の全体にかなが無く、語が 3 つ以上あるときも当たる。
# 試し：bash scripts/test-guard-reply-language.sh

HOOK_PAYLOAD="$(cat)" python3 -I - <<'PY'
import json, os, re, sys

try:
    p = json.loads(os.environ.get("HOOK_PAYLOAD") or "{}")
except ValueError:
    sys.exit(0)
event = p.get("hook_event_name", "")
if event == "Stop" and p.get("stop_hook_active"):
    sys.exit(0)
path = p.get("transcript_path") or ""
raw = ""
if os.path.isfile(path):
    # 記録の終わりの 1MB だけを読む
    with open(path, "rb") as f:
        f.seek(0, 2)
        size = f.tell()
        f.seek(max(0, size - 1_000_000))
        raw = f.read().decode("utf-8", "replace")
entries = []
for line in raw.splitlines():
    try:
        entries.append(json.loads(line))
    except ValueError:
        pass

# 終わりから遡り、user の行（道具の結果か発言）に当たるまでの assistant の文を集める
texts = []
for e in reversed(entries):
    if e.get("isSidechain"):
        continue
    t = e.get("type")
    if t == "user":
        break
    if t != "assistant":
        continue
    c = (e.get("message") or {}).get("content")
    if isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get("type") == "text":
                texts.append(b.get("text") or "")
texts.reverse()
# Stop には締めの返事そのもの（last_assistant_message）が渡る。記録には道具を呼ぶ前の文が書かれないことがある
# （2026-12-16 に確かめた）ので、Stop ではこちらを先に見る。
if event == "Stop" and p.get("last_assistant_message"):
    texts = [p["last_assistant_message"]]
text = "\n".join(texts)
if not text.strip():
    sys.exit(0)

KANA = re.compile(r"[぀-ヿ]")
WORD = re.compile(r"[A-Za-zÀ-ɏЀ-ӿ]{2,}")

def strip(s):
    s = re.sub(r"```.*?```", " ", s, flags=re.S)
    s = re.sub(r"`[^`\n]*`", " ", s)
    s = re.sub(r"\]\([^)]*\)", "]", s)
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"\S*[/\\]\S*", " ", s)          # パス
    s = re.sub(r"\S+\.(?:md|html|py|sh|mjs|js|json|tsv|css)\b", " ", s)
    # 原文の引用・文献の題は見ない：「原文：」などで始まる行と、引用符と角括弧の中
    s = re.sub(r"(?m)^[\s\-*>|]*(?:\*\*)?(?:原文|英文|英語|原題|題|引用|英訳|書誌)(?:\*\*)?\s*[：:].*$", " ", s)
    s = re.sub(r"「[^」\n]*」|『[^』\n]*』|“[^”\n]*”|\"[^\"\n]*\"|\[[^\]\n]*\]", " ", s)
    s = re.sub(r"\S*[-_0-9]\S*", " ", s)         # 名前・番号（love-driven-dev・D01・ea1a2a6c）
    return s

body = strip(text)
bad = [l.strip() for l in body.splitlines() if not KANA.search(l) and len(WORD.findall(l)) >= 4]
if not bad and not KANA.search(body) and len(WORD.findall(body)) >= 3:
    bad = [body.strip().splitlines()[0]]
if not bad:
    sys.exit(0)
sample = "・".join("「" + b[:60] + "」" for b in bad[:3])

if event == "PreToolUse":
    sys.stderr.write(
        "止めました：この道具を呼ぶ前の途中経過が日本語でありません（型 Q・メモリ「返答は日本語」）。" + sample +
        "。途中経過を日本語で書き直してから、同じ呼び出しをもう一度してください。\n")
    sys.exit(2)
if event == "Stop":
    print(json.dumps({"decision": "block", "reason":
        "締めの返事が日本語でありません（型 Q・メモリ「返答は日本語」）。" + sample +
        "。同じ中身を日本語で書き直して、もう一度締めてください。"}, ensure_ascii=False))
PY
