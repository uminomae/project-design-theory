"""公開の HTML の印と帯を読む決まりを、一か所に置く（2026-12-18・12-17 の作業のレビューの束 1）。

同じものを道具ごとに別の書き方で読んでいたので（meta の読み方・帯の正本の行・英語版の見分け）、
検査（check-page-kinds.py）・数える道具（count-band-models.py）・部品表（build-pages-json.py）・生成の終わりの検査が、ここを引く。

決まりの正本は pd/knowledge/research/site-about/DESIGN-page-kinds.md の §4・§10。
"""
import re

# 帯（題の上の注意書き）。§10.2 の組み立て：1 書き手と最終更新・2 最終レビュー・3 状態・4 正本・5 注記
BAND_RE = re.compile(r'<div class="draft-banner">(.*?)</div>', re.S)
# 帯の「正本」の行のリンク先（repo からの相対の道）
SOURCE_RE = re.compile(r'(?:正本：|Source:\s*)<a href="https://github\.com/uminomae/project-design-theory/blob/[^/"]+/([^"#?]+)"')
# 帯の行の頭（§10.2 の 3・4。帯のあるページは、どの言語でもこの二行を持つ）
STATUS_HEAD = re.compile(r"(?:状態|Status)\s*[:：]")
SOURCE_HEAD = re.compile(r"(?:正本|Source)\s*[:：]")

# 帯を生成の外で手書きするページ（§10.2・段 C）。帯のあるページは、生成の道具の表か、ここのどちらか一つに入る。
# ここに足すときは、手書きにするわけを設計書に書く
BAND_HANDWRITTEN = {
    "pd/reader/gravity-love.html",                 # 初版から手書きの読み物。図は canvas
    "pd/reader/gravity-love-en.html",              # その英語版
    "pd/content/experiments/emotion-sphere.html",  # 3D の試作。html が原稿
    "ks/connection-stability.html",                # 日英が一枚の html
    "ks/signal-layers.html",                       # 同上
}

# 生成のあとに、公開の HTML に残ってはいけないもの（§10.2。生成が埋める印と、組み立てで変わらなかった Markdown のリンク）
RESIDUE = (
    (re.compile(r"<!--\s*(MODEL|STATUS|SOURCE|LAST-REVIEW)\b[^>]*-->"), "帯の埋まらない印"),
    (re.compile(r"\[[^\]\n<>]{1,200}\]\([^)\s]*\.html(?:#[^)\s]*)?\)"), "生の Markdown のリンク"),
)


def metas(s, name):
    """<meta name="name" content="…"> の値を、出てくる順に全部。"""
    return re.findall(r'<meta name="%s" content="([^"]*)">' % re.escape(name), s)


def meta(s, name):
    """印が一つならその値。無いか二つ以上なら None。"""
    m = metas(s, name)
    return m[0] if len(m) == 1 else None


def page_is_en(s):
    """ページの言語が英語か（<html lang="en">）。ファイル名（-en.html）でなく、ページの宣言で見る。"""
    return re.search(r'<html[^>]*\blang="en"', s) is not None


def band_is_en(band):
    """帯一つが英語か。日英が一枚の html のページ（ks）は帯が言語ごとに二つあるので、帯の文で見る。"""
    return re.search(r"AI \(", band) is not None and re.search(r"AI（", band) is None


def residue(s):
    """公開の HTML に残ってはいけないものを [(種類, 見本)] で返す。"""
    out = []
    for rx, what in RESIDUE:
        for m in rx.finditer(s):
            out.append((what, m.group(0)[:80]))
    return out


def band_rows_missing(s):
    """帯ごとに、欠けた行（状態・正本）を返す。帯の無いページは []。雛形の印（<!--STATUS-->・<!--SOURCE-->）は行があると見る。"""
    out = []
    for b in BAND_RE.finditer(s):
        raw = b.group(1)
        band = re.sub(r"<!--.*?-->", "", raw, flags=re.S)
        miss = []
        if not STATUS_HEAD.search(band) and "<!--STATUS" not in raw:
            miss.append("状態")
        if not SOURCE_HEAD.search(band) and "<!--SOURCE" not in raw:
            miss.append("正本")
        if miss:
            out.append(miss)
    return out
