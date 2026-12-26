"""まだどこからもリンクしないと決めたページ（docs/rules/decisions.md のそのページの行・2026-12-27）。

自動で作る一覧（site-dita・site-uml・page-relations）と、HOME の木の検査が、ここを見る。
リンクしてよいと決まったら、ここから外して build-reader-lp.py で組み直す。
"""
UNLINKED = {"creation-framework-patterns"}
