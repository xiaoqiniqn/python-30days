"""Day 11 · 参考答案（先自己做完再看）"""


def second_largest(xs: list[int]):
    uniq = sorted(set(xs))
    if len(uniq) < 2:
        return None
    return uniq[-2]


def rotate(xs: list, k: int) -> list:
    if not xs:
        return []
    k = k % len(xs)
    if k == 0:
        return xs[:]
    return xs[-k:] + xs[:-k]


def sum_positive(xs: list[int]) -> int:
    total = 0
    for x in xs:
        if x > 0:
            total += x
    return total
