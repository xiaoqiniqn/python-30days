# Day 20 · 标准库

**难度** ★★★★☆ ｜ **阶段** 工程 ｜ **技能** `random` / `datetime` / 可复现随机

---

## 一、概念：Python 自带一个巨大的工具箱

装好 Python 就有的模块叫标准库，`import` 一下就能用，不用 pip：

```python
import random
import datetime
from pathlib import Path
from collections import Counter
```

今天只看两个最常用的。

### random：随机，但可复现

```python
import random

random.randint(1, 6)        # 1~6 的整数，两头都含
random.choice(["a", "b"])   # 随机挑一个
random.shuffle(xs)          # 就地打乱，返回 None

r = random.Random(42)       # 自己造一个独立随机源
r.randint(1, 6)             # 同样是 42，每次运行结果都一样
```

**为什么要有 seed？** 因为"随机"没法测试。给定 seed，随机序列就固定了，
测试才能断言结果。做数据增广、模拟、抽奖程序时，seed 也让你能复现问题。

注意 `random.shuffle(xs)` 是**就地**改，而且返回 `None`——
写 `xs = random.shuffle(xs)` 会得到 `None`。

### datetime：日期不是字符串

```python
from datetime import date, datetime, timedelta

d1 = date(2026, 11, 17)
d2 = date.fromisoformat("2026-12-01")   # 从 "YYYY-MM-DD" 解析
delta = d2 - d1                          # timedelta
delta.days                               # 14

d1 + timedelta(days=7)                   # 2026-11-24
datetime.now()                           # 当前时间
d1.strftime("%Y/%m/%d")                  # '2026/11/17'
```

`date - date` 得到 `timedelta`，`.days` 才是天数（可能为负）。
**不要拿字符串减字符串**，也不要用 `365` 硬算年——闰年会打你的脸。

---

## 二、今天的任务

### 任务 1 · `roll_dice(seed, n)`

掷 `n` 次骰子，返回每次的点数（1–6 的整数列表）。用 `random.Random(seed)` 保证可复现。

```python
roll_dice(42, 3)     # 一个长度为 3 的列表，元素都在 1..6
roll_dice(42, 3)     # 和上面完全一样（同 seed）
roll_dice(1, 3)      # 通常不一样
roll_dice(42, 0)     # []
```

### 任务 2 · `shuffle_with_seed(seed, xs)`

返回打乱后的**新列表**，原列表不能动。同一个 seed 结果相同。

```python
xs = [1, 2, 3, 4, 5]
shuffle_with_seed(7, xs)   # 打乱的新列表
sorted(shuffle_with_seed(7, xs))   # [1, 2, 3, 4, 5]  元素没丢
xs                                # 还是 [1, 2, 3, 4, 5]
```

### 任务 3 · `days_between(a, b)`

两个 `"YYYY-MM-DD"` 字符串之间差多少天，**b 减 a**，可以为负。

```python
days_between("2026-01-01", "2026-01-31")   # -> 30
days_between("2026-01-31", "2026-01-01")   # -> -30
days_between("2024-02-28", "2024-03-01")   # -> 2   闰年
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
  r = random.Random(seed)
  return [r.randint(1, 6) for _ in range(n)]
  ```
  如果直接调 `random.randint`（不带 `r.`），测试没法保证可复现，会挂。
  `range(0)` 是空的，`n = 0` 自然返回 `[]`。
- 任务 2：
  ```python
  copy = list(xs)
  random.Random(seed).shuffle(copy)
  return copy
  ```
  忘了复制就直接打乱了原列表，测试会抓到。
- 任务 3：
  ```python
  d1 = date.fromisoformat(a)
  d2 = date.fromisoformat(b)
  return (d2 - d1).days
  ```
  记得 `from datetime import date`。返回值是 `timedelta.days`，本来就是 int。

</details>
