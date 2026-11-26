# Day 10 · 字符串方法

**难度** ★★☆☆☆ ｜ **阶段** 流程控制 ｜ **技能** `strip` / `split` / `join` / `replace`

---

## 一、概念：字符串自带一堆工具

```python
s = "  Hello World  "
s.strip()              # 'Hello World'      去两端空白
s.lower()              # '  hello world  '
s.upper()              # '  HELLO WORLD  '
s.replace("o", "0")    # '  Hell0 W0rld  '
s.count("l")           # 3
s.startswith("  He")   # True
"ell" in s             # True
```

**关键：字符串不可变。** 所有方法都返回**新字符串**，原字符串一动不动：

```python
s = "abc"
s.upper()        # 返回 'ABC'，但没人接住，白算
print(s)         # 还是 abc
s = s.upper()    # 这样才算改掉
```

### split 和 join 是一对

`split` 把字符串切成列表，`join` 把列表拼回字符串：

```python
"a,b,c".split(",")          # ['a', 'b', 'c']
"a b  c".split()            # ['a', 'b', 'c']   不带参数 = 按任意空白切，且丢弃空串
"-".join(["2026", "11", "17"])   # '2026-11-17'
```

`" ".join(xs)` 里 `join` 是**字符串的方法**，不是列表的——顺序别搞反。

### 清洗脏文本的标准三步

```python
text = "  Hello   World  "
" ".join(text.split())      # 'Hello World'   干掉多余空格
text.strip().lower()        # 'hello   world'
```

`split()` 不带参数时会把连续空格、制表符、换行都当一个分隔符，所以
`" ".join(text.split())` 就是"压缩空白"的万能写法。

---

## 二、今天的任务

### 任务 1 · `normalize(s)`

清洗文本：去掉两端空白，全部转小写，**多个连续空白压成一个空格**。

```python
normalize("  Hello   World  ")   # -> "hello world"
normalize("A\tB\n C")            # -> "a b c"
normalize("")                    # -> ""
```

### 任务 2 · `count_words(text)`

返回单词个数。空白分隔，空串算 0 个。

```python
count_words("one two three")   # -> 3
count_words("   ")             # -> 0
count_words("Hello,   world!") # -> 2
```

### 任务 3 · `initials(full_name)`

取每个单词的首字母，大写，用 `.` 连起来，**最后也要有一个点**。

```python
initials("Ada Lovelace")            # -> "A.L."
initials("Grace Brewster Hopper")   # -> "G.B.H."
initials("ada")                     # -> "A."
initials("")                        # -> ""
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：一句话 `return " ".join(s.split()).lower()`。
  先 `split()` 再 `join` 就能压掉多余空白，顺序反过来就不行。
- 任务 2：`len(text.split())`。`"   ".split()` 是 `[]`，长度 0，天然正确。
- 任务 3：
  ```python
  parts = full_name.split()
  letters = [p[0].upper() for p in parts]
  return ".".join(letters) + "." if letters else ""
  ```
  注意空字符串时 `"".join([])` 是 `""`，再 `+ "."` 会变成 `"."`，所以要判空。
  列表推导（`[... for ... in ...]`）Day 13 正式讲，今天可以先用 for 循环 append。

</details>
