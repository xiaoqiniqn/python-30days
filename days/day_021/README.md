# Day 21 · 生成器

**难度** ★★★★☆ ｜ 阶段 工程 ｜ 技能 `yield` / 惰性计算 / `itertools.islice`

---

## 一、概念：算一个给一个

先看列表版：`[i * i for i in range(1, n + 1)]` —— 它会**立刻**把 n 个数全算出来放进内存。
如果 n 是一亿，内存就没了。

生成器改一个关键字：

```python
def squares(n):
    for i in range(1, n + 1):
        yield i * i          # 注意是 yield，不是 return
```

调用 `squares(3)` **什么都不会发生**，只是得到一个生成器对象。
每次 `next()` 才往前走一步、给一个值：

```python
g = squares(3)
next(g)      # 1
next(g)      # 4
next(g)      # 9
next(g)      # StopIteration
```

`for` 循环会自动调用 `next()` 并在 `StopIteration` 时停下，所以平时你感觉不到：

```python
for v in squares(3):
    print(v)        # 1 4 9
list(squares(3))    # [1, 4, 9]
```

### 三条必须记住的规则

1. **生成器只能遍历一次**。第二次 `for` 什么都不会输出——它已经用完了。
   需要反复用就先 `list()` 存下来。
2. `return` 在生成器里表示"结束"，不再产出值。想给"结果"用 `yield`。
3. 生成器不占内存，因为它**不保存已经算过的值**，只保存"算到哪了"。

### 无限生成器也能用

```python
def naturals():
    i = 0
    while True:
        yield i
        i += 1

naturals()                  # 无限，但没卡死
```

配合"只要前 k 个"就很有用：

```python
from itertools import islice
list(islice(naturals(), 5))    # [0, 1, 2, 3, 4]
```

### 生成器表达式

把列表推导式的方括号换成圆括号，就成了生成器：

```python
total = sum(x * x for x in range(10))    # 不建中间列表
```

---

## 二、今天的任务

### 任务 1 · `squares(n)`

生成器，依次产出 `1², 2², ..., n²`。`n = 0` 时什么都不产出。

```python
list(squares(3))   # -> [1, 4, 9]
list(squares(0))   # -> []
```

### 任务 2 · `take(iterable, k)`

从任意可迭代对象里取前 `k` 个，返回列表。不够 k 个就有多少给多少。

```python
take(squares(100), 3)   # -> [1, 4, 9]
take([1, 2], 5)         # -> [1, 2]
take([], 3)             # -> []
```

### 任务 3 · `running_total(xs)`

生成器，产出前缀和：第 i 个值是前 i 个元素之和。

```python
list(running_total([1, 2, 3]))   # -> [1, 3, 6]
list(running_total([5]))         # -> [5]
list(running_total([]))          # -> []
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
  def squares(n):
      for i in range(1, n + 1):
          yield i * i
  ```
  写成 `return [i * i for i in ...]` 就变成普通函数了，测试会检查它是不是生成器。
- 任务 2：
  ```python
  result = []
  for i, item in enumerate(iterable):
      if i >= k:
          break
      result.append(item)
  return result
  ```
  也可以用 `itertools.islice(iterable, k)`，一行 `return list(islice(iterable, k))`。
  注意别对无限生成器用 `for x in iterable` 全遍历，那样永远停不下来——`break` 必须在里面。
- 任务 3：
  ```python
  total = 0
  for x in xs:
      total += x
      yield total
  ```
  `yield` 要写在累加**之后**，否则第一个值会是 0。

</details>
