#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Web サーバーのたとえの図（pd/assets/img/design-flow-server.svg）を、正本の JSON から作る。

正本：pd/src/content/design-flow-server.json（図の中身）と、pd/src/content/design-flow.json（フローの語。key で引く）。
--check は、今の SVG が正本から作ったものと同じかだけを見る（scripts/check.sh が回す）。
"""
import json, re, sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

PD = Path(__file__).resolve().parent.parent
SRC = PD / 'src/content/design-flow-server.json'
FLOW = PD / 'src/content/design-flow.json'
OUT = PD / 'assets/img/design-flow-server.svg'


READER = PD / 'knowledge/research/design-flow/READER-design-flow.md'


def with_alt(md, img, alt):
    """読み物の本文の img の alt を、正本から作った説明に置き換えた文を返す（本文に説明を写して持たない）。"""
    pat = re.compile(r'(<img src="\.\./assets/img/' + re.escape(img) + r'" alt=")[^"]*(")')
    if len(pat.findall(md)) != 1:
        raise SystemExit(f'{READER.name} に {img} の img がちょうど一つ無い')
    return pat.sub(lambda m: m.group(1) + escape(alt, {'"': '&quot;'}) + m.group(2), md)


def flow_words():
    """デザインフローの図の語を key で引く表。改行の <br> は外す。"""
    d = json.loads(FLOW.read_text(encoding='utf-8'))
    return {t['key']: re.sub(r'<br\s*/?>', '', t['ja']) for t in d['texts'] if t.get('key')}


def filler(src):
    """{f:鍵}・{w:鍵}・{t:鍵}・{c:名} を置き換える関数を返す。引けない鍵は止める。"""
    tables = {'f': flow_words(), 'w': src['words'], 't': src.get('terms', {}), 'c': src['colors']}

    def fill(s):
        def one(m):
            kind, key = m.group(1), m.group(2)
            if key not in tables[kind]:
                raise SystemExit(f'{SRC.name}: 引けない鍵 {{{kind}:{key}}}')
            return tables[kind][key]
        return re.sub(r'\{([fwtc]):([a-z_]+)\}', one, s)
    return fill


def render(src):
    fill = filler(src)

    def el(e):
        attrs = ''.join(f' {k}={quoteattr(fill(v))}' for k, v in e.get('a', {}).items())
        inner = escape(fill(e['t'])) if 't' in e else ''
        inner += ''.join(el(c) for c in e.get('c', []))
        return f'<{e["el"]}{attrs}>{inner}</{e["el"]}>' if inner else f'<{e["el"]}{attrs}/>'

    head = (f'<svg xmlns="http://www.w3.org/2000/svg" style="color:{src["colors"]["ink"]}" viewBox="{src["viewBox"]}" '
            f'role="img" aria-label={quoteattr(fill(src["alt"]))}>')
    return head + '\n' + '\n'.join(el(e) for e in src['items']) + '\n</svg>\n'


def main():
    src = json.loads(SRC.read_text(encoding='utf-8'))
    svg = render(src)
    fill = filler(src)
    md = READER.read_text(encoding='utf-8')
    md2 = with_alt(md, 'design-flow-server.svg', fill(src["alt"]))
    if '--check' in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding='utf-8') != svg or md != md2:
            print(f'{OUT.relative_to(PD.parent)} か本文の alt が、正本（{SRC.name}）と食い違う。python3 -I pd/scripts/build-design-flow-server-svg.py で作り直す')
            return 1
        print('OK design-flow-server.svg')
        return 0
    OUT.write_text(svg, encoding='utf-8')
    if md != md2:
        READER.write_text(md2, encoding='utf-8')
        print('WROTE', READER.relative_to(PD.parent), '(alt)')
    print('WROTE', OUT.relative_to(PD.parent))
    return 0


if __name__ == '__main__':
    sys.exit(main())
