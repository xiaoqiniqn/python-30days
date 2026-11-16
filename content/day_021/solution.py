"""Day 21 · 参考答案（先自己做完再看）"""


def squares(n: int):
    for i in range(1, n + 1):
        yield i * i


def take(iterable, k: int) -> list:
    result = []
    for i, item in enumerate(iterable):
        if i >= k:
            break
        result.append(item)
    return result


def running_total(xs: list[int]):
    total = 0
    for x in xs:
        total += x
        yield total
