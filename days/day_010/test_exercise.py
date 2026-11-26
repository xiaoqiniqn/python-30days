"""Day 10 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import count_words, initials, normalize


class TestNormalize(unittest.TestCase):
    def test_多余空格(self):
        self.assertEqual(normalize("  Hello   World  "), "hello world")

    def test_制表符和换行(self):
        self.assertEqual(normalize("A\tB\n C"), "a b c")

    def test_空字符串(self):
        self.assertEqual(normalize(""), "")

    def test_全是空白(self):
        self.assertEqual(normalize("   \t\n "), "")

    def test_已经干净的字符串(self):
        self.assertEqual(normalize("abc"), "abc")


class TestCountWords(unittest.TestCase):
    def test_三个词(self):
        self.assertEqual(count_words("one two three"), 3)

    def test_全是空白(self):
        self.assertEqual(count_words("   "), 0)

    def test_空串(self):
        self.assertEqual(count_words(""), 0)

    def test_多个空格(self):
        self.assertEqual(count_words("Hello,   world!"), 2)


class TestInitials(unittest.TestCase):
    def test_两个词(self):
        self.assertEqual(initials("Ada Lovelace"), "A.L.")

    def test_三个词(self):
        self.assertEqual(initials("Grace Brewster Hopper"), "G.B.H.")

    def test_单个词(self):
        self.assertEqual(initials("ada"), "A.")

    def test_空字符串(self):
        self.assertEqual(initials(""), "")

    def test_多余空格不影响(self):
        self.assertEqual(initials("  alan   turing "), "A.T.")


if __name__ == "__main__":
    unittest.main(verbosity=2)
