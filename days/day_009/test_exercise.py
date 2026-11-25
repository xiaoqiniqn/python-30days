"""Day 09 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import count_primes, multiplication_grid, triangle


class TestTriangle(unittest.TestCase):
    def test_零行是空字符串(self):
        self.assertEqual(triangle(0), "")

    def test_一行(self):
        self.assertEqual(triangle(1), "*")

    def test_三行(self):
        self.assertEqual(triangle(3), "*\n**\n***")

    def test_五行有五行(self):
        self.assertEqual(len(triangle(5).split("\n")), 5)

    def test_最后一行最长(self):
        lines = triangle(4).split("\n")
        self.assertEqual(len(lines[-1]), 4)


class TestMultiplicationGrid(unittest.TestCase):
    def test_二阶(self):
        self.assertEqual(multiplication_grid(2), [[1, 2], [2, 4]])

    def test_三阶(self):
        self.assertEqual(
            multiplication_grid(3), [[1, 2, 3], [2, 4, 6], [3, 6, 9]]
        )

    def test_行列数都等于n(self):
        grid = multiplication_grid(4)
        self.assertEqual(len(grid), 4)
        for row in grid:
            self.assertEqual(len(row), 4)

    def test_每行是独立的列表(self):
        grid = multiplication_grid(3)
        grid[0][0] = 999
        self.assertEqual(grid[1][0], 2, "所有行共用了同一个列表")


class TestCountPrimes(unittest.TestCase):
    def test_十以内有四个(self):
        self.assertEqual(count_primes(10), 4)

    def test_一以内没有质数(self):
        self.assertEqual(count_primes(1), 0)

    def test_二是最小质数(self):
        self.assertEqual(count_primes(2), 1)

    def test_一百以内有二十五个(self):
        self.assertEqual(count_primes(100), 25)


if __name__ == "__main__":
    unittest.main(verbosity=2)
