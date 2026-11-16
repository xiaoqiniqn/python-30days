"""Day 13 · 参考答案（先自己做完再看）"""


def evens(xs: list[int]) -> list[int]:
    return [x for x in xs if x % 2 == 0]


def sort_by_len(words: list[str]) -> list[str]:
    return sorted(words, key=len)


def flatten(nested: list[list[int]]) -> list[int]:
    return [x for row in nested for x in row]
