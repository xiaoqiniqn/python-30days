# Day 13 · 推导式与排序

**难度** ★★★☆☆ ｜ **阶段** 数据与函数 ｜ **技能** 列表推导 / `sorted` / `key`

---

## 一、概念：一行写完"筛选 + 变换"

先看循环版：

```python
nums = [1, 2, 3, 4, 5, 6]
evens = []
for x in nums:
    if x % 2 == 0:
        evens.append(x)
```

再看推导式版：

```python
evens = [x for x in nums if x % 2 == 0]      # [2, 4, 6]
```

读法：**`[对每个 x 做什么 for x in 哪里 if 什么条件]`**，三个部分按这个顺序理解。
`if` 那部分可以不要，那就是纯变换：

```python
[x * 2 for x in nums]        # [2, 4, 6, 8, 10, 12]
```

嵌套推导式按**从左到右 = 从外到内**读：

```python
matrix = [[1, 2], [3, 4]]
[x for row in matrix for x in row]     # [1, 2, 3, 4]
```

后面那个 `for` 是内层循环。这个顺序跟写两层 for 一样：

```python
result = []
for row in matrix:
    for x in row:
        result.append(x)
```

### 排序：sorted 和 key

```python
words = ["bb", "a", "ccc"]
sorted(words)                  # ['a', 'bb', 'ccc']   默认按字典序
sorted(words, key=len)         # ['a', 'bb', 'ccc']   按长度
sorted(words, key=len, reverse=True)   # ['ccc', 'bb', 'a']
```

`key` 接收一个函数，**排序时比较的是这个函数的返回值**，不是元素本身。
最常见的几个：`len`、`str.lower`、`lambda x: x[1]`（取第二个元素）。

```python
people = [("Ada", 36), ("Alan", 41), ("Grace", 45)]
sorted(people, key=lambda p: p[1])    # 按年龄
```

`sorted()` 返回**新列表**，`list.sort()` 就地改。而且 Python 的排序是**稳定**的：
key 相同的元素，保持原来的先后顺序。

---

## 二、今天的任务

### 任务 1 · `evens(xs)`

用**推导式**返回所有偶数（保持原顺序）。

```python
evens([1, 2, 3, 4])   # -> [2, 4]
evens([])             # -> []
```

### 任务 2 · `sort_by_len(words)`

按单词长度从短到长排序；长度相同的，保持原来的先后顺序。

```python
sort_by_len(["bb", "a", "ccc"])   # -> ["a", "bb", "ccc"]
sort_by_len(["ab", "a", "cd"])    # -> ["a", "ab", "cd"]
```

### 任务 3 · `flatten(nested)`

把二维列表摊平成一维。用推导式写。

```python
flatten([[1, 2], [3], [], [4, 5]])   # -> [1, 2, 3, 4, 5]
flatten([])                          # -> []
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`[x for x in xs if x % 2 == 0]`。
- 任务 2：`sorted(words, key=len)`。**别加 reverse**，也别自己写比较逻辑，
  内置排序本来就是稳定的，同长度的自动保持原顺序。
- 任务 3：`[x for row in nested for x in row]`。
  两个 for 的顺序别写反了：先外层 `row`，再内层 `x`。
- 测试会检查"返回的是新列表"：推导式天生返回新对象，不用担心。

</details>
