# Day 03 · 类型转换

**难度** ★☆☆☆☆ ｜ **阶段** 起步 ｜ **技能** `int()` / `str()` / `float()` / 数据清洗

---

## 一、概念：类型不对，什么都干不了

```python
"3" + 1        # TypeError: can only concatenate str (not "int") to str
```

`"3"` 是字符串，`1` 是整数，Python 不会自作主张帮你转。这是好事——它逼你想清楚现在手里拿的是什么。

**最典型的事故现场是 `input()`**：

```python
age = input("你几岁？")   # 用户输入 18
print(age + 1)            # 报错！age 是字符串 "18"
print(int(age) + 1)       # 19  ✅
```

### 三个转换函数

```python
int("42")      # 42       （"3.7" 会报错，得先 float 再 int）
int(3.9)       # 3        （直接砍掉小数，不是四舍五入）
float("2.5")   # 2.5
str(42)        # "42"
```

### 脏数据要先洗

用户输入常常带着空格和换行：

```python
s = "  42\n"
int(s)          # 报错：invalid literal for int()
int(s.strip())  # 42  ✅  strip() 去掉两端空白
```

### 格式化输出

```python
f"{3.14159:.2f}"    # '3.14'   保留 2 位小数
f"{1234567:,}"      # '1,234,567'  千分位
```

今天你会看到**报错也是一种正确行为**：`parse_int("abc")` 就该大声报错，而不是悄悄返回 0。
后面 Day 18 你会学怎么优雅地接住这些报错。

---

## 二、今天的任务

### 任务 1 · `parse_int(text)`

把用户输入的文字变成整数。**先去两端的空白**；如果它根本不是数字，让它自己抛 `ValueError`（你不用手动 raise）。

```python
parse_int("42")     # -> 42
parse_int(" 7 ")    # -> 7
parse_int("abc")    # -> 抛 ValueError
```

### 任务 2 · `celsius_to_fahrenheit(c)`

摄氏转华氏：`c * 9 / 5 + 32`，结果保留 **1 位**小数。

```python
celsius_to_fahrenheit(0)    # -> 32.0
celsius_to_fahrenheit(100)  # -> 212.0
celsius_to_fahrenheit(37)   # -> 98.6
```

### 任务 3 · `format_price(amount)`

返回带人民币符号、保留 2 位小数的字符串。

```python
format_price(3.5)      # -> "¥3.50"
format_price(1234.567) # -> "¥1234.57"
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：`return int(text.strip())`。不要写 `try`，今天就让错误抛出来，
  第 18 天再学怎么接住它。
- 任务 2：`round(c * 9 / 5 + 32, 1)`。顺序别写反，`c * 9 / 5` 先乘后除。
- 任务 3：`return f"¥{amount:.2f}"`。`¥` 是中文符号，不是 `$`。
- 测试里用 `assertRaises(ValueError)` 检查报错，所以你的函数**必须真的抛异常**，
  返回 `None` 是不过的。

</details>
