"""Day 03 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import celsius_to_fahrenheit, format_price, parse_int


class TestParseInt(unittest.TestCase):
    def test_普通数字(self):
        self.assertEqual(parse_int("42"), 42)

    def test_两端有空格(self):
        self.assertEqual(parse_int(" 7 "), 7)

    def test_负数(self):
        self.assertEqual(parse_int("-3"), -3)

    def test_带换行(self):
        self.assertEqual(parse_int("123\n"), 123)

    def test_不是数字要报错(self):
        with self.assertRaises(ValueError):
            parse_int("abc")

    def test_空字符串要报错(self):
        with self.assertRaises(ValueError):
            parse_int("")

    def test_返回的必须是整数类型(self):
        self.assertIsInstance(parse_int("8"), int)


class TestCelsiusToFahrenheit(unittest.TestCase):
    def test_零度(self):
        self.assertEqual(celsius_to_fahrenheit(0), 32.0)

    def test_一百度(self):
        self.assertEqual(celsius_to_fahrenheit(100), 212.0)

    def test_体温(self):
        self.assertEqual(celsius_to_fahrenheit(37), 98.6)

    def test_零下四十度时两个刻度相同(self):
        self.assertEqual(celsius_to_fahrenheit(-40), -40.0)


class TestFormatPrice(unittest.TestCase):
    def test_三位五(self):
        self.assertEqual(format_price(3.5), "¥3.50")

    def test_四舍五入(self):
        self.assertEqual(format_price(1234.567), "¥1234.57")

    def test_零(self):
        self.assertEqual(format_price(0), "¥0.00")

    def test_必须是字符串(self):
        self.assertIsInstance(format_price(1), str)


if __name__ == "__main__":
    unittest.main(verbosity=2)
