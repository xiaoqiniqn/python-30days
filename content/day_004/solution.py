"""Day 04 · 参考答案（先自己做完再看）"""


def grade(score: int) -> str:
    if not 0 <= score <= 100:
        return "invalid"
    if score >= 90:
        return "A"
    if score >= 80:
        return "B"
    if score >= 70:
        return "C"
    if score >= 60:
        return "D"
    return "F"


def max_of_three(a: int, b: int, c: int) -> int:
    result = a
    if b > result:
        result = b
    if c > result:
        result = c
    return result


def is_even(n: int) -> bool:
    return n % 2 == 0
