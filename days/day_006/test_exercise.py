"""Day 06 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import clamp, fizzbuzz_str, is_palindrome


class TestClamp(unittest.TestCase):
    def test_区间内不变(self):
        self.assertEqual(clamp(5, 1, 10), 5)

    def test_太小抬到下限(self):
        self.assertEqual(clamp(-3, 0, 10), 0)

    def test_太大压到上限(self):
        self.assertEqual(clamp(99, 0, 10), 10)

    def test_正好在下限(self):
        self.assertEqual(clamp(0, 0, 10), 0)

    def test_正好在上限(self):
        self.assertEqual(clamp(10, 0, 10), 10)


class TestFizzBuzz(unittest.TestCase):
    def test_十五(self):
        self.assertEqual(fizzbuzz_str(15), "FizzBuzz")

    def test_三的倍数(self):
        self.assertEqual(fizzbuzz_str(3), "Fizz")

    def test_五的倍数(self):
        self.assertEqual(fizzbuzz_str(5), "Buzz")

    def test_都不是返回字符串(self):
        self.assertEqual(fizzbuzz_str(7), "7")

    def test_三十也是FizzBuzz(self):
        self.assertEqual(fizzbuzz_str(30), "FizzBuzz")

    def test_返回类型必须是str(self):
        self.assertIsInstance(fizzbuzz_str(2), str)


class TestIsPalindrome(unittest.TestCase):
    def test_简单回文(self):
        self.assertTrue(is_palindrome("racecar"))

    def test_大小写不影响(self):
        self.assertTrue(is_palindrome("Level"))

    def test_带空格(self):
        self.assertTrue(is_palindrome("Never odd or even"))

    def test_长句子(self):
        self.assertTrue(is_palindrome("A man a plan a canal Panama"))

    def test_不是回文(self):
        self.assertFalse(is_palindrome("hello"))

    def test_空字符串(self):
        self.assertTrue(is_palindrome(""))

    def test_两个不同字符(self):
        self.assertFalse(is_palindrome("ab"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
