"""Day 21 判题测试 —— 不要修改这个文件。"""

import types
import unittest

from exercise import running_total, squares, take


class TestSquares(unittest.TestCase):
    def test_三个平方(self):
        self.assertEqual(list(squares(3)), [1, 4, 9])

    def test_零(self):
        self.assertEqual(list(squares(0)), [])

    def test_必须是生成器(self):
        self.assertIsInstance(squares(3), types.GeneratorType)

    def test_可以逐个取(self):
        g = squares(3)
        self.assertEqual(next(g), 1)
        self.assertEqual(next(g), 4)
        self.assertEqual(next(g), 9)

    def test_配合sum使用(self):
        self.assertEqual(sum(squares(4)), 30)


class TestTake(unittest.TestCase):
    def test_从生成器里取三个(self):
        self.assertEqual(take(squares(100), 3), [1, 4, 9])

    def test_不够就全给(self):
        self.assertEqual(take([1, 2], 5), [1, 2])

    def test_空的可迭代对象(self):
        self.assertEqual(take([], 3), [])

    def test_取零个(self):
        self.assertEqual(take([1, 2, 3], 0), [])

    def test_对无限生成器也能返回(self):
        def naturals():
            i = 0
            while True:
                yield i
                i += 1

        self.assertEqual(take(naturals(), 4), [0, 1, 2, 3])


class TestRunningTotal(unittest.TestCase):
    def test_前缀和(self):
        self.assertEqual(list(running_total([1, 2, 3])), [1, 3, 6])

    def test_单个元素(self):
        self.assertEqual(list(running_total([5])), [5])

    def test_空列表(self):
        self.assertEqual(list(running_total([])), [])

    def test_必须是生成器(self):
        self.assertIsInstance(running_total([1]), types.GeneratorType)

    def test_有负数(self):
        self.assertEqual(list(running_total([10, -3, -7])), [10, 7, 0])


if __name__ == "__main__":
    unittest.main(verbosity=2)
