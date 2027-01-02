"""まだどこからもリンクしないと決めたページ（docs/rules/decisions.md のそのページの行・2026-12-27）。

自動で作る一覧（site-dita・site-uml・uml-overview）と、HOME の木の検査が、ここを見る。
リンクしてよいと決まったら、ここから外して build-reader-lp.py で組み直す。
"""
UNLINKED = {"creation-framework-patterns", "creation-framework-patterns-en", "creation-figure", "creation-figure-gallery"}

# まだサイトへ送らない置き場。公開した所に無いページなので、
# DITA の一覧・種類の数・pd/pages.json に、名も出さず数えもしない。出すと決まったら、ここから外して組み直す。
# 例：HELD = ("pd/joushiki/",)（「私の常識を疑ってみる」を出すまで・2026-12-29）
HELD = ()


def is_held(rel):
    """rel は repo からの道（pd/…）。"""
    return rel.startswith(HELD)
