"""Day 16 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import common, count_pairs, unique_in_order


class TestCommon(unittest.TestCase):
    def test_普通交集(self):
        self.assertEqual(common([1, 2, 3], [2, 3, 4]), [2, 3])

    def test_重复元素只出现一次(self):
        self.assertEqual(common([1, 1], [1, 1]), [1])

    def test_没有交集(self):
        self.assertEqual(common([], [1]), [])

    def test_结果升序(self):
        self.assertEqual(common([5, 1, 3], [3, 5, 1]), [1, 3, 5])

    def test_返回列表(self):
        self.assertIsInstance(common([1], [1]), list)


class TestUniqueInOrder(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(unique_in_order([1, 2, 1, 3]), [1, 2, 3])

    def test_空列表(self):
        self.assertEqual(unique_in_order([]), [])

    def test_保持首次出现顺序(self):
        self.assertEqual(unique_in_order([3, 1, 3, 2, 1]), [3, 1, 2])

    def test_全是重复(self):
        self.assertEqual(unique_in_order(["a", "a", "a"]), ["a"])


class TestCountPairs(unittest.TestCase):
    def test_两对(self):
        self.assertEqual(count_pairs([1, 2, 3, 4, 5], 5), 2)

    def test_三个一凑二(self):
        self.assertEqual(count_pairs([1, 1, 1], 2), 3)

    def test_空列表(self):
        self.assertEqual(count_pairs([], 5), 0)

    def test_没有满足的(self):
        self.assertEqual(count_pairs([1, 2], 100), 0)

    def test_同一对不能数两次(self):
        self.assertEqual(count_pairs([2, 2], 4), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
