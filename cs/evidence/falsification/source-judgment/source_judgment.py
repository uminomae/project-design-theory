#!/usr/bin/env python3
"""原典から五段階を独立に判定させる道具（PROTOCOL.md）。送るのは ask の --send だけ。
  python3 -I source_judgment.py build <組.json> <原典の置き場> <出力の置き場> [--task 頼む文.md]
  python3 -I source_judgment.py ask <依頼.md> <回答.md> [--send] [--model M] [--effort E]
  python3 -I source_judgment.py check <依頼.md> <回答.md>
"""
import hashlib, json, os, re, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
CODEX = "/Applications/ChatGPT.app/Contents/Resources/codex-cli/CodexCLI.app/Contents/MacOS/codex"
# repo・本人・手元の指示を、送る文に混ぜない
NAMES = re.compile(r"uminomae|project-design|pjdhiro|創造とは|五段階", re.I)
OFF = ["-c", "project_doc_max_bytes=0", "-c", "skills.include_instructions=false",
       "-c", "skills.bundled.enabled=false", "-c", "include_environment_context=false",
       "-c", "include_permissions_instructions=false", "-c", "include_apps_instructions=false",
       "--disable", "apps", "--disable", "plugins", "--disable", "shell_tool", "--disable", "memories",
       "-c", 'web_search="disabled"']
JUDGE = {"ある", "一部", "無い", "判断できない"}
RANK = {"無い": 0, "一部": 1, "ある": 2}
# 判定のルールの正本。頼む文には {{RULES}} の所へそのまま入れる（第 9 版から）
CANON = HERE.parents[2] / "knowledge/schema/five-stages.md"


def rules():
    m = re.findall(r"<!--JUDGE-RULES:START-->\n(.*?)\n<!--JUDGE-RULES:END-->", CANON.read_text(), re.S)
    if len(m) != 1: sys.exit("正本に、判定のルールの印が一組ない")
    return m[0]


def over(st):
    """渦の印が、その前の波か縁の印を上回っていれば、その段の名を返す。"""
    if st["4"] not in RANK: return []
    return [n for k, n in (("2", "波"), ("3", "縁")) if RANK.get(st[k], 0) < RANK[st["4"]]]


def build(spec, raw, out, task_file="task-ja.md"):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    task = (HERE / task_file).read_text()
    if "{{RULES}}" in task: task = task.replace("{{RULES}}", rules())
    elif re.match(r"task-v(\d+)", task_file) and int(re.match(r"task-v(\d+)", task_file)[1]) >= 9: sys.exit("第 9 版からの頼む文には {{RULES}} が要る")
    for it in json.loads(Path(spec).read_text())["items"]:
        pdf = Path(raw) / it["file"]
        pages = subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True, check=True).stdout.decode("utf-8", "replace").split("\f")
        body, n = [], 0
        for a, b in it["pages"]:
            for i in range(a, b + 1):
                t = pages[i - 1].strip()
                t = re.sub(r"^(This content downloaded from|All use subject to).*$", "", t, flags=re.M).strip()   # JSTOR の取得元の行
                for cut in it.get("cut_after", []):   # 文献の一覧・謝辞など、本文でない後ろを落とす
                    m = re.search(cut, t, re.M)
                    if m and i == b: t = t[:m.start()].strip()
                if len(t) < it.get("min_chars", 400): continue   # 図版と空の頁
                n += 1; body.append(f"[p. {i}]\n{t}")
        text = task.replace("{{TEXT}}", "\n\n".join(body))
        bad = NAMES.findall(text)
        if bad: sys.exit(f"{it['id']}: 送る文に名が残る：{set(bad)}")
        p = out / f"{it['id']}-request.md"; p.write_text(text)
        print(it["id"], f"{n} 頁", f"{len(text)} 字", hashlib.sha256(text.encode()).hexdigest()[:16])


