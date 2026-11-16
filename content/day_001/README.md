# Day 01 · 打印与字符串

**难度** ★☆☆☆☆ ｜ **阶段** 起步 ｜ **技能** `print` / f-string / 字符串拼接

---

## 一、概念：字符串就是一串字符

Python 里用引号包起来的东西叫**字符串**（`str`），单引号双引号都行：

```python
name = "Ada"
print("Hello, " + name + "!")   # Hello, Ada!
```

用 `+` 拼字符串是可以的，但一旦要拼的东西变多，就会变成一堆加减号和引号。
所以 Python 准备了 **f-string**：在引号前加一个 `f`，就能在大括号里直接写变量名。

```python
name = "Ada"
age = 36
print(f"Hello, {name}! 你 {age} 岁了。")   # Hello, Ada! 你 36 岁了。
```

注意大括号 `{}` 里的东西会被**替换成值**，外面的字原样输出。写 `f"{{name}}"` 反而会得到
字面的 `{name}`，因为双大括号是转义。

几个今天会用到的小技巧：

```python
print("=" * 10)        # 字符串能乘整数：==========
print("ab" * 3)        # ababab
print("第一行\n第二行")  # \n 表示换行
print("a", "b")        # 一行输出 a b（print 会自动加空格）
```

**为什么今天先学这个？** 因为后面 29 天你写出来的每个结果，都得靠它显示出来。
看不到结果，就不知道自己写对没有。

---

## 二、今天的任务

打开 `exercise.py`，把三个 `TODO` 填掉。

### 任务 1 · `greet(name)`

返回一句问候，格式必须是 `Hello, <name>!`（逗号后有空格，感叹号在最后）。

```python
greet("Ada")   # -> "Hello, Ada!"
greet("小明")  # -> "Hello, 小明!"
```

### 任务 2 · `print_banner(text)`

返回**三行**文字：第一行是若干个 `=`，第二行是 `text` 本身，第三行又是同样多的 `=`。
`=` 的数量正好等于 `text` 的长度。

```python
print_banner("hi")     # -> "==\nhi\n=="
print_banner("abcd")   # -> "====\nabcd\n===="
```

### 任务 3 · `repeat_word(word, times)`

把 `word` 重复 `times` 次，中间用一个空格隔开。
`times` 是 0 或负数时，返回空字符串。

```python
repeat_word("ab", 3)   # -> "ab ab ab"
repeat_word("go", 1)   # -> "go"
repeat_word("go", 0)   # -> ""
```

---

## 三、自测

```bash
python -m unittest -v
```

全绿就回项目根目录，`python daily.py done --day 1`。

<details>
<summary>卡住再看：提示（先自己试 15 分钟）</summary>

- 任务 1：`return f"Hello, {name}!"` —— 注意标点位置，少一个逗号就不过。
- 任务 2：`"=" * len(text)` 得到那一行，再用 `"\n".join([行1, text, 行3])` 拼起来。
  也可以直接 `f"{line}\n{text}\n{line}"`。
- 任务 3：`" ".join([word] * times)`。但 `times=0` 时 `[]` 会 join 出 `""`，
  负数时 `[word] * -2` 也是 `[]`，所以这种情况天然就对了。
- 报错 `NotImplementedError` 不是坏事，它的意思是"这里还没写"。

</details>
