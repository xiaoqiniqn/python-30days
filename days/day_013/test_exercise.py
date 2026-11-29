"""Day 13 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import evens, flatten, sort_by_len


class TestEvens(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(evens([1, 2, 3, 4]), [2, 4])

    def test_空列表(self):
        self.assertEqual(evens([]), [])

    def test_没有偶数(self):
        self.assertEqual(evens([1, 3, 5]), [])

    def test_保持原顺序(self):
        self.assertEqual(evens([8, 3, 2, 9, 4]), [8, 2, 4])

    def test_零是偶数(self):
        self.assertEqual(evens([0, 1]), [0])

    def test_返回新列表(self):
        source = [1, 2]
        result = evens(source)
        self.assertIsNot(result, source)


class TestSortByLen(unittest.TestCase):
    def test_长度不同(self):
        self.assertEqual(sort_by_len(["bb", "a", "ccc"]), ["a", "bb", "ccc"])

    def test_长度相同保持原顺序(self):
        self.assertEqual(sort_by_len(["ab", "a", "cd"]), ["a", "ab", "cd"])

    def test_空列表(self):
        self.assertEqual(sort_by_len([]), [])

    def test_不修改原列表(self):
        original = ["ccc", "a"]
        sort_by_len(original)
        self.assertEqual(original, ["ccc", "a"])


class TestFlatten(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(flatten([[1, 2], [3], [], [4, 5]]), [1, 2, 3, 4, 5])

    def test_空列表(self):
        self.assertEqual(flatten([]), [])

    def test_全是空行(self):
        self.assertEqual(flatten([[], []]), [])

    def test_单层(self):
        self.assertEqual(flatten([[1, 2, 3]]), [1, 2, 3])


if __name__ == "__main__":
    unittest.main(verbosity=2)
