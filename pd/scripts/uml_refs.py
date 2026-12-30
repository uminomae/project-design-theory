"""接続の印（関連の印の三つ目の欄）を読み、名指しした所が実際に相手を参照しているかを確かめる（2026-12-28）。

決まりは設計書 DESIGN-page-kinds.md §8.5「接続の印」。
- 形：<!--UML:assoc 相手 | 読み | クラス.プロパティ--> か <!--UML:assoc 相手 | 読み | クラス.手順()-->
- クラスは、印を置いたページのクラスか、相手のクラスのどちらか。
- プロパティ：性質・下位の組・実例の印の名。その名か中身に、もう一方のクラスの名がある。
- メソッド：概念ページの操作の印（op）の名。その名か中身に、もう一方のクラスの名がある。
- 手順：やり方のページの操作の名（番号は書かない）。その操作から、もう一方のクラスのページへリンクがある。
- アダプタ：<!--UML:assoc 相手 | 読み | アダプタ:ページの名-->。そのページが約束の印（interface）を持ち、二つのクラスのページの両方へリンクしている（2026-12-29）。
印を足す・外すことはしない。引くのは scripts/check-uml-marks.py と uml_visible_marks.py。
"""
import re

import uml_class_marks
import uml_pages
import uml_practice_marks

INTERFACE = re.compile(r"<!--UML:interface ([^|>]+?)\s*(?:\||-->)")
ADAPTER = "アダプタ:"
NUMBER = re.compile(r"^\d+[.　 ]+\s*(?:\d+[　 ]+)?")


def split(ref):
    """「クラス.プロパティ」か「クラス.手順()」を（クラス, 名, 手順か）に分ける。形が違えば None"""
    cls, dot, name = ref.partition(".")
    step = name.endswith("()")
    name = name[:-2] if step else name
    return (cls.strip(), name.strip(), step) if dot and cls.strip() and name.strip() else None


def collect(pages):
    """pages は（ページの名, 印を読む本文）の並び。クラスごとの、プロパティ・手順・ページの名"""
    props, ops, steps, slugs, adapters = {}, {}, {}, {}, {}
    for page, md in pages:
        if INTERFACE.search(md):
            adapters[page] = set(re.findall(r"([\w-]+)\.html", md))
        if re.search(r"<!--UML:(?:class|define) ", md):
            c = uml_class_marks.parse(md)
            slugs.setdefault(c["class"], set()).add(page)
            for name, body in c["op"]:
                ops.setdefault(c["class"], {})[name] = body
            mine = props.setdefault(c["class"], {})
            for name, body in [(a, b) for a, b, _ in c["attr"]] + [(a, "・".join(b)) for a, b, _ in c["genset"]] + [(a, "・".join(b)) for a, b, _ in c["instance"]]:
                mine[name] = f"{mine.get(name, '')}・{body}"
        if "<!--UML:operations " in md:
            o = uml_practice_marks.parse(md)
            slugs.setdefault(o["class"], set()).add(page)
            for name, _, links in o["ops"]:
                steps.setdefault(o["class"], {}).setdefault(NUMBER.sub("", name), set()).update(links["use"] | links["assoc"])
    return {"props": props, "ops": ops, "steps": steps, "slugs": slugs, "adapters": adapters}


def named(text, classes):
    """文の中のクラスの名。長い名から当て、語の一部（「Love駆動開発」の中の「開発」）は数えない"""
    return set(re.findall("|".join(map(re.escape, sorted(classes, key=len, reverse=True))), text))


def fault(site, me, to, ref):
    """接続の印の誤りを一文で返す。合っていれば None"""
    if ref.startswith(ADAPTER):
        page = ref.removeprefix(ADAPTER).strip()
        links = site["adapters"].get(page)
        if links is None:
            return f"「{page}」が、アダプタのページ（約束の印のあるページ）でない"
        lost = [c for c in (me, to) if not links & site["slugs"].get(c, set())]
        return f"アダプタ「{page}」から、「{'」「'.join(lost)}」のページへのリンクが無い" if lost else None
    got = split(ref)
    if not got:
        return f"「{ref}」の形が違う（クラス.プロパティ か クラス.手順()）"
    cls, name, step = got
    if cls not in (me, to):
        return f"「{ref}」のクラスが、このページのクラス「{me}」でも相手「{to}」でもない"
    other = to if cls == me else me
    if step:
        body = site["ops"].get(cls, {}).get(name)
        if body is not None and other in named(f"{name}・{body}", site["slugs"]):
            return None
        links = site["steps"].get(cls, {}).get(name)
        if links is None and body is not None:
            return f"メソッド「{cls}.{name}」の名と中身に、「{other}」が無い"
        if links is None:
            return f"「{cls}」に、手順「{name}」が無い"
        return None if links & site["slugs"].get(other, set()) else f"手順「{cls}.{name}」から、「{other}」のページへのリンクが無い"
    body = site["props"].get(cls, {}).get(name)
    if body is None:
        return f"「{cls}」に、プロパティ「{name}」が無い"
    return None if other in named(f"{name}・{body}", site["slugs"]) else f"プロパティ「{cls}.{name}」の名と中身に、「{other}」が無い"


def site():
    """全ページから collect する"""
    return collect((uml_pages.slug_of(p), uml_pages.text_of(p)) for p in uml_pages.files())


def adapter_name(page):
    """アダプタのページの、約束の名"""
    return next(m.group(1) for p in uml_pages.files() if uml_pages.slug_of(p) == page for m in [INTERFACE.search(uml_pages.text_of(p))] if m)
