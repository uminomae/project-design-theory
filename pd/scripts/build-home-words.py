#!/usr/bin/env python3
"""HOME の章「言葉から探す」（src/ui/home-words.js）が、選んだ言葉に添える短い文の JSON を作る（2026-12-27）。

言葉は page-relations.json のクラスの名。文は手で書かず、言葉のページから引く：
一旦の定義の一文目（用語集と同じ引き方）→ 無ければ、ページの概要の「問い」→ それも無ければ、概要の頭の文。
生成物の reader/*.html と page-summaries.json から読むので、build-reader-lp.py の終わりで回す。
読み（ひらがな）は、手で直す表 src/content/word-readings.json から写す。
--check：今のページから作ったものと合うかだけを見る（scripts/check-uml-marks.py も、同じ behind() で見る）。
"""
import importlib.util
import json
import re
import sys
from pathlib import Path

PD = Path(__file__).resolve().parent.parent
OUT = PD / "src/content/home-words.json"
READINGS = PD / "src/content/word-readings.json"


def _glossary():
    spec = importlib.util.spec_from_file_location("build_glossary", PD / "scripts/build-glossary.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def head(text: str, most: int = 130) -> str:
    """頭から、文の切れ目で most 字まで。一文目は長くても残す。括弧の中の。では切らない。"""
    depth, start, parts = 0, 0, []
    for i, ch in enumerate(text):
        depth += (ch in "（「『(") - (ch in "）」』)")
        if depth <= 0 and ch in "。？":
            parts.append(text[start:i + 1])
            start = i + 1
    parts = parts or [text]
    out = parts[0]
    for part in parts[1:]:
        if len(out) + len(part) > most:
            break
        out += part
    return out.strip()


def _readings() -> dict:
    return json.loads(READINGS.read_text(encoding="utf-8"))["readings"]


def readings_trouble(names) -> "str | None":
    """かなだけでない言葉に読みが無い・もう無い言葉の読みが残っている・読みがひらがなでない、を知らせる。"""
    kana = _readings()
    lacks = [n for n in names if re.search(r"[^ぁ-ゖァ-ヺー・＝\s]", n) and not kana.get(n)]
    gone = [n for n in kana if n not in names]
    odd = [n for n, ways in kana.items() if any(not re.fullmatch(r"[ぁ-ゖー0-9]+", w) for w in ways)]
    said = [f"{what}：{'・'.join(ns)}" for what, ns in (("読みの無い言葉", lacks), ("もう無い言葉の読み", gone), ("ひらがなでない読み", odd)) if ns]
    return f"{'／'.join(said)}（pd/src/content/word-readings.json を直す）" if said else None


def render() -> str:
    glossary = _glossary()
    pages = json.loads((PD / "src/content/page-summaries.json").read_text(encoding="utf-8"))["pages"]
    says = {}
    for node in json.loads((PD / "src/content/page-relations.json").read_text(encoding="utf-8"))["nodes"]:
        path = node["path"].split("#")[0]
        page = next(f for f in (PD / path, PD.parent / path) if f.exists())  # pd の外のページ（ks など）は、repo の根から
        text = glossary.definition(page.read_text(encoding="utf-8"), page.name)
        if not text or text.startswith("一旦の定義は、章"):
            rows = pages.get(path, {}).get("overview") or []
            text = next((r["text"] for r in rows if r.get("label") == "問い"), None) or next((r["text"] for r in rows if r.get("text")), "")
        says[node["name"]] = head(text)
    about = "生成物。手で直さない。python3 -I pd/scripts/build-home-words.py が、言葉のページの一旦の定義か概要と、読みの表（word-readings.json）から作る。読むのは src/ui/home-words.js"
    kana = _readings()
    return json.dumps({"_about": about, "says": says, "kana": {n: kana[n] for n in says if n in kana}}, ensure_ascii=False, separators=(",", ":")) + "\n"


def behind() -> "str | None":
    """今のページと合わなければ、その知らせ。言葉に文が無いときも知らせる。"""
    text = render()
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        return "home-words.json が今のページと違う。python3 -I pd/scripts/build-home-words.py で作り直す"
    empty = [name for name, say in json.loads(text)["says"].items() if not say]
    if empty:
        return f"添える文の無い言葉：{'・'.join(empty)}"
    return readings_trouble(json.loads(text)["says"])


if __name__ == "__main__":
    if "--check" not in sys.argv[1:]:
        OUT.write_text(render(), encoding="utf-8")
    trouble = behind()
    print(trouble or f"OK: {OUT.name}")
    sys.exit(1 if trouble else 0)
