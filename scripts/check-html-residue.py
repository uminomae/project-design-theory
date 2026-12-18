#!/usr/bin/env python3
"""公開の HTML に、生成で埋まらなかった印と、組み立てで変わらなかった Markdown のリンクが残っていないかを確かめる。

- 帯の印 <!--MODEL-->・<!--STATUS…-->・<!--SOURCE…-->・<!--LAST-REVIEW-->（DESIGN-page-kinds.md §10.2）。
  生成が埋めるはずの印が残ると、帯の行が黙って欠ける。
- 生の Markdown のリンク [言葉](….html)。正本の md の書き方が崩れると、リンクにならずに地の文に出る（2026-12-18 の朝に 3 枚で起きた）。

生成（pd/scripts/build-reader-lp.py）も、書き出す前に同じもの（scripts/page_marks.py の residue）で止める。ここは、手書きのページと
cs の生成も含めた、公開の HTML の全部を見る。対象は scripts/check-page-kinds.py と同じ（pages.yml が出すもの）。

使い方：python3 -I scripts/check-html-residue.py
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(HERE)
sys.path.insert(0, HERE)
from page_marks import residue  # noqa: E402


def _kinds():
    spec = importlib.util.spec_from_file_location("check_page_kinds", os.path.join(HERE, "check-page-kinds.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    k = _kinds()
    paths = [os.path.join("pd", f) for f in k.files()] + k.other_files()
    errs = []
    for rel in paths:
        s = open(os.path.join(REPO, rel), encoding="utf-8").read()
        for what, sample in residue(s):
            errs.append(f"{rel}：{what}が残っている：{sample}")
    if errs:
        print("\n".join(errs))
        print(f"ERROR: 公開の HTML に残ってはいけないもの {len(errs)} 件。正本か雛形を直して、生成し直す（DESIGN-page-kinds.md §10.2）")
        sys.exit(1)
    print(f"OK：{len(paths)} ファイル")


if __name__ == "__main__":
    main()
