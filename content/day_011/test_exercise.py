"""Day 11 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import rotate, second_largest, sum_positive


class TestSecondLargest(unittest.TestCase):
    def test_普通情况(self):
        self.assertEqual(second_largest([3, 1, 4, 1, 5]), 4)

    def test_重复值不影响(self):
        self.assertEqual(second_largest([5, 5, 3]), 3)

    def test_只有一个不同值返回None(self):
        self.assertIsNone(second_largest([5, 5]))

    def test_两个元素(self):
        self.assertEqual(second_largest([1, 2]), 1)

    def test_空列表(self):
        self.assertIsNone(second_largest([]))

    def test_全是负数(self):
        self.assertEqual(second_largest([-1, -2, -3]), -2)


class TestRotate(unittest.TestCase):
    def test_右移两位(self):
        self.assertEqual(rotate([1, 2, 3, 4, 5], 2), [4, 5, 1, 2, 3])

    def test_不移(self):
        self.assertEqual(rotate([1, 2, 3], 0), [1, 2, 3])

    def test_超过长度(self):
        self.assertEqual(rotate([1, 2], 5), [2, 1])

    def test_空列表(self):
        self.assertEqual(rotate([], 3), [])

    def test_不能修改原列表(self):
        original = [1, 2, 3]
        rotate(original, 1)
        self.assertEqual(original, [1, 2, 3])


class TestSumPositive(unittest.TestCase):
    def test_混合(self):
        self.assertEqual(sum_positive([1, -2, 3]), 4)

    def test_空列表(self):
        self.assertEqual(sum_positive([]), 0)

    def test_全是负数(self):
        self.assertEqual(sum_positive([-1, -2]), 0)

    def test_零不算正数(self):
        self.assertEqual(sum_positive([0, 0]), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
