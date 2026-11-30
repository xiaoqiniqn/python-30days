# Day 14 · 字典基础

**难度** ★★★☆☆ ｜ **阶段** 数据与函数 ｜ **技能** `dict` / `get` / `items` / 计数

---

## 一、概念：字典是"用名字查东西"

列表用 `0, 1, 2` 查，字典用**你给的键**查：

```python
scores = {"ada": 100, "alan": 92}
scores["ada"]          # 100
scores["grace"] = 88   # 加一个
del scores["alan"]     # 删一个
"ada" in scores        # True
len(scores)            # 2
```

**键必须是不可变的**：字符串、数字、元组都行，列表不行（`TypeError: unhashable type`）。

### 最关键的坑：查不存在的键会报错

```python
scores["nobody"]            # KeyError!
scores.get("nobody")        # None，不报错
scores.get("nobody", 0)     # 0，自己给默认值
```

所以**读的时候优先用 `get`**，写的时候才用 `[]`。

### 遍历

```python
for key in scores:                  # 只拿键
for value in scores.values():       # 只拿值
for key, value in scores.items():   # 键值一起拿 ← 最常用
```

### 计数模式（背下来）

```python
counts = {}
for word in words:
    counts[word] = counts.get(word, 0) + 1
```

`get(word, 0)` 的意思是"有就取出来，没有就当 0"，然后加一存回去。
这一行是无数统计功能的原型：词频、投票、访问计数。

Python 3.7 之后字典**保留插入顺序**，但你仍然不该依赖它来表示"第几个"——
那是列表的活。

---

## 二、今天的任务

### 任务 1 · `word_count(text)`

统计每个单词出现几次。**统一转小写**，按空白切分。

```python
word_count("a b a")          # -> {"a": 2, "b": 1}
word_count("Hello hello")    # -> {"hello": 2}
word_count("")               # -> {}
```

### 任务 2 · `invert(d)`

把 `{键: 值}` 反过来变成 `{值: 键}`。测试里的值都不重复。

```python
invert({"a": 1, "b": 2})   # -> {1: "a", 2: "b"}
invert({})                 # -> {}
```

### 任务 3 · `get_or(d, key, default)`

自己实现 `dict.get`：键存在返回值，不存在返回 `default`。**不许直接调用 `d.get`。**

```python
get_or({"a": 1}, "a", 0)   # -> 1
get_or({"a": 1}, "b", 0)   # -> 0
get_or({}, "x", None)      # -> None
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
  counts = {}
  for word in text.lower().split():
      counts[word] = counts.get(word, 0) + 1
  return counts
  ```
  注意是 `text.lower().split()`，先转小写再切。
- 任务 2：`{value: key for key, value in d.items()}`。
  这是**字典推导式**，和列表推导式一个道理，只是换成 `{}` 和 `k: v`。
- 任务 3：`if key in d: return d[key]` 然后 `return default`。
  用 `in` 判断而不是 try/except，今天先用这种直白写法。
- 任务 1 如果结果里出现 `"hello,"` 这种带标点的键，说明你没处理标点——
  今天的测试数据没有标点，后面 Day 24 会处理。

</details>
