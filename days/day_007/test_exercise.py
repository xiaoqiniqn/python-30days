"""Day 07 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import factorial, sum_to, times_table


class TestSumTo(unittest.TestCase):
    def test_五(self):
        self.assertEqual(sum_to(5), 15)

    def test_一(self):
        self.assertEqual(sum_to(1), 1)

    def test_零(self):
        self.assertEqual(sum_to(0), 0)

    def test_负数(self):
        self.assertEqual(sum_to(-10), 0)

    def test_一百(self):
        self.assertEqual(sum_to(100), 5050)


class TestFactorial(unittest.TestCase):
    def test_零的阶乘是一(self):
        self.assertEqual(factorial(0), 1)

    def test_一(self):
        self.assertEqual(factorial(1), 1)

    def test_五(self):
        self.assertEqual(factorial(5), 120)

    def test_十(self):
        self.assertEqual(factorial(10), 3628800)


class TestTimesTable(unittest.TestCase):
    def test_三的口诀(self):
        self.assertEqual(times_table(3), ["3 x 1 = 3", "3 x 2 = 6", "3 x 3 = 9"])

    def test_行数等于n(self):
        self.assertEqual(len(times_table(9)), 9)

    def test_第一行格式(self):
        self.assertEqual(times_table(7)[0], "7 x 1 = 7")

    def test_返回的是列表(self):
        self.assertIsInstance(times_table(2), list)

    def test_元素都是字符串(self):
        for row in times_table(4):
            self.assertIsInstance(row, str)


if __name__ == "__main__":
    unittest.main(verbosity=2)
