"""Day 20 · 标准库

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""

import random
from datetime import date


def roll_dice(seed: int, n: int) -> list[int]:
    """掷 n 次骰子（1-6），用 random.Random(seed) 保证可复现。"""
    # TODO: 自己造一个 Random 实例
    raise NotImplementedError("roll_dice 还没写")


def shuffle_with_seed(seed: int, xs: list) -> list:
    """返回打乱后的新列表，原列表不动。"""
    # TODO: 先复制，再 shuffle
    raise NotImplementedError("shuffle_with_seed 还没写")


def days_between(a: str, b: str) -> int:
    """两个 'YYYY-MM-DD' 相差多少天（b - a，可负）。"""
    # TODO: date.fromisoformat
    raise NotImplementedError("days_between 还没写")
