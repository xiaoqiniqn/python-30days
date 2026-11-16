"""Day 01 判题测试 —— 不要修改这个文件，改了等于骗自己。"""

import unittest

from exercise import greet, print_banner, repeat_word


class TestGreet(unittest.TestCase):
    def test_普通英文名字(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_中文名字(self):
        self.assertEqual(greet("小明"), "Hello, 小明!")

    def test_结尾必须有感叹号(self):
        self.assertTrue(greet("x").endswith("!"), "别忘了最后的感叹号")

    def test_逗号后面有空格(self):
        self.assertIn("Hello, ", greet("Bob"), "是 'Hello, ' 不是 'Hello,'")


class TestPrintBanner(unittest.TestCase):
    def test_两字符(self):
        self.assertEqual(print_banner("hi"), "==\nhi\n==")

    def test_四字符(self):
        self.assertEqual(print_banner("abcd"), "====\nabcd\n====")

    def test_必须是三行(self):
        self.assertEqual(len(print_banner("hello").split("\n")), 3)

    def test_上下等号线一样长(self):
        first, text, last = print_banner("python").split("\n")
        self.assertEqual(first, last)
        self.assertEqual(len(first), len(text))


class TestRepeatWord(unittest.TestCase):
    def test_重复三次(self):
        self.assertEqual(repeat_word("ab", 3), "ab ab ab")

    def test_只重复一次(self):
        self.assertEqual(repeat_word("go", 1), "go")

    def test_零次是空字符串(self):
        self.assertEqual(repeat_word("go", 0), "")

    def test_负数次也是空字符串(self):
        self.assertEqual(repeat_word("go", -2), "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
