#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""デザインフローを発達の円にじかに重ねた図（pd/assets/img/design-flow-merged-circle.svg）を、三つの正本から合成する。

組み立ての表：pd/src/content/design-flow-circle.json（置き場と、この図にだけある語・色）。
正本：pd/src/content/design-flow.json（フローの語）・pd/src/content/design-flow-server.json（サーバーの呼び名と色）・
pd/reader/self-stage-circle.json（発達の円の軸・周りの語・色・段階の φ ψ）。正本を直せば、この図も変わる。
--check は、今の SVG が正本から作ったものと同じかだけを見る（scripts/check.sh が回す）。

骨組みの使い回し：組み立ての表を引数に渡すと（python3 -I pd/scripts/build-design-flow-circle-svg.py <表> [--check]）、
その表の base が指す表の骨組み（軸・層の帯・i と −i・止観する私・入力と出力の矢印）を土台に、drop で外す物を外し、
表の items を上に重ねる。out・reader・img で書き出す先と alt を置き換える本文を決める。sources に {"p": "pd からの道"} と書けば、
{p:道} でその JSON を引ける（リストは空白でつなぐ）。例：pd/src/content/psyche-asis-circle.json（2026-12-12）。
"""
import json, math, re, sys
from pathlib import Path
from xml.sax.saxutils import escape, quoteattr

PD = Path(__file__).resolve().parent.parent
LAYOUT = PD / 'src/content/design-flow-circle.json'
FLOW = PD / 'src/content/design-flow.json'
SERVER = PD / 'src/content/design-flow-server.json'
CIRCLE = PD / 'reader/self-stage-circle.json'
OUT = PD / 'assets/img/design-flow-merged-circle.svg'


READER = PD / 'knowledge/research/design-flow/READER-design-flow.md'


def with_alt(md, img, alt, reader=READER):
    """読み物の本文の img の alt を、正本から作った説明に置き換えた文を返す（本文に説明を写して持たない）。"""
    if reader.suffix == '.json':
        # 図の台帳（concept-figures.json）：image がこの図の一件の alt を置き換える（2026-12-13・まとめのページにも同じ図を出すため）
        pat = re.compile(r'("image": "\.\./assets/img/' + re.escape(img) + r'",\s*"alt": )"(?:[^"\\]|\\.)*"')
        if len(pat.findall(md)) != 1:
            raise SystemExit(f'{reader.name} に {img} の図がちょうど一つ無い')
        return pat.sub(lambda m: m.group(1) + json.dumps(alt, ensure_ascii=False), md)
    pat = re.compile(r'(<img src="\.\./assets/img/' + re.escape(img) + r'" alt=")[^"]*(")')
    if len(pat.findall(md)) != 1:
        raise SystemExit(f'{reader.name} に {img} の img がちょうど一つ無い')
    return pat.sub(lambda m: m.group(1) + escape(alt, {'"': '&quot;'}) + m.group(2), md)


def load(p):
    return json.loads(p.read_text(encoding='utf-8'))


def circle_path(d, path):
    """発達の円の JSON を道で引く：axes.horizontal.left・axes.vertical.top.0・around:135（角度の語）。"""
    if path.startswith('around:'):
        hit = [z['word'] for z in d['around'] if z['angle'] == int(path[7:])]
        if not hit:
            raise KeyError(path)
        return hit[0]
    v = d
    for part in path.split('.'):
        v = v[int(part)] if isinstance(v, list) else v[part]
    return v


def json_path(d, path):
    v = d
    for part in path.split('.'):
        v = v[int(part)] if isinstance(v, list) else v[part]
    return ' '.join(v) if isinstance(v, list) else v


def dropped(e, rules, fill):
    """骨組みの物を外すか。{"color": 鍵} はその色の文字と label の行を、{"a": {...}} は属性が合う物を、{"k": {...}} は物の鍵（label の x・y など）が合う物を外す。"""
    for r in rules:
        if 'k' in r and all(e.get(k) == v for k, v in r['k'].items()):
            return None
        if 'a' in r and all(e.get('a', {}).get(k) == v for k, v in r['a'].items()):
            return None
        if 'color' in r:
            if e['el'] == 'label':
                lines = [l for l in e['lines'] if l[0] != r['color']]
                if not lines:
                    return None
                e = dict(e, lines=lines)
            elif e.get('a', {}).get('fill') == r['color'] and 't' in e:
                return None
    return e


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    layout = Path(args[0]).resolve() if args else LAYOUT
    lay, srv, cir = load(layout), load(SERVER), load(CIRCLE)
    out, reader, img = OUT, READER, OUT.name
    if 'base' in lay:
        base = load(layout.parent / lay['base'])
        rules = lay.get('drop', [])
        items = [e2 for e2 in (dropped(e, rules, None) for e in base['items']) if e2 is not None]
        lay = dict(base, **{k: v for k, v in lay.items() if k not in ('items', 'colors')},
                   colors=dict(base['colors'], **lay.get('colors', {})), items=items + lay['items'])
    if 'out' in lay:
        out, reader = PD / lay['out'], PD / lay['reader']
        img = out.name
    extra = {k: load(PD / v) for k, v in lay.get('sources', {}).items()}
    flow = {t['key']: re.sub(r'<br\s*/?>', '', t['ja']) for t in load(FLOW)['texts'] if t.get('key')}
    tables = {'f': flow.get, 'w': srv['words'].get, 't': srv.get('terms', {}).get, 'v': srv['colors'].get,
              'k': cir['colors'].get, 'c': lay['colors'].get}

    def fill(s):
        def one(m):
            kind, key = m.group(1), m.group(2)
            try:
                if kind == 's':
                    v = circle_path(cir, key)
                elif kind in extra:
                    v = json_path(extra[kind], key)
                else:
                    v = tables[kind](key)
            except (KeyError, IndexError, ValueError):
                v = None
            if v is None:
                raise SystemExit(f'{layout.name}: 引けない鍵 {{{kind}:{key}}}')
            return v
        return re.sub(r'\{([fwtvskcp]):([a-z_0-9.:-]+)\}', one, str(s))

    cx, cy = lay['cx'], lay['cy']

    def P(th, r):
        t = math.radians(th)
        return cx - r * math.sin(t), cy + r * math.cos(t)

    def attrs(a):
        return ''.join(f' {k}={quoteattr(fill(v))}' for k, v in a.items())

    def el(e):
        kind = e['el']
        if kind == 'label':
            out = []
            for i, (c, t) in enumerate(e['lines']):
                fs = e['fs'] if i == 0 else max(e['fs'] - 1, 11)  # 二行目も 11 より小さくしない（2026-12-12）
                w = ' font-weight="700"' if i == 0 else ''
                out.append(f'<text x="{e["x"]}" y="{e["y"] + i * 13}" text-anchor="{e["anchor"]}" font-size="{fs}" fill="{fill(c)}"{w} '
                           f'stroke="white" stroke-width="3" stroke-linejoin="round" paint-order="stroke">{escape(fill(t))}</text>')
            return '\n'.join(out)
        if kind == 'stage-band':
            g = [s for s in cir['stages'] if s['stage'] == e['stage']]
            if not g:
                raise SystemExit(f'{LAYOUT.name}: 発達の円に段階 {e["stage"]} が無い')
            r = e['r']
            (x1, y1), (x2, y2) = P(g[0]['phi'], r), P(g[0]['psi'], r)
            large = 1 if g[0]['psi'] - g[0]['phi'] > 180 else 0
            return f'<path d="M{x1:.1f} {y1:.1f} A{r} {r} 0 {large} 1 {x2:.1f} {y2:.1f}"{attrs(e["a"])}/>'
        inner = escape(fill(e['t'])) if 't' in e else ''
        inner += ''.join(el(c) for c in e.get('c', []))
        return f'<{kind}{attrs(e.get("a", {}))}>{inner}</{kind}>' if inner else f'<{kind}{attrs(e.get("a", {}))}/>'

    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" style="color:{fill("{c:ink}")}" viewBox="{lay["viewBox"]}" role="img" '
           f'aria-label={quoteattr(fill(lay["alt"]))}>\n' + '\n'.join(el(e) for e in lay['items']) + '\n</svg>\n')
    md = reader.read_text(encoding='utf-8')
    md2 = with_alt(md, img, fill(lay["alt"]), reader)
    if '--check' in sys.argv:
        if not out.exists() or out.read_text(encoding='utf-8') != svg or md != md2:
            again = ' ' + str(layout.relative_to(PD.parent)) if args else ''
            print(f'{out.relative_to(PD.parent)} か本文の alt が、正本と食い違う。python3 -I pd/scripts/build-design-flow-circle-svg.py{again} で作り直す')
            return 1
        print('OK', img)
        return 0
    out.write_text(svg, encoding='utf-8')
    if md != md2:
        reader.write_text(md2, encoding='utf-8')
        print('WROTE', reader.relative_to(PD.parent), '(alt)')
    print('WROTE', out.relative_to(PD.parent))
    return 0


if __name__ == '__main__':
    sys.exit(main())
