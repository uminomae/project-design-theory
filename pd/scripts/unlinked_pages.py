"""まだどこからもリンクしないと決めたページ（docs/rules/decisions.md のそのページの行・2026-12-27）。

自動で作る一覧（site-dita・site-uml・uml-overview）と、HOME の木の検査が、ここを見る。
リンクしてよいと決まったら、ここから外して build-reader-lp.py で組み直す。
"""
UNLINKED = {"creation-framework-patterns"}

# まだサイトへ送らない置き場（docs/rules/joushiki.md 9・2026-12-29）。公開した所に無いページなので、
# DITA の一覧・種類の数・pd/pages.json に、名も出さず数えもしない。出すと決まったら、ここから外して組み直す。
HELD = ("pd/joushiki/",)


def is_held(rel):
    """rel は repo からの道（pd/…）。"""
    return rel.startswith(HELD)
