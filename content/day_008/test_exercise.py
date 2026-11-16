"""Day 08 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import collatz_steps, count_digits, first_divisor


class TestCountDigits(unittest.TestCase):
    def test_零有一位(self):
        self.assertEqual(count_digits(0), 1)

    def test_个位数(self):
        self.assertEqual(count_digits(7), 1)

    def test_三位数(self):
        self.assertEqual(count_digits(123), 3)

    def test_负数的位数(self):
        self.assertEqual(count_digits(-456), 3)

    def test_大数(self):
        self.assertEqual(count_digits(1_000_000), 7)


class TestCollatzSteps(unittest.TestCase):
    def test_一开始就是1(self):
        self.assertEqual(collatz_steps(1), 0)

    def test_六要八步(self):
        self.assertEqual(collatz_steps(6), 8)

    def test_二十七要一百一十一步(self):
        self.assertEqual(collatz_steps(27), 111)

    def test_是整数(self):
        self.assertIsInstance(collatz_steps(3), int)


class TestFirstDivisor(unittest.TestCase):
    def test_偶数最先被2整除(self):
        self.assertEqual(first_divisor(12), 2)

    def test_九的最小因数是三(self):
        self.assertEqual(first_divisor(9), 3)

    def test_质数返回自己(self):
        self.assertEqual(first_divisor(7), 7)

    def test_二十五(self):
        self.assertEqual(first_divisor(25), 5)

    def test_一返回一(self):
        self.assertEqual(first_divisor(1), 1)

    def test_零返回零(self):
        self.assertEqual(first_divisor(0), 0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
