"""Day 20 · 参考答案（先自己做完再看）"""

import random
from datetime import date


def roll_dice(seed: int, n: int) -> list[int]:
    r = random.Random(seed)
    return [r.randint(1, 6) for _ in range(n)]


def shuffle_with_seed(seed: int, xs: list) -> list:
    copy = list(xs)
    random.Random(seed).shuffle(copy)
    return copy


def days_between(a: str, b: str) -> int:
    return (date.fromisoformat(b) - date.fromisoformat(a)).days
