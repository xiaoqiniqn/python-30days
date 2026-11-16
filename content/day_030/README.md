# Day 30 · 毕业项目：命令行待办清单

**难度** ★★★★★ ｜ **阶段** 面向对象 ｜ **技能** 综合：类 + 列表 + JSON + 文件

30 天的东西今天全用上：类、列表、字典、推导式、异常、JSON、文件读写。

---

## 一、要做什么

一个能存盘的待办清单。核心是一个类：

```python
todo = TodoList()
todo.add("复习 Day 30")
todo.add("写周报")
todo.complete(0)

todo.pending()      # ['写周报']
todo.done_count()   # 1

todo.save("todo.json")          # 存到磁盘
again = TodoList.load("todo.json")
again.pending()                 # ['写周报']  ← 关掉程序也还在
```

这里没有花哨的新语法，难的是**把已经会的东西组织成一个小系统**：
状态放在哪、谁负责改状态、出错怎么报、怎么持久化。

---

## 二、接口

### `TodoList()`

新建空清单，任务存在 `self.tasks` 里（列表，每个元素是 `{"title": ..., "done": ...}`）。

### `add(title) -> int`

添加任务，返回它的**下标**（第一个是 0）。

### `complete(index) -> None`

把第 `index` 个任务标记完成。下标越界抛 `IndexError`。

### `remove(index) -> None`

删掉第 `index` 个任务。下标越界抛 `IndexError`。

### `pending() -> list[str]`

所有**未完成**任务的标题，保持原顺序。

### `done_count() -> int`

已完成的数量。

### `save(path) -> None`

存成 JSON：一个列表，每项 `{"title": ..., "done": ...}`。
**用 `ensure_ascii=False`**，否则中文变 `\uXXXX`。

### `TodoList.load(path) -> TodoList`

`@classmethod`，从 JSON 读回来，返回新的 `TodoList`。

---

## 三、自测

```bash
python -m unittest -v
```

测试在 `_tmp_todo/` 里读写文件，跑完自动删。

<details>
<summary>卡住再看：提示</summary>

- 列表下标检查可以直接靠 Python：`self.tasks[index]` 越界自然抛 `IndexError`，
  你什么都不用写。想自己报错就 `if index < 0 or index >= len(self.tasks): raise IndexError(...)`。
- `save`：
  ```python
  with open(path, "w", encoding="utf-8") as f:
      json.dump(self.tasks, f, ensure_ascii=False, indent=2)
  ```
- `load`：
  ```python
  @classmethod
  def load(cls, path):
      with open(path, "r", encoding="utf-8") as f:
          tasks = json.load(f)
      todo = cls()
      todo.tasks = tasks
      return todo
  ```
  `cls()` 而不是 `TodoList()`——这样以后有人继承你的类，`load` 会返回子类实例。
- `pending`：`[t["title"] for t in self.tasks if not t["done"]]`。
- `done_count`：`sum(1 for t in self.tasks if t["done"])`。
- `remove(index)` 之后，**后面的下标全都往前挪了一位**——这就是为什么 `add`
  要返回下标，也是为什么连续 `remove` 容易出错。想想怎么处理更稳。

</details>

---

## 四、做完之后（真正的作业）

测试全绿只是底线。挑一个继续做，才算真的毕业：

1. **加命令行界面**：用 Day 22 的 `argparse` 做 `todo.py add "买牛奶"` /
   `todo.py list` / `todo.py done 2`，配 `if __name__ == "__main__": main()`。
2. **加截止日期**：任务多一个 `due` 字段（`"2026-12-01"`），
   `overdue()` 返回已经过期还没完成的任务。用 Day 20 的 `date`。
3. **加优先级**：`priority` 取 1–3，`pending()` 按优先级排序输出。
4. **加持久化测试**：把 `save` / `load` 拆成两个测试类，故意构造空清单、
   全完成的清单、含中文和引号的标题（`"他说\"好\""`），看会不会坏。
5. **重写一遍不看答案**。这一条最有价值。
