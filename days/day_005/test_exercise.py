"""Day 05 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import can_drive, is_leap, sign


class TestIsLeap(unittest.TestCase):
    def test_普通闰年(self):
        self.assertTrue(is_leap(2024))

    def test_能被100整除不是闰年(self):
        self.assertFalse(is_leap(1900))

    def test_能被400整除是闰年(self):
        self.assertTrue(is_leap(2000))

    def test_平年(self):
        self.assertFalse(is_leap(2023))

    def test_零年(self):
        self.assertTrue(is_leap(0), "0 能被 400 整除")

    def test_返回布尔值(self):
        self.assertIsInstance(is_leap(2024), bool)


class TestCanDrive(unittest.TestCase):
    def test_刚好十八有驾照(self):
        self.assertTrue(can_drive(18, True))

    def test_差一岁(self):
        self.assertFalse(can_drive(17, True))

    def test_成年但没驾照(self):
        self.assertFalse(can_drive(30, False))

    def test_都没到(self):
        self.assertFalse(can_drive(10, False))


class TestSign(unittest.TestCase):
    def test_负数(self):
        self.assertEqual(sign(-5), -1)

    def test_零(self):
        self.assertEqual(sign(0), 0)

    def test_正数(self):
        self.assertEqual(sign(3), 1)

    def test_小数也能判断(self):
        self.assertEqual(sign(-0.1), -1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
