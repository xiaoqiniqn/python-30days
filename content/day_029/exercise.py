"""Day 29 · 测试与修 bug

下面三个函数都**故意写错了**。不要改测试，改实现。
运行：
    python -m unittest -v
"""


def average(nums: list[float]) -> float:
    """返回平均值，保留 2 位小数。空列表返回 0.0。"""
    # BUG: 试试传空列表会怎样
    return round(sum(nums) / len(nums), 2)


def chunk(xs: list, n: int) -> list[list]:
    """每 n 个一组，最后一组可以不满。n <= 0 抛 ValueError。"""
    if n <= 0:
        raise ValueError("n 必须大于 0")
    # BUG: 最后一组消失了
    result = []
    for i in range(0, len(xs) - n + 1, n):
        result.append(xs[i : i + n])
    return result


def is_perfect(n: int) -> bool:
    """完美数：所有真因数（不含自身）之和等于 n。"""
    # BUG: 因数范围不对，1 和 0 会被误判
    total = 0
    for d in range(1, n + 1):
        if n % d == 0:
            total += d
    return total == n
