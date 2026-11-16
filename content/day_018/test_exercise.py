"""Day 18 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import retry, safe_divide, safe_int


class TestSafeInt(unittest.TestCase):
    def test_普通数字(self):
        self.assertEqual(safe_int("42", 0), 42)

    def test_两端有空格(self):
        self.assertEqual(safe_int(" 9 ", 0), 9)

    def test_不是数字(self):
        self.assertEqual(safe_int("abc", -1), -1)

    def test_空字符串(self):
        self.assertEqual(safe_int("", 0), 0)

    def test_None(self):
        self.assertEqual(safe_int(None, 7), 7)

    def test_浮点字符串(self):
        self.assertEqual(safe_int("3.5", 0), 0)


class TestSafeDivide(unittest.TestCase):
    def test_正常相除(self):
        self.assertEqual(safe_divide(6, 3), 2.0)

    def test_除零(self):
        self.assertIsNone(safe_divide(1, 0))

    def test_类型错误(self):
        self.assertIsNone(safe_divide("a", 2))

    def test_零做被除数(self):
        self.assertEqual(safe_divide(0, 5), 0.0)


class TestRetry(unittest.TestCase):
    def test_第二次成功(self):
        calls = []

        def flaky():
            calls.append(1)
            if len(calls) < 2:
                raise ValueError("还没好")
            return "ok"

        self.assertEqual(retry(flaky, 5), "ok")
        self.assertEqual(len(calls), 2)

    def test_第一次就成功只调用一次(self):
        calls = []

        def good():
            calls.append(1)
            return 42

        self.assertEqual(retry(good, 5), 42)
        self.assertEqual(len(calls), 1)

    def test_全部失败会抛出异常(self):
        calls = []

        def bad():
            calls.append(1)
            raise ValueError("永远失败")

        with self.assertRaises(ValueError):
            retry(bad, 3)
        self.assertEqual(len(calls), 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
