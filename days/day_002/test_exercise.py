"""Day 02 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import circle_area, split_bill, to_seconds


class TestCircleArea(unittest.TestCase):
    def test_半径1(self):
        self.assertEqual(circle_area(1), 3.14)

    def test_半径2(self):
        self.assertEqual(circle_area(2), 12.57)

    def test_半径10(self):
        self.assertEqual(circle_area(10), 314.16)

    def test_结果是数字(self):
        self.assertIsInstance(circle_area(3), float)


class TestSplitBill(unittest.TestCase):
    def test_一百块三个人(self):
        self.assertEqual(split_bill(100, 3), 33.33)

    def test_九十块四个人(self):
        self.assertEqual(split_bill(90, 4), 22.5)

    def test_除以1还是自己(self):
        self.assertEqual(split_bill(66.6, 1), 66.6)

    def test_不能被整除时不能丢掉小数(self):
        self.assertNotEqual(split_bill(100, 3), 33)


class TestToSeconds(unittest.TestCase):
    def test_一小时两分三秒(self):
        self.assertEqual(to_seconds(1, 2, 3), 3723)

    def test_只有五秒(self):
        self.assertEqual(to_seconds(0, 0, 5), 5)

    def test_一小时整(self):
        self.assertEqual(to_seconds(1, 0, 0), 3600)


if __name__ == "__main__":
    unittest.main(verbosity=2)
