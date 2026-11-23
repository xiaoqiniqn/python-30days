# Day 07 · for 与 range

**难度** ★★☆☆☆ ｜ **阶段** 流程控制 ｜ **技能** `for` / `range` / 累加器

---

## 一、概念：把重复交给循环

```python
for i in range(5):
    print(i)      # 0 1 2 3 4
```

`range` 有三种用法，**结尾的那个数取不到**：

```python
range(5)          # 0,1,2,3,4
range(2, 5)       # 2,3,4
range(1, 10, 2)   # 1,3,5,7,9    步长为 2
range(5, 0, -1)   # 5,4,3,2,1    倒着数
```

### 累加器：循环最常用的形态

"从零开始，一边循环一边往一个变量里放东西"——这个套路你会用一辈子：

```python
total = 0                 # 1. 准备一个空容器
for i in range(1, 6):
    total = total + i     # 2. 每轮更新它（可以简写 total += i）
print(total)              # 15
```

注意第 1 步：**累加器必须在循环外面初始化**。写进循环里，每轮都会清零。

### 收集结果：往列表里塞

```python
squares = []
for i in range(1, 4):
    squares.append(i * i)
print(squares)            # [1, 4, 9]
```

### 顺便认识两个好用的内置函数

```python
sum(range(1, 6))          # 15
sum(i * i for i in range(1, 4))   # 14
```

今天先手写循环，明天再用这些捷径。

---

## 二、今天的任务

### 任务 1 · `sum_to(n)`

返回 `1 + 2 + ... + n`。`n` 小于 1 时返回 `0`。

```python
sum_to(5)    # -> 15
sum_to(1)    # -> 1
sum_to(0)    # -> 0
```

### 任务 2 · `factorial(n)`

返回 `n!`（阶乘）。规定 `0! = 1`。

```python
factorial(0)   # -> 1
factorial(5)   # -> 120
factorial(10)  # -> 3628800
```

### 任务 3 · `times_table(n)`

返回**列表**，里面是 `n` 行乘法口诀，第 i 行（i 从 1 数到 n）形如 `"3 x 2 = 6"`。

```python
times_table(3)
# -> ["3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9"]
```

注意返回的是 **list of str**，不是一整个大字符串。

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`total = 0` 在循环外，`for i in range(1, n + 1)`。
  `n <= 0` 时 `range(1, 1)` 是空的，循环一次都不跑，`total` 自然还是 0——
  所以边界情况不用单独写 if。
- 任务 2：`result = 1`（**不是 0**，乘法的"空值"是 1），然后 `result *= i`。
  `range(1, n + 1)` 在 `n = 0` 时为空，返回 1，正好符合 `0! = 1`。
- 任务 3：
  ```python
  rows = []
  for i in range(1, n + 1):
      rows.append(f"{n} x {i} = {n * i}")
  return rows
  ```
- 报错 `TypeError: can only concatenate str` 说明你把数字和字符串用 `+` 拼了，换成 f-string。

</details>
