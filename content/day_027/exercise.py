"""Day 27 · 继承与多态

把几个类的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""


class Animal:
    """父类：有名字，会打招呼，但不会叫（子类必须实现）。"""

    def __init__(self, name: str):
        # TODO
        raise NotImplementedError("Animal.__init__ 还没写")

    def speak(self) -> str:
        raise NotImplementedError("子类必须实现 speak")

    def hello(self) -> str:
        # TODO: f"{self.name} says {self.speak()}"
        raise NotImplementedError("Animal.hello 还没写")


class Dog(Animal):
    def speak(self) -> str:
        # TODO
        raise NotImplementedError("Dog.speak 还没写")


class Cat(Animal):
    def speak(self) -> str:
        # TODO
        raise NotImplementedError("Cat.speak 还没写")


class Puppy(Dog):
    def __init__(self, name: str, age: int):
        # TODO: 别忘了 super()
        raise NotImplementedError("Puppy.__init__ 还没写")


def zoo_speak(animals: list) -> list[str]:
    """每个动物的 hello()。"""
    # TODO
    raise NotImplementedError("zoo_speak 还没写")
