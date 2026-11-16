"""Day 14 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import get_or, invert, word_count


class TestWordCount(unittest.TestCase):
    def test_简单计数(self):
        self.assertEqual(word_count("a b a"), {"a": 2, "b": 1})

    def test_忽略大小写(self):
        self.assertEqual(word_count("Hello hello"), {"hello": 2})

    def test_空字符串(self):
        self.assertEqual(word_count(""), {})

    def test_多余空白(self):
        self.assertEqual(word_count("  x   y  x "), {"x": 2, "y": 1})

    def test_每个词只出现一次(self):
        self.assertEqual(word_count("red green blue"), {"red": 1, "green": 1, "blue": 1})


class TestInvert(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(invert({"a": 1, "b": 2}), {1: "a", 2: "b"})

    def test_空字典(self):
        self.assertEqual(invert({}), {})

    def test_值是字符串(self):
        self.assertEqual(invert({1: "x", 2: "y"}), {"x": 1, "y": 2})

    def test_返回新字典(self):
        source = {"a": 1}
        self.assertIsNot(invert(source), source)


class TestGetOr(unittest.TestCase):
    def test_键存在(self):
        self.assertEqual(get_or({"a": 1}, "a", 0), 1)

    def test_键不存在(self):
        self.assertEqual(get_or({"a": 1}, "b", 0), 0)

    def test_默认值是None(self):
        self.assertIsNone(get_or({}, "x", None))

    def test_默认值不会被返回当键存在时(self):
        self.assertEqual(get_or({"k": "v"}, "k", "default"), "v")

    def test_值是0时不能当成不存在(self):
        self.assertEqual(get_or({"zero": 0}, "zero", 99), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
