# Day 16 · 集合与元组

**难度** ★★★☆☆ ｜ **阶段** 数据与函数 ｜ **技能** `set` / 去重 / 交集 / 元组解包

---

## 一、概念：集合 set 是一袋"不重复"的东西

```python
s = {1, 2, 2, 3}
print(s)          # {1, 2, 3}   重复的自动消失
2 in s            # True       判断是否存在，比列表快得多
len(s)            # 3
```

### 集合运算

```python
a = {1, 2, 3}
b = {2, 3, 4}
a & b    # {2, 3}      交集（也可以用 a.intersection(b)）
a | b    # {1, 2, 3, 4} 并集
a - b    # {1}          差集：在 a 不在 b
a ^ b    # {1, 4}       对称差：只在其中一个里
```

**集合是无序的**，所以 `print` 出来的顺序不保证。要输出有序结果，就 `sorted(...)`。

### 去重的两种写法

```python
xs = [3, 1, 3, 2]

list(set(xs))                       # [1, 2, 3]    快，但顺序乱了
list(dict.fromkeys(xs))             # [3, 1, 2]    保序（Day 12 手写过循环版）
```

### 什么时候用它

判断"有没有重复 / 是不是第一次见"。用 `x in set` 是 O(1)，
用 `x in list` 是 O(n)——数据一多就差出几十倍。

```python
seen = set()
for x in xs:
    if x in seen:
        ...
    seen.add(x)
```

## 二、元组：不能改的小列表

```python
point = (3, 5)
x, y = point          # 解包
x, y = y, x           # 交换
point[0]              # 3，能读
point[0] = 9          # TypeError，不能改
```

元组能当字典的键（列表不行），也常用来一次返回多个值：`return min_, max_`。

---

## 三、今天的任务

### 任务 1 · `common(a, b)`

返回两个列表的共同元素，**去重并升序排列**。

```python
common([1, 2, 3], [2, 3, 4])   # -> [2, 3]
common([1, 1], [1, 1])         # -> [1]
common([], [1])                # -> []
```

### 任务 2 · `unique_in_order(xs)`

去重，保持首次出现的顺序。**这次要求用 `set` 加速**（判断用集合，结果用列表）。

```python
unique_in_order([1, 2, 1, 3])   # -> [1, 2, 3]
unique_in_order([])             # -> []
```

### 任务 3 · `count_pairs(xs, target)`

数一数有多少对 `(i < j)` 满足 `xs[i] + xs[j] == target`。

```python
count_pairs([1, 2, 3, 4, 5], 5)   # -> 2      (1,4) 和 (2,3)
count_pairs([1, 1, 1], 2)         # -> 3
count_pairs([], 5)                # -> 0
```

---

## 四、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`sorted(set(a) & set(b))`。要 `list` 就再包一层：`sorted(...)` 返回的就是列表。
- 任务 2：
  ```python
  seen = set()
  result = []
  for x in xs:
      if x not in seen:
          seen.add(x)
          result.append(x)
  return result
  ```
- 任务 3：两层循环，外层 `i`，内层 `j` 从 `i+1` 开始。
  ```python
  count = 0
  for i in range(len(xs)):
      for j in range(i + 1, len(xs)):
          if xs[i] + xs[j] == target:
              count += 1
  ```
  `range(i + 1, ...)` 保证 j 一定在 i 后面，不会重复数同一对。

</details>
