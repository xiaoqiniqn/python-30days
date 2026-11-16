"""Day 27 · 参考答案（先自己做完再看）"""


class Animal:
    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError("子类必须实现 speak")

    def hello(self) -> str:
        return f"{self.name} says {self.speak()}"


class Dog(Animal):
    def speak(self) -> str:
        return "Woof"


class Cat(Animal):
    def speak(self) -> str:
        return "Meow"


class Puppy(Dog):
    def __init__(self, name: str, age: int):
        super().__init__(name)
        self.age = age


def zoo_speak(animals: list) -> list[str]:
    return [animal.hello() for animal in animals]
