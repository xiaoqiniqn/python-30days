# Day 09 · 嵌套循环

**难度** ★★★☆☆ ｜ **阶段** 流程控制 ｜ **技能** 双重 `for` / 行列处理

---

## 一、概念：循环里面再套循环

```python
for i in range(1, 4):        # 外层：控制行
    for j in range(1, 4):    # 内层：控制列
        print(i, j)
```

输出 9 行。**外层跑一次，内层就跑满一整圈**：

```
1 1
1 2
1 3
2 1
2 2
2 3
3 1
3 2
3 3
```

想清楚"谁控制行、谁控制列"，嵌套循环就不难。总次数是 `外层次数 × 内层次数`。

### 拼字符串，而不是打印

打印只能看，拿不到结果。绝大多数时候你要**返回值**，所以先拼好再返回：

```python
def triangle(n):
    lines = []
    for i in range(1, n + 1):
        lines.append("*" * i)     # 内层不用 for，* 就够了
    return "\n".join(lines)
```

### 二维：列表套列表

```python
grid = []
for i in range(1, 3):
    row = []
    for j in range(1, 3):
        row.append(i * j)
    grid.append(row)
print(grid)      # [[1, 2], [2, 4]]
```

`row` 必须在**外层循环里面**新建。写在外面的话，所有行会共用同一个列表（这是新手最容易踩的坑）。

### 一个小优化：内层提前退出

判断质数时，只要找到一个因数就能收工：

```python
is_prime = True
for d in range(2, n):
    if n % d == 0:
        is_prime = False
        break              # 找到了，没必要再试
```

---

## 二、今天的任务

### 任务 1 · `triangle(n)`

返回 n 行的星号三角形，用 `\n` 连接，**末尾不带换行**。

```python
triangle(0)   # -> ""
triangle(3)   # -> "*\n**\n***"
```

### 任务 2 · `multiplication_grid(n)`

返回 n×n 的乘法表（二维列表），`grid[i][j]` 就是 `(i+1) * (j+1)`。

```python
multiplication_grid(2)   # -> [[1, 2], [2, 4]]
multiplication_grid(3)   # -> [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
```

### 任务 3 · `count_primes(n)`

返回 `1..n` 里质数的个数（1 不算质数）。

```python
count_primes(10)    # -> 4      2 3 5 7
count_primes(1)     # -> 0
count_primes(100)   # -> 25
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`n = 0` 时 `range(1, 1)` 为空，`"\n".join([])` 正好是 `""`，白送。
- 任务 2：注意 `row = []` 的位置。写成这样才对：
  ```python
  grid = []
  for i in range(1, n + 1):
      row = []
      for j in range(1, n + 1):
          row.append(i * j)
      grid.append(row)
  ```
- 任务 3：外层遍历候选 `c`，内层判断 `c` 是不是质数。
  `c < 2` 直接跳过；内层从 2 试到 `c-1`（或者 `int(c ** 0.5) + 1`）。
  用 `for ... else` 或者一个布尔变量都行，布尔变量更好懂。
- 测试里 `count_primes(100) == 25`，如果得到 24，检查 25 是不是被误判成质数了。

</details>
