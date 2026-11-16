"""Day 02 · 参考答案（先自己做完再看）"""


def circle_area(r: float) -> float:
    return round(3.14159 * r**2, 2)


def split_bill(total: float, people: int) -> float:
    return round(total / people, 2)


def to_seconds(hours: int, minutes: int, seconds: int) -> int:
    return hours * 3600 + minutes * 60 + seconds
