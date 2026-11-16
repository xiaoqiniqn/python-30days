"""Day 14 · 参考答案（先自己做完再看）"""


def word_count(text: str) -> dict[str, int]:
    counts = {}
    for word in text.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def invert(d: dict) -> dict:
    return {value: key for key, value in d.items()}


def get_or(d: dict, key, default):
    if key in d:
        return d[key]
    return default
