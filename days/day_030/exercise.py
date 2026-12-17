"""Day 30 · 毕业项目：命令行待办清单

把 TODO 全部填完，然后运行：
    python -m unittest -v

结构：self.tasks 是一个列表，每项是 {"title": str, "done": bool}。
"""

import json


class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title: str) -> int:
        """添加任务，返回它的下标。"""
        # TODO
        raise NotImplementedError("add 还没写")

    def complete(self, index: int) -> None:
        """标记完成。下标越界抛 IndexError。"""
        # TODO
        raise NotImplementedError("complete 还没写")

    def remove(self, index: int) -> None:
        """删除任务。下标越界抛 IndexError。"""
        # TODO
        raise NotImplementedError("remove 还没写")

    def pending(self) -> list[str]:
        """未完成任务的标题，保持原顺序。"""
        # TODO
        raise NotImplementedError("pending 还没写")

    def done_count(self) -> int:
        """已完成的数量。"""
        # TODO
        raise NotImplementedError("done_count 还没写")

    def save(self, path) -> None:
        """存成 JSON（ensure_ascii=False）。"""
        # TODO
        raise NotImplementedError("save 还没写")

    @classmethod
    def load(cls, path) -> "TodoList":
        """从 JSON 读回来。"""
        # TODO: 用 cls() 而不是 TodoList()
        raise NotImplementedError("load 还没写")
