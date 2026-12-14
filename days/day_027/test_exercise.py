"""Day 27 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import Animal, Cat, Dog, Puppy, zoo_speak


class TestAnimal(unittest.TestCase):
    def test_保存名字(self):
        self.assertEqual(Animal("x").name, "x")

    def test_父类的speak必须抛异常(self):
        with self.assertRaises(NotImplementedError):
            Animal("x").speak()

    def test_子类是父类的子类(self):
        self.assertTrue(issubclass(Dog, Animal))
        self.assertTrue(issubclass(Cat, Animal))


class TestDog(unittest.TestCase):
    def test_狗叫(self):
        self.assertEqual(Dog("Rex").speak(), "Woof")

    def test_打招呼(self):
        self.assertEqual(Dog("Rex").hello(), "Rex says Woof")

    def test_狗有名字(self):
        self.assertEqual(Dog("Rex").name, "Rex")


class TestCat(unittest.TestCase):
    def test_猫叫(self):
        self.assertEqual(Cat("Tom").speak(), "Meow")

    def test_打招呼(self):
        self.assertEqual(Cat("Tom").hello(), "Tom says Meow")


class TestPuppy(unittest.TestCase):
    def test_继承来的名字(self):
        self.assertEqual(Puppy("Buddy", 1).name, "Buddy")

    def test_自己的age(self):
        self.assertEqual(Puppy("Buddy", 1).age, 1)

    def test_继承来的打招呼(self):
        self.assertEqual(Puppy("Buddy", 1).hello(), "Buddy says Woof")

    def test_小狗也是狗(self):
        self.assertIsInstance(Puppy("Buddy", 1), Dog)


class TestZooSpeak(unittest.TestCase):
    def test_多态(self):
        self.assertEqual(
            zoo_speak([Dog("Rex"), Cat("Tom")]), ["Rex says Woof", "Tom says Meow"]
        )

    def test_空列表(self):
        self.assertEqual(zoo_speak([]), [])

    def test_三只动物(self):
        result = zoo_speak([Cat("a"), Puppy("b", 1), Dog("c")])
        self.assertEqual(result, ["a says Meow", "b says Woof", "c says Woof"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
