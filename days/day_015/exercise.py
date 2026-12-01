"""Day 15 · 字典进阶

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    """按长度分组，键是 int，值是单词列表，保持原顺序。"""
    # TODO: setdefault(len(w), []).append(w)
    raise NotImplementedError("group_by_length 还没写")


def total_price(cart: list[dict]) -> float:
    """购物车总价 = Σ price * qty，结果 round 到 2 位。"""
    # TODO: 遍历字典列表
    raise NotImplementedError("total_price 还没写")


def top_n(scores: dict[str, int], n: int) -> list[str]:
    """分数最高的前 n 个键；同分按键的字母序；n 超过总数就全给。"""
    # TODO: sorted(items, key=...) 然后切片
    raise NotImplementedError("top_n 还没写")
