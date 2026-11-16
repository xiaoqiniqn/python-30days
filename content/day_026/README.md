# Day 26 · 魔法方法

**难度** ★★★★★ ｜ **阶段** 面向对象 ｜ **技能** `__init__` / `__str__` / `__eq__` / 运算符重载

---

## 一、概念：让对象能用 `+`、`==`、`len()`

你写 `a + b` 时，Python 实际在找 `a.__add__(b)`。
你写 `a == b` 时，找的是 `a.__eq__(b)`。
你写 `len(a)` 时，找的是 `a.__len__()`。

这一类"双下划线包起来的方法"叫**魔法方法**（dunder method）。自己实现它们，
你的对象就能像内置类型一样用。

```python
class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __eq__(self, other):
        return self.x == other.x and self.y == other.y
```

```python
Vector(1, 2) + Vector(3, 4)   # Vector(4, 6)
Vector(1, 2) == Vector(1, 2)  # True
Vector(1, 2)                  # 打印出来是 Vector(1, 2)，不是 <object at 0x...>
```

### `__str__` 和 `__repr__` 有啥区别

- `__repr__`：给**开发者**看，调试用。目标是"能一眼看出这是什么"。
  在交互式环境里直接打变量名，用的就是它。
- `__str__`：给**用户**看，`print()` 用的就是它。
- 只写一个的话，**写 `__repr__`**（`print` 找不到 `__str__` 时会退回用 `__repr__`）。

**不写 `__repr__` 的后果**：`print(v)` 输出 `<__main__.Vector object at 0x7f...>`，
调试时你会抓狂。

### `__eq__` 的坑

一旦你定义了 `__eq__`，对象就**变得不可哈希**了（不能当字典的键、不能放 set）。
需要的话得再补一个 `__hash__`。今天先不管，知道有这回事就行。

### 常用魔法方法速查

| 你写的代码 | 实际调用 | 说明 |
|-----------|---------|------|
| `a + b` | `a.__add__(b)` | 加 |
| `a - b` | `a.__sub__(b)` | 减 |
| `a == b` | `a.__eq__(b)` | 相等 |
| `len(a)` | `a.__len__()` | 长度 |
| `x in a` | `a.__contains__(x)` | 成员判断 |
| `print(a)` | `a.__str__()` | 给用户看 |
| `repr(a)` | `a.__repr__()` | 给开发看 |
| `a[0]` | `a.__getitem__(0)` | 下标 |

---

## 二、今天的任务

### 任务 1 · `Vector`

二维向量，要实现：`__init__(x, y)`、`__add__`、`__sub__`、`__eq__`、`__repr__`。

```python
Vector(1, 2) + Vector(3, 4)   # -> Vector(4, 6)
Vector(5, 5) - Vector(1, 2)   # -> Vector(4, 3)
Vector(1, 2) == Vector(1, 2)  # -> True
Vector(1, 2) == Vector(2, 1)  # -> False
repr(Vector(1, 2))            # -> "Vector(1, 2)"
```

`__add__` / `__sub__` 必须返回**新的 Vector**，不能改原来的。

### 任务 2 · `Bag`

一个"袋子"，要做：`__len__`、`__contains__`、`__add__`。

```python
bag = Bag([1, 2, 3])
len(bag)          # -> 3
2 in bag          # -> True
9 in bag          # -> False
len(Bag([1]) + Bag([2, 3]))   # -> 3
```

`Bag + Bag` 要返回**新的 Bag**，原来的两个不变。

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  def __add__(self, other):
      return Vector(self.x + other.x, self.y + other.y)

  def __sub__(self, other):
      return Vector(self.x - other.x, self.y - other.y)

  def __eq__(self, other):
      return self.x == other.x and self.y == other.y

  def __repr__(self):
      return f"Vector({self.x}, {self.y})"
  ```
  注意 `__repr__` 里 `Vector(` 后面**有一个空格**，测试按这个字符串比。
- 任务 2：
  ```python
  class Bag:
      def __init__(self, items):
          self.items = list(items)

      def __len__(self):
          return len(self.items)

      def __contains__(self, x):
          return x in self.items

      def __add__(self, other):
          return Bag(self.items + other.items)
  ```
  `list(items)` 是为了复制一份，避免外面改了列表袋子也跟着变。
- 如果 `Vector(...) + Vector(...)` 报 `TypeError: unsupported operand type(s)`，
  说明 `__add__` 写成了 `__radd__` 或者名字拼错。

</details>
