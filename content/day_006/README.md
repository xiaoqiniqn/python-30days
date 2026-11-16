# Day 06 · 阶段复习（1–5 天）

**难度** ★★☆☆☆ ｜ **阶段** 起步 ｜ **技能** 综合运用

前 5 天的东西混起来用一遍。**不要翻前几天的代码**，卡住先想，想不起来再看提示。

---

## 一、速查卡

```python
# 数字
10 / 4      # 2.5    真的除法，结果 float
10 // 4     # 2      整除
10 % 4      # 2      余数
round(x, 2) # 保留两位

# 字符串
f"{name}"       # 插值
"=" * 5         # '====='
"\n".join(xs)   # 用换行拼起来
s.strip()       # 去两端空白
s.lower()       # 变小写
s[::-1]         # 反转字符串（切片，明天讲）

# 判断
if a and b: ...
if not x: ...
0 <= n <= 100
```

## 二、今天的任务

### 任务 1 · `clamp(n, lo, hi)`

把 `n` 限制在 `[lo, hi]` 区间内。

```python
clamp(5, 1, 10)     # -> 5   在区间内，原样返回
clamp(-3, 0, 10)    # -> 0   太小，抬到下限
clamp(99, 0, 10)    # -> 10  太大，压到上限
```

### 任务 2 · `fizzbuzz_str(n)`

经典 FizzBuzz，返回字符串：

- 是 3 和 5 的公倍数 → `"FizzBuzz"`
- 只是 3 的倍数 → `"Fizz"`
- 只是 5 的倍数 → `"Buzz"`
- 都不是 → 数字本身转成字符串

```python
fizzbuzz_str(15)   # -> "FizzBuzz"
fizzbuzz_str(3)    # -> "Fizz"
fizzbuzz_str(5)    # -> "Buzz"
fizzbuzz_str(7)    # -> "7"
```

### 任务 3 · `is_palindrome(text)`

判断回文：正着读和倒着读一样。**忽略大小写和所有空格**。

```python
is_palindrome("racecar")                   # -> True
is_palindrome("Level")                     # -> True
is_palindrome("Never odd or even")         # -> True
is_palindrome("A man a plan a canal Panama")  # -> True
is_palindrome("hello")                     # -> False
is_palindrome("")                          # -> True（空串算回文）
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：三种情况，`if n < lo: return lo` / `if n > hi: return hi` / `return n`。
  顺序无所谓，但别把 `>` 和 `<` 写反。
- 任务 2：**先判 15 的倍数**！如果先判 `n % 3 == 0`，15 会直接返回 `"Fizz"`。
  记得最后一条 `return str(n)`，返回字符串不是数字。
- 任务 3：
  1. 先清洗：`clean = text.lower().replace(" ", "")`（也可以 `"".join(text.lower().split())`，
     后者还能顺便干掉制表符和换行）
  2. 再比较：`clean == clean[::-1]`，`[::-1]` 是切片反转
  3. 空字符串 `"" == ""[::-1]` 返回 True，天然就对
- 三题都只跟"条件 + 字符串"有关，不需要循环。

</details>
