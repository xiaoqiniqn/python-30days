"""Day 16 · 参考答案（先自己做完再看）"""


def common(a: list, b: list) -> list:
    return sorted(set(a) & set(b))


def unique_in_order(xs: list) -> list:
    seen = set()
    result = []
    for x in xs:
        if x not in seen:
            seen.add(x)
            result.append(x)
    return result


def count_pairs(xs: list[int], target: int) -> int:
    count = 0
    for i in range(len(xs)):
        for j in range(i + 1, len(xs)):
            if xs[i] + xs[j] == target:
                count += 1
    return count
