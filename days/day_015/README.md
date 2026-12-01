# Day 15 · 字典进阶

**难度** ★★★☆☆ ｜ **阶段** 数据与函数 ｜ **技能** 嵌套字典 / 分组 / 排序取前 N

---

## 一、概念：字典里套列表、套字典

真实数据几乎都是嵌套的。比如一个购物车：

```python
cart = [
    {"name": "键盘", "price": 299.0, "qty": 1},
    {"name": "鼠标", "price": 89.5, "qty": 2},
]

total = 0
for item in cart:
    total += item["price"] * item["qty"]
print(round(total, 2))     # 478.0
```

`item` 是字典，所以用 `item["price"]` 取字段。
**字典列表**（list of dict）是最常见的数据形状，后面读到 JSON 文件就是它。

### 分组：从"一堆"变成"几堆"

```python
words = ["cat", "hippo", "dog"]
groups = {}
for w in words:
    groups.setdefault(len(w), []).append(w)
# {3: ['cat', 'dog'], 5: ['hippo']}
```

`setdefault(key, 默认值)` 的意思是：**键不存在就设成默认值，然后把值取出来**。
它把"判断 + 创建空列表 + append"三步合成一句，是分组的标准写法。

等价的笨写法（好懂，建议先写这个）：

```python
if len(w) not in groups:
    groups[len(w)] = []
groups[len(w)].append(w)
```

### 按值排序

```python
scores = {"ada": 88, "alan": 95, "grace": 91}
sorted(scores.items(), key=lambda kv: kv[1], reverse=True)
# [('alan', 95), ('grace', 91), ('ada', 88)]
```

`scores.items()` 给出 `(键, 值)` 的列表，`kv[1]` 就是值。
想取前 N 名：`[:n]`。想多条排序规则：`key=lambda kv: (-kv[1], kv[0])`
——**分数高的在前，同分按名字字母序**，负号是用来"反向"的。

---

## 二、今天的任务

### 任务 1 · `group_by_length(words)`

按单词长度分组，键是长度（整数），值是单词列表，保持原顺序。

```python
group_by_length(["cat", "hippo", "dog"])   # -> {3: ["cat", "dog"], 5: ["hippo"]}
group_by_length([])                        # -> {}
```

### 任务 2 · `total_price(cart)`

算购物车总价：每项 `price * qty` 累加，结果 `round(..., 2)`。

```python
cart = [{"price": 2.0, "qty": 3}, {"price": 1.5, "qty": 2}]
total_price(cart)     # -> 9.0
total_price([])       # -> 0
```

### 任务 3 · `top_n(scores, n)`

返回分数最高的前 n 个**键**（列表）。分数相同时按键的字母序排；n 超过总数就全返回。

```python
top_n({"a": 3, "b": 5, "c": 1}, 2)   # -> ["b", "a"]
top_n({"a": 1, "b": 1}, 1)           # -> ["a"]
top_n({"a": 1}, 5)                   # -> ["a"]
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`groups.setdefault(len(w), []).append(w)`。
  注意键是 `len(w)`（整数），不是字符串 `"3"`。
- 任务 2：
  ```python
  total = 0
  for item in cart:
      total += item["price"] * item["qty"]
  return round(total, 2)
  ```
  空列表时循环不跑，返回 `round(0, 2)` 就是 `0`。
- 任务 3：
  ```python
  items = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
  return [k for k, _ in items[:n]]
  ```
  `-kv[1]` 让分数从大到小，`kv[0]` 让同分的按名字从小到大。
  如果只写 `reverse=True`，同分时的顺序就反了，测试会抓到。
- `round(0.1 * 3, 2)` 是 `0.3`，测试里专门有这一条，验证你真的 round 了。

</details>
