# Day 11 · 列表基础

**难度** ★★☆☆☆ ｜ **阶段** 流程控制 ｜ **技能** 索引 / 切片 / `append` / 查找

---

## 一、概念：列表是有序的一串东西

```python
nums = [10, 20, 30, 40, 50]
nums[0]      # 10      下标从 0 开始
nums[-1]     # 50      负数从右边数
nums[1:3]    # [20, 30]  切片：含头不含尾
nums[::-1]   # [50, 40, 30, 20, 10]  反转
len(nums)    # 5
```

切片永远安全：`nums[100:200]` 返回 `[]`，不报错。
但**下标越界会报错**：`nums[100]` → `IndexError`。

### 增删改查

```python
xs = [1, 2, 3]
xs.append(4)         # [1, 2, 3, 4]       加一个到末尾
xs.extend([5, 6])    # [1, 2, 3, 4, 5, 6] 把另一个列表的元素接上
xs.insert(0, 0)      # [0, 1, 2, ...]     插到指定位置
xs.remove(3)         # 删掉第一个值为 3 的元素
last = xs.pop()      # 弹出末尾，返回它
xs[0] = 99           # 改
3 in xs              # 判断有没有
```

### 求最大/最小/求和/排序

```python
max(xs), min(xs), sum(xs), len(xs)
sorted(xs)           # 返回新列表，原列表不动
xs.sort()            # 就地排序，返回 None
```

`xs.sort()` 的返回值是 `None`——写 `xs = xs.sort()` 会把列表变成 `None`，这是经典事故。

### 复制列表的坑

```python
a = [1, 2, 3]
b = a            # b 和 a 指向同一个列表！
b.append(4)
print(a)         # [1, 2, 3, 4]  ← a 也变了

c = a[:]         # 这样才是真正的复制
```

---

## 二、今天的任务

### 任务 1 · `second_largest(xs)`

返回**第二大的不同值**。少于两个不同值时返回 `None`。

```python
second_largest([3, 1, 4, 1, 5])   # -> 4
second_largest([5, 5])            # -> None   只有一个不同值
second_largest([1, 2])            # -> 1
```

### 任务 2 · `rotate(xs, k)`

把列表**向右**循环移动 `k` 位，返回新列表。`k` 可以是 0 或大于长度。

```python
rotate([1, 2, 3, 4, 5], 2)   # -> [4, 5, 1, 2, 3]
rotate([1, 2, 3], 0)         # -> [1, 2, 3]
rotate([1, 2], 5)            # -> [2, 1]    5 % 2 == 1
rotate([], 3)                # -> []
```

### 任务 3 · `sum_positive(xs)`

只把正数加起来，负数和小数点后的零不管，空列表返回 `0`。

```python
sum_positive([1, -2, 3])    # -> 4
sum_positive([])            # -> 0
sum_positive([-1, -2])      # -> 0
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：去重（`set(xs)` 或者循环判重），排序，取倒数第二个。
  ```python
  uniq = sorted(set(xs))
  if len(uniq) < 2:
      return None
  return uniq[-2]
  ```
- 任务 2：先 `k = k % len(xs)` 归一化（空列表要提前 return，否则除零）。
  然后 `return xs[-k:] + xs[:-k]`——但 `k == 0` 时 `xs[-0:]` 是整个列表，
  会变成 `xs + xs`，所以 `k == 0` 要单独返回 `xs[:]`。
- 任务 3：`total = 0`，循环里 `if x > 0: total += x`。
  也可以用 `sum(x for x in xs if x > 0)`，Day 21 会讲。

</details>
