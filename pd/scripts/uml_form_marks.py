"""アダプタ・テストコード・記録のページを、形から読む（設計書 DESIGN-page-kinds.md §8.7・2026-12-17）。

形のある所は形から読み、手の印は形から読めない意味だけに使う（§8.6 と同じ見方）。どのページも、印は一行で始まる。
- アダプタ <!--UML:interface 約束の名-->：印のすぐ後の表を読む。2 列目からの見出し＝«interface» の操作、
  1 列目の行＝約束を満たす見方（Realization）。見方ごとに「（見方）では…」で始まる章が、その実現の中身。
- テストコード <!--UML:tests 約束の名-->：何を確かめるページか。印のあとの最初の章の見出し＝使う前の制約（Constraint）、
  太字で始まる箇条（- **…**）＝使うときの条件、ページの表の 1 列目の行＝確かめる場合（テストの件）。
  確かめる場合は、アダプタのページのどれかの表の 1 列目と、同じ並びでなければならない（片方だけ増えたら止める）。
- 記録 <!--UML:instances 型の名-->：印のあとの章（「このページ」で始まる章の手前まで）＝同じ型の、時ごとの姿
  （InstanceSpecification）。並び＝時の順。枠の値は見出しから読めないので、要る章にだけ <!--UML:slot 枠 = 値--> を手で置く。
"""
import re

SEP = re.compile(r"^\|[-| :]+\|?\s*$")


def cells(line):
    return [re.sub(r"<a class=\"info-i\"[^>]*></a>", "", c).strip() for c in line.strip().strip("|").split(" | ")]


def tables(md):
    """md の表を、上から順に [(見出しの列, [行の列])] で返す"""
    out, cur = [], []
    for ln in md.split("\n") + [""]:
        if ln.startswith("|"):
            cur.append(ln)
            continue
        if cur:
            body = [cells(x) for x in cur[1:] if not SEP.match(x.strip())]
            out.append((cells(cur[0]), body))
            cur = []
    return out


def one(md, kind):
    m = re.findall(rf"<!--UML:{kind} (.+?)-->", md)
    if len(m) != 1:
        raise ValueError(f"<!--UML:{kind} …--> が {len(m)} 個（ページに一つ）")
    return m[0].strip()


def interface(md):
    name = one(md, "interface")
    rest = md.split(f"<!--UML:interface {name}-->", 1)[1]
    t = tables(rest)
    if not t:
        raise ValueError("interface の印のあとに表が無い")
    head, rows = t[0]
    real = [r[0] for r in rows if r and r[0]]
    heads = re.findall(r"^## (.+)$", md, re.M)
    missing = [r for r in real if not any(h.startswith(r + "では") for h in heads)]
    if missing:
        raise ValueError(f"見方 {'・'.join(missing)} の章（「（見方）では…」）が無い")
    return {"name": name, "ops": head[1:], "realizations": real, "tables": [[r[0] for r in b if r] for _, b in tables(md)]}


def tests(md):
    name = one(md, "tests")
    rest = md.split(f"<!--UML:tests {name}-->", 1)[1]
    h = re.search(r"^## (.+)$", rest, re.M)
    if not h:
        raise ValueError("tests の印のあとに章が無い")
    t = tables(rest)
    if not t:
        raise ValueError("tests の印のあとに、確かめる場合の表が無い")
    return {"name": name, "constraint": h.group(1).strip(),
            "conditions": re.findall(r"^- \*\*(.+?)\*\*", rest, re.M),
            "cases": [r[0] for r in t[0][1] if r]}


def instances(md):
    name = one(md, "instances")
    rest = md.split(f"<!--UML:instances {name}-->", 1)[1]
    out = []
    for sec in re.split(r"^## ", rest, flags=re.M)[1:]:
        head = sec.split("\n", 1)[0].strip()
        if head.startswith("このページ"):
            break
        slots = []
        for s in re.findall(r"<!--UML:slot (.+?)-->", sec):
            if "=" not in s:
                raise ValueError(f"slot の印に「=」が無い：{s}")
            k, v = (x.strip() for x in s.split("=", 1))
            slots.append((k, v))
        out.append((head, slots))
    if not out:
        raise ValueError("instances の印のあとに章が無い")
    return {"name": name, "instances": out}
