# Day 05 · 布尔与逻辑

**难度** ★★☆☆☆ ｜ **阶段** 起步 ｜ **技能** `and` / `or` / `not` / 真值判定

---

## 一、概念：True 和 False 也是值

```python
ok = 10 > 3        # True
print(type(ok))    # <class 'bool'>
```

比较运算返回布尔值：`==` `!=` `>` `<` `>=` `<=`。

### 三个逻辑运算符

| 写法 | 什么时候为 True |
|------|----------------|
| `a and b` | a 和 b **都**真 |
| `a or b` | a 或 b **至少一个**真 |
| `not a` | a 为假时 |

```python
age = 20
has_id = False
print(age >= 18 and has_id)   # False
print(age >= 18 or has_id)    # True
print(not has_id)             # True
```

### 短路：右边可能根本不会执行

```python
def boom():
    raise RuntimeError("炸了")

False and boom()   # 不报错，因为左边已经是 False，右边直接跳过
True or boom()     # 同样不报错
```

这个特性后面会天天用到，比如 `if people and total / people > 100:` ——
先确认 `people` 不为 0，除法才不会炸。

### 什么算"真"？

不只是 `True`。Python 里这些东西都算假：

```python
bool(0)        # False
bool("")       # False
bool([])       # False
bool(None)     # False
bool("0")      # True —— 注意！非空字符串永远是 True
```

### 闰年规则（今天会用到）

能被 4 整除，但**不能**被 100 整除；**除非**能被 400 整除。

- 2024：能被 4 整除，不能被 100 → 闰年 ✅
- 1900：能被 100 整除，但不能被 400 → 不是闰年 ❌
- 2000：能被 400 整除 → 闰年 ✅

---

## 二、今天的任务

### 任务 1 · `is_leap(year)`

判断闰年，返回 `True` / `False`。照着上面的规则写，别背公式。

```python
is_leap(2024)   # -> True
is_leap(1900)   # -> False
is_leap(2000)   # -> True
```

### 任务 2 · `can_drive(age, has_license)`

满 18 岁**并且**有驾照才能开车。返回布尔值。

```python
can_drive(18, True)     # -> True
can_drive(17, True)     # -> False
can_drive(30, False)    # -> False
```

### 任务 3 · `sign(n)`

正数返回 `1`，负数返回 `-1`，零返回 `0`。

```python
sign(-5)   # -> -1
sign(0)    # -> 0
sign(3)    # -> 1
```

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1，两种写法都对：
  - 分开想：`(year % 4 == 0 and year % 100 != 0) or year % 400 == 0`
  - 或者：`year % 400 == 0 or (year % 4 == 0 and year % 100 != 0)`
  括号很重要，写错了 1900 会被判成闰年。
- 任务 2：`return age >= 18 and has_license`。直接返回这个表达式，
  不用写 `if ...: return True else: return False`。
- 任务 3：从大到小判断也行，`if n > 0: ... elif n < 0: ... else: ...`。
  注意 `sign(0)` 必须返回 `0`，别漏了 `else`。

</details>
