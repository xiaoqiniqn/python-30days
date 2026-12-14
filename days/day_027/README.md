# Day 27 · 继承与多态

**难度** ★★★★★ ｜ **阶段** 面向对象 ｜ **技能** 继承 / 重写 / `super()`

---

## 一、概念：共同的部分写在父类

狗和猫都会叫、都有名字。与其写两遍，不如：

```python
class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        raise NotImplementedError("子类必须实现 speak")

    def hello(self):
        return f"{self.name} says {self.speak()}"
```

```python
class Dog(Animal):
    def speak(self):
        return "Woof"

class Cat(Animal):
    def speak(self):
        return "Meow"
```

```python
Dog("Rex").hello()     # 'Rex says Woof'
Cat("Tom").hello()     # 'Tom says Meow'
```

### 三个要点

**1. `class Dog(Animal)` 表示 Dog 继承 Animal。**
Dog 自动拥有了 `__init__` 和 `hello`，不用重写。这叫**代码复用**。

**2. 子类重写（override）父类的方法。**
`Dog.speak` 盖掉了 `Animal.speak`。

**3. `super()` 调用父类的方法。**
当子类自己写了 `__init__`，又想保留父类的初始化逻辑：

```python
class Puppy(Dog):
    def __init__(self, name, age):
        super().__init__(name)     # 先把名字交给 Dog/Animal 处理
        self.age = age
```

忘了 `super().__init__(name)` 吗？`self.name` 就永远不存在，
调用 `hello()` 时 `AttributeError: 'Puppy' object has no attribute 'name'`。

### 多态：同一个调用，不同行为

```python
for animal in [Dog("Rex"), Cat("Tom")]:
    print(animal.hello())
# Rex says Woof
# Tom says Meow
```

循环里只写了 `animal.hello()`，**根本不管它是狗还是猫**——它自己知道该怎么叫。
这就是多态：**调用方只依赖接口，不依赖具体类型**。

这也是为什么父类的 `speak` 里写 `raise NotImplementedError`：
它是一份合同，告诉所有子类"你必须提供这个方法"。

---

## 二、今天的任务

### 任务 1 · `Animal` / `Dog` / `Cat`

- `Animal(name)`：保存 `name`；`speak()` 抛 `NotImplementedError`
- `Dog(Animal)`：`speak()` 返回 `"Woof"`
- `Cat(Animal)`：`speak()` 返回 `"Meow"`
- `Animal.hello()` 返回 `f"{name} says {speak()}"`

```python
Dog("Rex").hello()   # -> "Rex says Woof"
Cat("Tom").speak()   # -> "Meow"
```

### 任务 2 · `zoo_speak(animals)`

接收动物列表，返回每只的 `hello()` 结果组成的列表。

```python
zoo_speak([Dog("Rex"), Cat("Tom")])   # -> ["Rex says Woof", "Tom says Meow"]
zoo_speak([])                          # -> []
```

### 任务 3 · `Puppy`

继承 `Dog`，多了个 `age`。构造函数是 `Puppy(name, age)`，**必须用 `super().__init__(name)`**。

```python
p = Puppy("Buddy", 1)
p.name      # -> "Buddy"
p.age       # -> 1
p.hello()   # -> "Buddy says Woof"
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
  class Animal:
      def __init__(self, name):
          self.name = name

      def speak(self):
          raise NotImplementedError("子类必须实现 speak")

      def hello(self):
          return f"{self.name} says {self.speak()}"

  class Dog(Animal):
      def speak(self):
          return "Woof"

  class Cat(Animal):
      def speak(self):
          return "Meow"
  ```
  `hello` 只写一次，放在父类里。
- 任务 2：`return [a.hello() for a in animals]`。空列表自然返回 `[]`。
- 任务 3：
  ```python
  class Puppy(Dog):
      def __init__(self, name, age):
          super().__init__(name)
          self.age = age
  ```
  `speak` 和 `hello` 全部继承，一行都不用写。
- 测试会检查 `Animal("x").speak()` 抛 `NotImplementedError`——
  所以父类那个方法必须是 `raise`，不能 `return ""`。

</details>
