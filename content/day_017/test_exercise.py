"""Day 17 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import apply_all, make_multiplier, stats


class TestApplyAll(unittest.TestCase):
    def test_乘二(self):
        self.assertEqual(apply_all(lambda x: x * 2, [1, 2, 3]), [2, 4, 6])

    def test_用内置函数当参数(self):
        self.assertEqual(apply_all(str, [1, 2]), ["1", "2"])

    def test_空列表(self):
        self.assertEqual(apply_all(len, []), [])

    def test_函数返回不同类型(self):
        self.assertEqual(apply_all(len, ["ab", "c"]), [2, 1])


class TestStats(unittest.TestCase):
    def test_三个数(self):
        self.assertEqual(
            stats(1, 2, 3), {"count": 3, "min": 1, "max": 3, "avg": 2.0}
        )

    def test_一个数(self):
        self.assertEqual(stats(5), {"count": 1, "min": 5, "max": 5, "avg": 5.0})

    def test_没传参数(self):
        self.assertEqual(stats(), {"count": 0})

    def test_平均值保留两位(self):
        self.assertEqual(stats(1, 2)["avg"], 1.5)

    def test_全负数(self):
        result = stats(-3, -1, -2)
        self.assertEqual(result["min"], -3)
        self.assertEqual(result["max"], -1)
        self.assertEqual(result["avg"], -2.0)


class TestMakeMultiplier(unittest.TestCase):
    def test_乘以三(self):
        self.assertEqual(make_multiplier(3)(4), 12)

    def test_乘以零(self):
        self.assertEqual(make_multiplier(2)(0), 0)

    def test_返回的是函数(self):
        self.assertTrue(callable(make_multiplier(5)))

    def test_两个闭包互不影响(self):
        double = make_multiplier(2)
        triple = make_multiplier(3)
        self.assertEqual(double(10), 20)
        self.assertEqual(triple(10), 30)


if __name__ == "__main__":
    unittest.main(verbosity=2)
