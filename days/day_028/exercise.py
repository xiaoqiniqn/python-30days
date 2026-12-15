"""Day 28 · dataclass 与类型注解

把 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""

from dataclasses import dataclass


@dataclass
class Task:
    """字段：title: str、done: bool = False。"""

    # TODO: 在这里写两个字段（title 必须在前，done 有默认值）
    # 提示：不加字段的话 Task("a") 会直接 TypeError

    def complete(self) -> None:
        """把 done 设为 True。"""
        # TODO
        raise NotImplementedError("complete 还没写")

    def label(self) -> str:
        """已完成返回 '[x] 标题'，未完成返回 '[ ] 标题'。"""
        # TODO
        raise NotImplementedError("label 还没写")


def progress(tasks: list[Task]) -> float:
    """已完成百分比，保留 1 位小数；空列表返回 0.0。"""
    # TODO
    raise NotImplementedError("progress 还没写")


def pending(tasks: list[Task]) -> list[str]:
    """未完成任务的标题列表，保持原顺序。"""
    # TODO
    raise NotImplementedError("pending 还没写")
