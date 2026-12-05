# Day 18 · 异常处理

**难度** ★★★★☆ ｜ **阶段** 数据与函数 ｜ **技能** `try` / `except` / `finally` / `raise`

---

## 一、概念：出错不是世界末日，但要有人负责

程序会出错，这是常态：

```python
int("abc")        # ValueError
1 / 0             # ZeroDivisionError
{}["missing"]     # KeyError
[][0]             # IndexError
None.foo          # AttributeError
```

不处理，程序就直接崩了（栈里那串红字叫 traceback）。
处理的办法是 `try`：

```python
try:
    n = int(text)
except ValueError:
    n = 0                  # 转换失败时走这里
```

### 完整的四段式

```python
try:
    f = open("data.txt")
except FileNotFoundError:
    print("文件不存在")
else:
    print("没出错才会执行这里")
finally:
    print("不管出不出错都会执行")   # 清理资源放这里
```

日常用得最多的是 `try` + `except` 两段，`finally` 在文件操作里很关键。

### 只捕获你认识的异常

```python
try:
    do_something()
except:                 # 千万别这样！连 Ctrl+C 都吞了
    pass

except Exception as e:  # 至少把错误信息打出来
    print(f"出错了：{e}")
```

**裸 `except` 会让 bug 消失得无影无踪**，你后面调试时会想砸键盘。
写清楚异常类型，比如 `except ValueError:` 或者 `except (ValueError, TypeError):`。

### 抛异常：让调用者决定怎么办

```python
def withdraw(balance, amount):
    if amount > balance:
        raise ValueError(f"余额不足：{balance} < {amount}")
    return balance - amount
```

`raise` 出去之后自己不处理，交给上层。**这不是甩锅，是分工**——
底层只负责发现问题和说清楚问题，怎么处理由上层的业务逻辑决定。

---

## 二、今天的任务

### 任务 1 · `safe_int(text, default)`

尽力把 `text` 转成整数（允许两端空白）；**任何**转换失败都返回 `default`。

```python
safe_int("42", 0)     # -> 42
safe_int(" 9 ", 0)    # -> 9
safe_int("abc", -1)   # -> -1
safe_int("", 0)       # -> 0
safe_int(None, 7)     # -> 7
```

### 任务 2 · `safe_divide(a, b)`

相除，除数为 0 返回 `None`；类型不对（比如字符串）也返回 `None`。

```python
safe_divide(6, 3)     # -> 2.0
safe_divide(1, 0)     # -> None
safe_divide("a", 2)   # -> None
safe_divide(0, 5)     # -> 0.0
```

### 任务 3 · `retry(func, times)`

最多调用 `func` **times 次**，第一次成功就返回它的结果；
全部失败则把**最后一次的异常**抛出去。

```python
def flaky():          # 前两次失败，第三次成功
    ...
retry(flaky, 5)       # -> 成功的结果

retry(always_fail, 3) # -> 抛 ValueError（并且正好只调用了 3 次）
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
  try:
      return int(text.strip())     # text 是 None 时这里就 TypeError 了
  except (ValueError, TypeError):
      return default
  ```
  `text.strip()` 对 `None` 会抛 `AttributeError`，所以更稳的写法是先判：
  ```python
  if text is None:
      return default
  ```
  两种都能过测试，第一种需要把 `AttributeError` 也加进去——**别用裸 except 图省事**。
- 任务 2：`except (ZeroDivisionError, TypeError): return None`。
  `"a" / 2` 抛的是 `TypeError`。
- 任务 3：
  ```python
  last_error = None
  for _ in range(times):
      try:
          return func()
      except Exception as e:
          last_error = e
  raise last_error
  ```
  如果 `times` 是 0，`last_error` 还是 `None`，`raise None` 会报 `TypeError`——
  测试没测这种情况，但你可以想想怎么处理更合理。

</details>
