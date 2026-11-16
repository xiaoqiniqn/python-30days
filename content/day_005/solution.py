"""Day 05 · 参考答案（先自己做完再看）"""


def is_leap(year: int) -> bool:
    return year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)


def can_drive(age: int, has_license: bool) -> bool:
    return age >= 18 and has_license


def sign(n: int) -> int:
    if n > 0:
        return 1
    if n < 0:
        return -1
    return 0
