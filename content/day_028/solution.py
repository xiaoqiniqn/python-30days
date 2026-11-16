"""Day 28 · 参考答案（先自己做完再看）"""

from dataclasses import dataclass


@dataclass
class Task:
    title: str
    done: bool = False

    def complete(self) -> None:
        self.done = True

    def label(self) -> str:
        mark = "x" if self.done else " "
        return f"[{mark}] {self.title}"


def progress(tasks: list[Task]) -> float:
    if not tasks:
        return 0.0
    done = sum(1 for t in tasks if t.done)
    return round(done / len(tasks) * 100, 1)


def pending(tasks: list[Task]) -> list[str]:
    return [t.title for t in tasks if not t.done]
