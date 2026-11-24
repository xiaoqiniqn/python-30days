# Day 08 · while 循环

**难度** ★★☆☆☆ ｜ **阶段** 流程控制 ｜ **技能** `while` / `break` / `continue`

---

## 一、概念：当"次数不确定"时用 while

`for` 适合"跑固定次数"，`while` 适合"跑到某个条件不成立为止"：

```python
n = 27
steps = 0
while n != 1:              # 不知道要跑几次，只知道什么时候停
    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1
    steps += 1
print(steps)               # 111
```

**每个 while 都要能回答一个问题：循环变量在哪一步被改变？**
上面是 `n = ...` 每轮都在变小（大体上）。如果答不出来，大概率死循环。

### break 与 continue

```python
while True:                # 故意写死循环
    x = int(input("输入 0 退出："))
    if x == 0:
        break              # 立刻跳出整个循环

for i in range(10):
    if i % 2 == 0:
        continue           # 跳过这轮剩下的代码，直接下一轮
    print(i)               # 1 3 5 7 9
```

区别一句话：`break` 跳出循环，`continue` 只是跳过这一轮。

### 常见死循环

```python
n = 10
while n > 0:
    print(n)        # 忘了写 n -= 1，会一直打印 10
```

跑测试卡住不动，十有八九是这里。Ctrl+C 可以中断。

### 拆数字：while 的经典用法

```python
n = 1234
while n > 0:
    digit = n % 10     # 取最后一位
    n = n // 10        # 砍掉最后一位
    print(digit)       # 4 3 2 1
```

`% 10` 拿末位、`// 10` 砍末位——这个组合后面处理数字时反复出现。

---

## 二、今天的任务

### 任务 1 · `count_digits(n)`

返回 `n` 有几位数字。负数按绝对值算，`0` 算 1 位。

```python
count_digits(0)     # -> 1
count_digits(123)   # -> 3
count_digits(-456)  # -> 3
```

### 任务 2 · `collatz_steps(n)`

考拉兹猜想：偶数就除以 2，奇数就乘 3 加 1，问多少步能到 1。`collatz_steps(1)` 返回 0。

```python
collatz_steps(1)    # -> 0
collatz_steps(6)    # -> 8
collatz_steps(27)   # -> 111
```

### 任务 3 · `first_divisor(n)`

返回 `n` 最小的、大于 1 的因数。如果 `n` 是质数，就返回 `n` 自己。`n <= 1` 时直接返回 `n`。

```python
first_divisor(12)   # -> 2
first_divisor(9)    # -> 3
first_divisor(7)    # -> 7   质数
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
  n = abs(n)
  if n == 0:
      return 1
  count = 0
  while n > 0:
      n //= 10
      count += 1
  return count
  ```
  为什么 `0` 要单独处理？因为 `while 0 > 0` 一次都不跑，count 会是 0，但 0 明明有 1 位。
- 任务 2：`while n != 1:`，里面判断奇偶，别忘了 `steps += 1`。
- 任务 3：最笨的写法是从 2 试到 n-1，能过但慢。
  更快的写法是 `while d * d <= n:`——如果 `n` 有因数，那必然有一个不超过 √n。
  终止后还没找到，说明是质数。两种都能通过测试，建议两种都写一遍体会差别。

</details>
