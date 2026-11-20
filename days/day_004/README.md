# Day 04 · 条件判断

**难度** ★☆☆☆☆ ｜ **阶段** 起步 ｜ **技能** `if` / `elif` / `else` / 边界

---

## 一、概念：让代码分岔

```python
score = 85
if score >= 90:
    print("A")
elif score >= 80:
    print("B")
else:
    print("C")
```

三件事必须记住：

1. **冒号** `:` 不能少，下一行**必须缩进**（统一 4 个空格）。
2. `elif` 可以有任意多个，`else` 最多一个，也可以不写。
3. 从上往下**只执行第一个满足的分支**，后面的直接跳过。

这一点决定了判断的顺序很重要：

```python
# 错！score=95 会先命中 >= 60，输出 "及格"
if score >= 60:
    print("及格")
elif score >= 90:
    print("A")
```

### 边界是最常错的地方

写 `>= 90` 还是 `> 90`？"90 分算不算 A？" 这种问题，测试里会一个不落地问一遍。
**写代码前先把边界列出来**：

| 分数 | 等级 |
|------|------|
| 90–100 | A |
| 80–89 | B |
| 70–79 | C |
| 60–69 | D |
| 0–59 | F |
| 其它（<0 或 >100） | invalid |

### 链式比较

Python 允许这样写，很省事：

```python
0 <= score <= 100      # 等价于 score >= 0 and score <= 100
```

---

## 二、今天的任务

### 任务 1 · `grade(score)`

按上面的表格返回等级字符串。分数超出 0–100 时返回 `"invalid"`。

```python
grade(95)   # -> "A"
grade(59)   # -> "F"
grade(120)  # -> "invalid"
```

### 任务 2 · `max_of_three(a, b, c)`

返回三个数里最大的那个。不许用内置的 `max()`（今天就是要你写判断）。

```python
max_of_three(3, 9, 5)     # -> 9
max_of_three(-1, -5, -3)  # -> -1
```

### 任务 3 · `is_even(n)`

`n` 是偶数返回 `True`，否则 `False`。

```python
is_even(4)    # -> True
is_even(7)    # -> False
is_even(0)    # -> True
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：先用 `if not (0 <= score <= 100): return "invalid"` 把非法值挡住，
  再按从高到低写 `elif`。**顺序一定要从高到低**。
- 任务 2：先假设 `a` 最大，再依次跟 `b`、`c` 比，
  用 `if b > result: result = b` 这种写法。
- 任务 3：`return n % 2 == 0`。一句话搞定，不需要 if。
- 负数取余：`-2 % 2` 等于 `0`，所以 -2 是偶数，测试里有这一条。

</details>
