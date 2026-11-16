"""Day 26 · 魔法方法

把两个类的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""


class Vector:
    """二维向量，支持 + - == 和漂亮的打印。"""

    def __init__(self, x: float, y: float):
        # TODO
        raise NotImplementedError("Vector.__init__ 还没写")

    def __add__(self, other):
        # TODO: 返回新 Vector
        raise NotImplementedError("__add__ 还没写")

    def __sub__(self, other):
        # TODO: 返回新 Vector
        raise NotImplementedError("__sub__ 还没写")

    def __eq__(self, other):
        # TODO
        raise NotImplementedError("__eq__ 还没写")

    def __repr__(self):
        # TODO: 形如 Vector(1, 2)
        raise NotImplementedError("__repr__ 还没写")


class Bag:
    """能 len()、能 in、能相加的袋子。"""

    def __init__(self, items):
        # TODO: 复制一份
        raise NotImplementedError("Bag.__init__ 还没写")

    def __len__(self):
        raise NotImplementedError("__len__ 还没写")

    def __contains__(self, item):
        raise NotImplementedError("__contains__ 还没写")

    def __add__(self, other):
        # TODO: 返回新 Bag
        raise NotImplementedError("Bag.__add__ 还没写")
