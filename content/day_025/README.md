# Day 25 · 类与对象

**难度** ★★★★★ ｜ **阶段** 面向对象 ｜ **技能** `class` / `self` / 封装

---

## 一、概念：把"数据"和"操作数据的函数"打包

以前你写的是散装函数：

```python
balance = 0
def deposit(amount):
    global balance
    balance += amount
```

现在换个组织方式——**对象自己管自己的数据**：

```python
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner          # 每个实例自己的属性
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self.balance += amount
        return self.balance
```

用法：

```python
acc = BankAccount("小明", 100)   # 创建实例，自动调用 __init__
acc.deposit(50)                  # 150
acc.balance                      # 150
```

### 必须搞懂的三件事

**1. `__init__` 不是"构造函数"，是"初始化方法"。**
`BankAccount("小明")` 会先造出一个空对象，再把这个对象作为 `self` 传给 `__init__`，
顺便把 `owner`、`balance` 挂上去。

**2. `self` 就是"这个对象自己"。**
`acc.deposit(50)` 实际执行的是 `BankAccount.deposit(acc, 50)` ——
**`acc` 被自动塞进了第一个参数**。所以方法定义时第一个参数必须叫 `self`（习惯上）。

**3. 每个实例的数据是独立的。**

```python
a = BankAccount("A")
b = BankAccount("B")
a.deposit(10)
b.balance      # 0  ← 完全不受影响
```

### 封装：把规则放进方法里

如果允许 `acc.balance = -999`，那"余额不能为负"这条规则就形同虚设。
真正的规则要写在方法里：

```python
def withdraw(self, amount):
    if amount <= 0:
        raise ValueError("取款金额必须大于 0")
    if amount > self.balance:
        raise ValueError("余额不足")
    self.balance -= amount
    return self.balance
```

**检查放在改数据之前**，这样对象永远不会处于非法状态。

---

## 二、今天的任务

### 任务 1 · `BankAccount`

```python
acc = BankAccount("小明")          # 余额默认 0
acc.deposit(100)                   # -> 100（返回新余额）
acc.withdraw(30)                   # -> 70
acc.balance                        # -> 70
acc.owner                          # -> "小明"
```

规则：
- `deposit(amount)`：`amount <= 0` 抛 `ValueError`
- `withdraw(amount)`：`amount <= 0` 或 `amount > self.balance` 抛 `ValueError`
- 两个方法都**返回操作后的余额**

### 任务 2 · `Temperature`

```python
t = Temperature(100)
t.celsius          # -> 100
t.to_fahrenheit()  # -> 212.0
t.to_kelvin()      # -> 373.15
```

- 温度不能低于绝对零度 `-273.15`，低于就抛 `ValueError`
- `to_fahrenheit()` 保留 1 位小数
- `to_kelvin()` 保留 2 位小数

---

## 三、自测

```bash
python -m unittest -v
```

<details>
<summary>卡住再看：提示</summary>

- 任务 1：
  ```python
  class BankAccount:
      def __init__(self, owner, balance=0):
          self.owner = owner
          self.balance = balance

      def deposit(self, amount):
          if amount <= 0:
              raise ValueError("存款金额必须大于 0")
          self.balance += amount
          return self.balance
  ```
  `withdraw` 同理，注意**先检查再扣钱**。
- 任务 2：
  ```python
  class Temperature:
      def __init__(self, celsius):
          if celsius < -273.15:
              raise ValueError("低于绝对零度")
          self.celsius = celsius

      def to_fahrenheit(self):
          return round(self.celsius * 9 / 5 + 32, 1)

      def to_kelvin(self):
          return round(self.celsius + 273.15, 2)
  ```
- 报错 `NameError: name 'self' is not defined`？说明方法定义时漏了 `self` 参数。
- 报错 `TypeError: deposit() takes 1 positional argument but 2 were given`？
  也是漏了 `self`。

</details>
