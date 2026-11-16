"""Day 14 · 字典基础

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""


def word_count(text: str) -> dict[str, int]:
    """统计词频，统一小写，按空白切分。"""
    # TODO: counts.get(word, 0) + 1
    raise NotImplementedError("word_count 还没写")


def invert(d: dict) -> dict:
    """键值互换（值都不重复）。"""
    # TODO: 字典推导式
    raise NotImplementedError("invert 还没写")


def get_or(d: dict, key, default):
    """自己实现 d.get：有就返回，没有就返回 default。不许直接调用 d.get。"""
    # TODO: if key in d
    raise NotImplementedError("get_or 还没写")
