#!/usr/bin/env python3
"""HOME の章「言葉から探す」（src/ui/home-words.js）が、選んだ言葉に添える短い文の JSON を作る（2026-12-27）。

言葉は page-relations.json のクラスの名。文は手で書かず、言葉のページから引く：
一旦の定義の一文目（用語集と同じ引き方）→ 無ければ、ページの概要の「問い」→ それも無ければ、概要の頭の文。
生成物の reader/*.html と page-summaries.json から読むので、build-reader-lp.py の終わりで回す。
--check：今のページから作ったものと合うかだけを見る（scripts/check-uml-marks.py も、同じ behind() で見る）。
"""
import importlib.util
import json
import sys
from pathlib import Path

PD = Path(__file__).resolve().parent.parent
OUT = PD / "src/content/home-words.json"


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
    about = "生成物。手で直さない。python3 -I pd/scripts/build-home-words.py が、言葉のページの一旦の定義か概要から作る。読むのは src/ui/home-words.js"
    return json.dumps({"_about": about, "says": says}, ensure_ascii=False, separators=(",", ":")) + "\n"


def behind() -> "str | None":
    """今のページと合わなければ、その知らせ。言葉に文が無いときも知らせる。"""
    text = render()
    if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
        return "home-words.json が今のページと違う。python3 -I pd/scripts/build-home-words.py で作り直す"
    empty = [name for name, say in json.loads(text)["says"].items() if not say]
    return f"添える文の無い言葉：{'・'.join(empty)}" if empty else None


if __name__ == "__main__":
    if "--check" not in sys.argv[1:]:
        OUT.write_text(render(), encoding="utf-8")
    trouble = behind()
    print(trouble or f"OK: {OUT.name}")
    sys.exit(1 if trouble else 0)
