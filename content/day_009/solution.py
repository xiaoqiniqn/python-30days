"""Day 09 · 参考答案（先自己做完再看）"""


def triangle(n: int) -> str:
    lines = []
    for i in range(1, n + 1):
        lines.append("*" * i)
    return "\n".join(lines)


def multiplication_grid(n: int) -> list[list[int]]:
    grid = []
    for i in range(1, n + 1):
        row = []
        for j in range(1, n + 1):
            row.append(i * j)
        grid.append(row)
    return grid


def count_primes(n: int) -> int:
    count = 0
    for candidate in range(2, n + 1):
        is_prime = True
        for d in range(2, candidate):
            if candidate % d == 0:
                is_prime = False
                break
        if is_prime:
            count += 1
    return count
