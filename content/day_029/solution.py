"""Day 29 · 参考答案（先自己做完再看）

三个 bug 各自的位置：
1. average  —— 空列表除零
2. chunk    —— range 的终点漏掉最后一组
3. is_perfect —— 因数范围包含自身，且没挡 n < 2
"""


def average(nums: list[float]) -> float:
    if not nums:
        return 0.0
    return round(sum(nums) / len(nums), 2)


def chunk(xs: list, n: int) -> list[list]:
    if n <= 0:
        raise ValueError("n 必须大于 0")
    result = []
    for i in range(0, len(xs), n):
        result.append(xs[i : i + n])
    return result


def is_perfect(n: int) -> bool:
    if n < 2:
        return False
    total = 0
    for d in range(1, n):
        if n % d == 0:
            total += d
    return total == n
