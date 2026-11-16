"""Day 15 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import group_by_length, top_n, total_price


class TestGroupByLength(unittest.TestCase):
    def test_两组(self):
        self.assertEqual(
            group_by_length(["cat", "hippo", "dog"]), {3: ["cat", "dog"], 5: ["hippo"]}
        )

    def test_空列表(self):
        self.assertEqual(group_by_length([]), {})

    def test_保持原顺序(self):
        self.assertEqual(group_by_length(["bb", "a", "cc"]), {2: ["bb", "cc"], 1: ["a"]})

    def test_键是整数(self):
        result = group_by_length(["abc"])
        self.assertIn(3, result)
        self.assertNotIn("3", result)


class TestTotalPrice(unittest.TestCase):
    def test_两项(self):
        cart = [{"price": 2.0, "qty": 3}, {"price": 1.5, "qty": 2}]
        self.assertEqual(total_price(cart), 9.0)

    def test_空购物车(self):
        self.assertEqual(total_price([]), 0)

    def test_浮点误差被四舍五入(self):
        self.assertEqual(total_price([{"price": 0.1, "qty": 3}]), 0.3)

    def test_数量为1(self):
        self.assertEqual(total_price([{"price": 99.99, "qty": 1}]), 99.99)


class TestTopN(unittest.TestCase):
    def test_前两名(self):
        self.assertEqual(top_n({"a": 3, "b": 5, "c": 1}, 2), ["b", "a"])

    def test_同分按字母序(self):
        self.assertEqual(top_n({"a": 1, "b": 1}, 1), ["a"])

    def test_n超过总数(self):
        self.assertEqual(top_n({"a": 1}, 5), ["a"])

    def test_n等于零(self):
        self.assertEqual(top_n({"a": 1}, 0), [])

    def test_返回键名而不是分数(self):
        self.assertEqual(top_n({"x": 10, "y": 20}, 1), ["y"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
