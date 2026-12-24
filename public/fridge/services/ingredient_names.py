"""在庫・画像認識・レシピで表記が違う食材名をそろえる。

画像認識は「卵」「にんじん」、レシピは「鶏卵」「人参」のように書くため、そのまま比べると一致しない。
"""
import re
import unicodedata
from typing import Iterable, Set

_SAME = [
    ("鶏卵", "卵", "たまご", "玉子"),
    ("米飯", "ご飯", "ごはん", "白ご飯"),
    ("人参", "にんじん", "ニンジン"),
    ("玉ねぎ", "たまねぎ", "タマネギ", "玉葱"),
    ("ジャガイモ", "じゃがいも", "じゃが芋"),
    ("ニンニク", "にんにく"),
    ("生姜", "しょうが", "ショウガ"),
    ("ネギ", "ねぎ", "長ねぎ", "長ネギ"),
    ("トマト", "ミニトマト", "プチトマト"),
    ("トウモロコシ", "とうもろこし", "コーン"),
    ("エビ", "えび", "海老"),
    ("ナス", "なす", "茄子"),
    ("豆腐", "とうふ"),
    ("醤油", "しょうゆ"),
    ("ひき肉", "挽き肉", "挽肉"),
    ("豚ひき肉", "豚挽き肉", "豚挽肉"),
    ("キノコ", "きのこ", "キノコ類", "しめじ", "しいたけ", "シイタケ", "えのきだけ", "エノキタケ", "まいたけ"),
]
_CANONICAL = {name: group[0] for group in _SAME for name in group}

# 左の食材があれば、右の書き方をしたレシピにも使える(逆は成り立たない)
_ALSO = {
    "鶏もも肉": ("鶏肉", "肉"),
    "鶏肉": ("肉",),
    "豚肉": ("肉",),
    "牛肉": ("肉",),
    "豚ひき肉": ("ひき肉", "肉"),
    "ひき肉": ("肉",),
}


def canonical(name: str) -> str:
    text = unicodedata.normalize("NFKC", str(name or ""))
    text = re.sub(r"\(.*?\)", "", text).strip()      # 「豚肉（薄切り）」→「豚肉」
    return _CANONICAL.get(text, text)


def available(names: Iterable[str]) -> Set[str]:
    """在庫の食材名から、レシピの材料と照合できる名前の集合を作る。"""
    found = {canonical(n) for n in names} - {""}
    for name in list(found):
        found.update(_ALSO.get(name, ()))
    return found
