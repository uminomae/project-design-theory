#!/usr/bin/env bash
# 大きなファイルを Bash の出力で読むのを見る hook（型 K の K4・2026-12-16・docs/rules-rework/PLAN.md の手順 5）。
# Bash の出力が約 30,000 字を超えると、道具の返事はファイルに逃がされ、Claude に見えるのは頭の約 2KB の見本だけになる。
# 規約の大きなファイルを cat で読み、見本だけで読んだつもりになった例がある（corrections-k.md の K4・2026-12-11）。
#
# - PreToolUse（Bash）：パイプ・リダイレクトに続かない `cat <ファイル>` で、読むファイルの大きさの合計が 30,000 バイトを
#   超えるなら止める。Read で offset・limit を付けて分けて読むよう返す。
# - PostToolUse（Bash）：出力が 30,000 字を超えたら、見えているのは頭の見本だけ、と知らせる（止めない）。
# 試し：bash scripts/test-guard-large-output.sh

HOOK_PAYLOAD="$(cat)" python3 -I - <<'PY'
import json, os, re, shlex, sys

LIMIT = 30000
try:
    p = json.loads(os.environ.get("HOOK_PAYLOAD") or "{}")
except ValueError:
    sys.exit(0)
if p.get("tool_name") != "Bash":
    sys.exit(0)
event = p.get("hook_event_name", "")

if event == "PostToolUse":
    r = p.get("tool_response")
    if isinstance(r, dict):
        out = str(r.get("stdout") or "") + str(r.get("stderr") or "")
    else:
        out = str(r or "")
    if len(out) > LIMIT or "<persisted-output>" in out:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PostToolUse", "additionalContext":
            "知らせ（型 K の K4）：この出力は 30,000 字を超えたので、見えているのは頭の約 2KB の見本だけです。"
            "全文を読んだことにしないでください。Read で offset・limit を付けて分けて読むか、grep・head で絞って出し直してください。"}},
            ensure_ascii=False))
    sys.exit(0)

if event != "PreToolUse":
    sys.exit(0)
cmd = ((p.get("tool_input") or {}).get("command") or "")
head = cmd.split("<<", 1)[0]
cwd = p.get("cwd") or os.getcwd()
total, files = 0, []
for seg in re.split(r"&&|\|\||;|\n", head):
    seg = seg.strip()
    if not re.match(r"cat\s", seg) or re.search(r"[|>]", seg):
        continue
    try:
        args = shlex.split(seg)[1:]
    except ValueError:
        continue
    for a in args:
        if a.startswith("-"):
            continue
        f = os.path.expanduser(a)
        if not os.path.isabs(f):
            f = os.path.join(cwd, f)
        if os.path.isfile(f):
            total += os.path.getsize(f)
            files.append(a)
if total > LIMIT:
    sys.stderr.write(
        "止めました：cat で読むファイルが合わせて " + f"{total:,}" + " バイトあります（" + "・".join(files[:4]) + "）。"
        "30,000 字を超える出力は、頭の約 2KB の見本しか見えず、読んだつもりになります（型 K の K4）。"
        "Read で offset・limit を付けて分けて読むか、grep・sed -n で要る所だけを出してください。\n")
    sys.exit(2)
PY
