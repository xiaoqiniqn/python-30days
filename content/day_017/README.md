# Day 17 · 函数与参数

**难度** ★★★★☆ ｜ **阶段** 数据与函数 ｜ **技能** `def` / 默认参数 / `*args` / 闭包

---

## 一、概念：函数是"打包好的动作"

```python
def area(width, height=1):
    """算面积，height 默认 1。"""
    return width * height

area(3, 4)        # 12
area(3)           # 3      用了默认值
```

- `return` 一执行，函数立刻结束；没写 `return` 就返回 `None`。
- 参数名是**局部变量**，出了函数就没了。

### 默认参数有个陷阱

```python
def add_item(item, bucket=[]):     # 错！
    bucket.append(item)
    return bucket

add_item(1)    # [1]
add_item(2)    # [1, 2]  ← 不是 [2]
```

默认值**只在定义时求值一次**，所有调用共用同一个列表。
正确写法是默认给 `None`：

```python
def add_item(item, bucket=None):
    if bucket is None:
        bucket = []
```

### *args：想接几个都行

```python
def total(*nums):
    print(nums)        # (1, 2, 3)  是个元组
    return sum(nums)

total(1, 2, 3)         # 6
total()               # 0
```

`*nums` 把多余的位置参数打包成元组。`**kwargs` 则是打包成字典。

### 函数也是值

函数可以当参数传，也可以当返回值——这是今天第三个任务的要点：

```python
def make_adder(n):
    def add(x):
        return x + n          # add 记住了 n
    return add

add5 = make_adder(5)
add5(3)                       # 8
```

`add` 用到了外层的 `n`，`make_adder` 返回后这个 `n` 依然跟着它——这叫**闭包**。

---

## 二、今天的任务

### 任务 1 · `apply_all(f, xs)`

把函数 `f` 依次作用到 `xs` 的每个元素上，返回结果列表。

```python
apply_all(lambda x: x * 2, [1, 2, 3])   # -> [2, 4, 6]
apply_all(str, [1, 2])                  # -> ["1", "2"]
apply_all(len, [])                      # -> []
```

### 任务 2 · `stats(*nums)`

接受任意多个数字，返回 `{"count": 个数, "min": 最小, "max": 最大, "avg": 平均}`。
`avg` 保留 2 位小数。**一个数字都没传时返回 `{"count": 0}`。**

```python
stats(1, 2, 3)   # -> {"count": 3, "min": 1, "max": 3, "avg": 2.0}
stats(5)         # -> {"count": 1, "min": 5, "max": 5, "avg": 5.0}
stats()          # -> {"count": 0}
```

### 任务 3 · `make_multiplier(n)`

返回一个函数，这个函数接一个数 `x`，返回 `x * n`。

```python
triple = make_multiplier(3)
triple(4)              # -> 12
make_multiplier(2)(0)  # -> 0
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`return [f(x) for x in xs]`。`f` 就是普通的变量名，直接调用 `f(x)`。
- 任务 2：
  ```python
  if not nums:
      return {"count": 0}
  return {
      "count": len(nums),
      "min": min(nums),
      "max": max(nums),
      "avg": round(sum(nums) / len(nums), 2),
  }
  ```
  `nums` 是元组，`min` / `max` / `sum` / `len` 都能直接用。
  先挡空元组，否则 `len(nums)` 是 0，除零会炸。
- 任务 3：
  ```python
  def make_multiplier(n):
      def multiplier(x):
          return x * n
      return multiplier
  ```
  注意返回的是 `multiplier` 这个名字（函数本身），**不是** `multiplier(x)`（调用结果）。

</details>
