# Day 12 · 阶段复习（7–11 天）

**难度** ★★★☆☆ ｜ **阶段** 流程控制 ｜ **技能** 综合运用

循环 + 字符串 + 列表，三样混一起。今天的题比前几天的都更像"真活"。

---

## 一、速查卡

```python
# 遍历时记住上一个值（RLE 要用）
prev = None
for ch in text:
    if ch == prev:
        ...

# 计数
counts = {}
counts[k] = counts.get(k, 0) + 1     # Day 14 会正式讲

# 字符串 ↔ 列表
list("abc")            # ['a', 'b', 'c']
"".join(["a", "b"])    # 'ab'
sorted("hello")        # ['e', 'h', 'l', 'l', 'o']

# 保序去重（不用 set）
result = []
for x in xs:
    if x not in result:
        result.append(x)
```

## 二、今天的任务

### 任务 1 · `run_length_encode(s)`

游程编码：把连续重复的字符压成"字符 + 次数"。**次数为 1 也要写出来。**

```python
run_length_encode("aabbbbcc")   # -> "a2b4c2"
run_length_encode("abc")        # -> "a1b1c1"
run_length_encode("aaa")        # -> "a3"
run_length_encode("")           # -> ""
```

### 任务 2 · `is_anagram(a, b)`

判断两个词是不是字母异位词（用同样的字母，顺序不同）。**忽略大小写和空格。**

```python
is_anagram("listen", "silent")        # -> True
is_anagram("Dormitory", "dirty room") # -> True
is_anagram("ab", "abc")               # -> False
```

### 任务 3 · `dedupe_keep_order(xs)`

去重，但**保持第一次出现的顺序**。不能用 `set(xs)` 直接转（那样顺序会丢）。

```python
dedupe_keep_order([1, 2, 1, 3, 2])   # -> [1, 2, 3]
dedupe_keep_order([])                # -> []
dedupe_keep_order(["a", "A"])        # -> ["a", "A"]  区分大小写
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
  if not s:
      return ""
  result = ""
  prev = s[0]
  count = 1
  for ch in s[1:]:
      if ch == prev:
          count += 1
      else:
          result += f"{prev}{count}"
          prev, count = ch, 1
  return result + f"{prev}{count}"     # 最后一组别忘了收尾
  ```
  最容易漏的就是最后一组——循环结束时它还没被写进 result。
- 任务 2：清洗成小写无空格，然后比较 `sorted(a) == sorted(b)`。
  长度不同可以提前返回 False。
- 任务 3：`if x not in result: result.append(x)`。
  `in` 在列表里是逐个比较，慢但正确；等 Day 16 学了 `set` 再优化。
- 三题都不需要两层循环，一层就够。如果需要两层，说明思路绕远了。

</details>
