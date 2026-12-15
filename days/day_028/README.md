# Day 28 · dataclass 与类型注解

**难度** ★★★★★ ｜ **阶段** 面向对象 ｜ **技能** `@dataclass` / 类型注解

---

## 一、概念：只存数据的类，别手写一堆样板代码

一个"任务"类，手写是这样：

```python
class Task:
    def __init__(self, title, done=False):
        self.title = title
        self.done = done

    def __repr__(self):
        return f"Task(title={self.title!r}, done={self.done!r})"

    def __eq__(self, other):
        return (self.title, self.done) == (other.title, other.done)
```

用 `dataclass` 一行搞定，而且自动生成 `__init__`、`__repr__`、`__eq__`：

```python
from dataclasses import dataclass

@dataclass
class Task:
    title: str
    done: bool = False
```

```python
Task("写作业")                  # Task(title='写作业', done=False)
Task("写作业") == Task("写作业") # True（自动按字段比较）
```

**注意：`@dataclass` 只是省代码，不是新类型**。它该有的 `self.title` 一样有。
带默认值的字段必须放在后面，否则报 `TypeError: non-default argument follows default argument`。
（真要前面也有默认值，用 `field(default_factory=...)`。）

### 类型注解：写给人看，也给编辑器看

```python
def greet(name: str, times: int = 1) -> str:
    return f"Hi {name}" * times
```

`str`、`int`、`-> str` 就是类型注解。**Python 运行时不会检查它们**，
传错类型照样跑——但你的编辑器（VS Code / PyCharm）会立刻标红，
别人读代码也能秒懂参数该给什么。

```python
xs: list[int] = [1, 2, 3]
scores: dict[str, float] = {}
maybe: int | None = None        # 可能没有值
```

`Task | None` 表示"要么是 Task，要么是 None"——这比注释可靠多了。

### 什么时候该用 dataclass

数据为主、行为很少的类：配置项、记录、DTO、解析出来的结果。
一旦你发现自己在写第 4 个 `__init__` 里全是 `self.x = x`，就该上 dataclass 了。

---

## 二、今天的任务

### 任务 1 · `Task`（用 `@dataclass`）

字段：`title: str`、`done: bool = False`。另外两个方法：

- `complete()`：把 `done` 设为 `True`（无返回值）
- `label()`：返回 `"[x] 标题"`（已完成）或 `"[ ] 标题"`

```python
t = Task("写作业")
t.label()        # -> "[ ] 写作业"
t.complete()
t.label()        # -> "[x] 写作业"
t.done           # -> True
```

### 任务 2 · `progress(tasks)`

已完成百分比，**保留 1 位小数**；列表为空返回 `0.0`。

```python
progress([Task("a", True), Task("b")])   # -> 50.0
progress([Task("a", True)])              # -> 100.0
progress([])                             # -> 0.0
```

### 任务 3 · `pending(tasks)`

返回所有**未完成**任务的标题组成的列表，保持原顺序。

```python
pending([Task("a", True), Task("b"), Task("c")])   # -> ["b", "c"]
pending([])                                       # -> []
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  from dataclasses import dataclass

  @dataclass
  class Task:
      title: str
      done: bool = False

      def complete(self):
          self.done = True

      def label(self):
          mark = "x" if self.done else " "
          return f"[{mark}] {self.title}"
  ```
- 任务 2：
  ```python
  if not tasks:
      return 0.0
  done = sum(1 for t in tasks if t.done)
  return round(done / len(tasks) * 100, 1)
  ```
  `sum(1 for ...)` 是"数一数有几个满足条件"的常用写法。
- 任务 3：`return [t.title for t in tasks if not t.done]`。
- 报错 `TypeError: non-default argument 'done' follows default argument`？
  说明你把带默认值的字段写在了前面。

</details>