def ask(req, rep, send, model, effort):
    env = {k: os.environ[k] for k in ("HOME", "TMPDIR") if k in os.environ}
    env |= {"PATH": "/usr/bin:/bin", "LANG": "ja_JP.UTF-8"}
    text = Path(req).read_text()
    # 依頼ごとに、名の入らない空の場所で動かす
    with tempfile.TemporaryDirectory(prefix="read-") as d:
        seen = subprocess.run([CODEX, "debug", "prompt-input", *OFF, "TESTINPUT"], cwd=d, env=env, capture_output=True, text=True)
        if seen.returncode or "TESTINPUT" not in seen.stdout: sys.exit("送る文の見本を作れない：" + seen.stderr[:300])
        left = NAMES.findall(json.dumps(json.loads(seen.stdout), ensure_ascii=False) + text)
        if left: sys.exit(f"名が混ざるので送らない：{set(left)}")
        print("名の混ざり 0")
        if not send: print("送っていない"); return
        if Path(rep).exists(): sys.exit(f"回答がもうある：{rep}")
        st = subprocess.run([CODEX, "login", "status"], env=env, capture_output=True, text=True)
        if "Logged in using ChatGPT" not in st.stdout + st.stderr: sys.exit("ChatGPT のログインを確かめられない")
        r = subprocess.run([CODEX, "exec", "-C", d, "--skip-git-repo-check", "--ignore-user-config", "--ephemeral", "-s", "read-only",
                            "-m", model, "-c", f'model_reasoning_effort="{effort}"', *OFF, "--json", "-o", str(Path(rep).resolve()), "-"],
                           input=text, env=env, capture_output=True, text=True)
        Path(str(rep) + ".log.jsonl").write_text(r.stdout)
        if r.returncode: sys.exit("失敗：" + r.stderr[-500:])
        tools = set(re.findall(r'"type":"(command_execution|web_search|mcp_tool_call|file_change)"', r.stdout))
        print("使った道具：", tools or "無し", "／回答の sha256", hashlib.sha256(Path(rep).read_bytes()).hexdigest())


def norm(s):
    s = re.sub(r"[-\u00ad]\s*\n\s*", "", s)
    return re.sub(r"[^0-9a-z\u3040-\u9fff]", "", s.lower())


def check(req, rep):
    parts = re.split(r"^\[p\. (\d+)\]$", Path(req).read_text().split("# 【本文】", 1)[1], flags=re.M)
    page = {int(parts[i]): norm(parts[i + 1]) for i in range(1, len(parts), 2)}
    js = re.findall(r"```json\s*(.*?)```", Path(rep).read_text(), re.S)
    if not js: sys.exit("JSON が無い")
    d = json.loads(js[-1]); bad = 0
    for k in "12345":
        s = d["stages"][k]; j = s["judgment"]
        if j not in JUDGE: bad += 1; print(f"段{k} 判定の語が違う：{j}")
        qs = s.get("quotes", [])
        if j in ("ある", "一部") and not qs: bad += 1; print(f"段{k} {j} なのに引用が無い")
        for q in qs:
            t = norm(q["text"]); at = [p for p, x in page.items() if t and t in x]
            ok = "合う" if q["page"] in at else f"頁が違う（{at}）" if at else "本文に見つからない（手で見る）"
            bad += ok != "合う"; print(f"段{k} {j} p.{q['page']} {ok}：{q['text'][:60]}")
    for n, v in enumerate(d.get("visits", []), 1):   # 第 2 版：降りて見た出来事
        if set(v["stages"].values()) - JUDGE: bad += 1; print(f"出来事{n} 判定の語が違う：{v['stages']}")
        for q in v.get("quotes", []):
            t = norm(q["text"]); at = [p for p, x in page.items() if t and t in x]
            ok = "合う" if q["page"] in at else f"頁が違う（{at}）" if at else "本文に見つからない（手で見る）"
            bad += ok != "合う"; print(f"出来事{n} p.{q['page']} {ok}：{q['text'][:60]}")
    marks = {k: d["stages"][k]["judgment"] for k in "12345"}
    for name, st in [("もとの幅", marks)] + [(f"出来事{n}", v["stages"]) for n, v in enumerate(d.get("visits", []), 1)]:
        if over(st): bad += 1; print(f"{name} 渦「{st['4']}」が、前の{'と'.join(over(st))}の印を上回る（波「{st['2']}」・縁「{st['3']}」）")
    print("要確認", bad); return bad


a = sys.argv[1:]
opt = lambda k, v: a[a.index(k) + 1] if k in a else v
if a[:1] == ["build"] and len(a) >= 4: build(*a[1:4], opt("--task", "task-ja.md"))
elif a[:1] == ["ask"] and len(a) >= 3: ask(a[1], a[2], "--send" in a, opt("--model", "gpt-6.2-sol"), opt("--effort", "high"))
elif a[:1] == ["check"] and len(a) == 3: sys.exit(1 if check(*a[1:]) else 0)
else: sys.exit(__doc__)
