"""Day 30 · 参考答案（先自己做完再看）"""

import json


class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, title: str) -> int:
        self.tasks.append({"title": title, "done": False})
        return len(self.tasks) - 1

    def complete(self, index: int) -> None:
        self.tasks[index]["done"] = True

    def remove(self, index: int) -> None:
        del self.tasks[index]

    def pending(self) -> list[str]:
        return [t["title"] for t in self.tasks if not t["done"]]

    def done_count(self) -> int:
        return sum(1 for t in self.tasks if t["done"])

    def save(self, path) -> None:
        with open(path, "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=2)

    @classmethod
    def load(cls, path) -> "TodoList":
        with open(path, "r", encoding="utf-8") as f:
            tasks = json.load(f)
        todo = cls()
        todo.tasks = tasks
        return todo
