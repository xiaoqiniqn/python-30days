"""Day 04 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import grade, is_even, max_of_three


class TestGrade(unittest.TestCase):
    def test_高分(self):
        self.assertEqual(grade(95), "A")

    def test_九十分是A(self):
        self.assertEqual(grade(90), "A")

    def test_八十九是B(self):
        self.assertEqual(grade(89), "B")

    def test_八十分是B(self):
        self.assertEqual(grade(80), "B")

    def test_七十二是C(self):
        self.assertEqual(grade(72), "C")

    def test_六十是D(self):
        self.assertEqual(grade(60), "D")

    def test_五十九是F(self):
        self.assertEqual(grade(59), "F")

    def test_零分是F(self):
        self.assertEqual(grade(0), "F")

    def test_负分非法(self):
        self.assertEqual(grade(-1), "invalid")

    def test_超过一百非法(self):
        self.assertEqual(grade(101), "invalid")

    def test_一百是A(self):
        self.assertEqual(grade(100), "A")


class TestMaxOfThree(unittest.TestCase):
    def test_中间的数最大(self):
        self.assertEqual(max_of_three(3, 9, 5), 9)

    def test_第一个最大(self):
        self.assertEqual(max_of_three(10, 2, 3), 10)

    def test_第三个最大(self):
        self.assertEqual(max_of_three(1, 2, 30), 30)

    def test_全是负数(self):
        self.assertEqual(max_of_three(-1, -5, -3), -1)

    def test_有相等的(self):
        self.assertEqual(max_of_three(7, 7, 2), 7)

    def test_全相等(self):
        self.assertEqual(max_of_three(4, 4, 4), 4)


class TestIsEven(unittest.TestCase):
    def test_四是偶数(self):
        self.assertTrue(is_even(4))

    def test_七是奇数(self):
        self.assertFalse(is_even(7))

    def test_零是偶数(self):
        self.assertTrue(is_even(0))

    def test_负偶数是偶数(self):
        self.assertTrue(is_even(-2))


if __name__ == "__main__":
    unittest.main(verbosity=2)
