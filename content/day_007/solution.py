"""Day 07 · 参考答案（先自己做完再看）"""


def sum_to(n: int) -> int:
    total = 0
    for i in range(1, n + 1):
        total += i
    return total


def factorial(n: int) -> int:
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def times_table(n: int) -> list[str]:
    rows = []
    for i in range(1, n + 1):
        rows.append(f"{n} x {i} = {n * i}")
    return rows
