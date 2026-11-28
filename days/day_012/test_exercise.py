"""Day 12 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import dedupe_keep_order, is_anagram, run_length_encode


class TestRunLengthEncode(unittest.TestCase):
    def test_两种字符(self):
        self.assertEqual(run_length_encode("aabbbbcc"), "a2b4c2")

    def test_全不重复(self):
        self.assertEqual(run_length_encode("abc"), "a1b1c1")

    def test_全相同(self):
        self.assertEqual(run_length_encode("aaa"), "a3")

    def test_空字符串(self):
        self.assertEqual(run_length_encode(""), "")

    def test_单字符(self):
        self.assertEqual(run_length_encode("z"), "z1")

    def test_结尾是单独一组(self):
        self.assertEqual(run_length_encode("aab"), "a2b1")


class TestIsAnagram(unittest.TestCase):
    def test_经典例子(self):
        self.assertTrue(is_anagram("listen", "silent"))

    def test_忽略大小写和空格(self):
        self.assertTrue(is_anagram("Dormitory", "dirty room"))

    def test_长度不同(self):
        self.assertFalse(is_anagram("ab", "abc"))

    def test_两个空串(self):
        self.assertTrue(is_anagram("", ""))

    def test_字母相同次数不同(self):
        self.assertFalse(is_anagram("aab", "abb"))


class TestDedupeKeepOrder(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(dedupe_keep_order([1, 2, 1, 3, 2]), [1, 2, 3])

    def test_空列表(self):
        self.assertEqual(dedupe_keep_order([]), [])

    def test_区分大小写(self):
        self.assertEqual(dedupe_keep_order(["a", "A"]), ["a", "A"])

    def test_不能修改原列表(self):
        original = [1, 1, 2]
        dedupe_keep_order(original)
        self.assertEqual(original, [1, 1, 2])

    def test_保持顺序(self):
        self.assertEqual(dedupe_keep_order([3, 1, 3, 1, 2]), [3, 1, 2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
