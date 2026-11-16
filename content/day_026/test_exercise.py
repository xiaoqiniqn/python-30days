"""Day 26 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import Bag, Vector


class TestVectorInit(unittest.TestCase):
    def test_保存坐标(self):
        v = Vector(1, 2)
        self.assertEqual((v.x, v.y), (1, 2))


class TestVectorAdd(unittest.TestCase):
    def test_相加(self):
        self.assertEqual(Vector(1, 2) + Vector(3, 4), Vector(4, 6))

    def test_返回新对象(self):
        a = Vector(1, 1)
        b = Vector(2, 2)
        c = a + b
        self.assertIsNot(c, a)
        self.assertIsNot(c, b)

    def test_不改原对象(self):
        a = Vector(1, 1)
        b = Vector(2, 2)
        a + b
        self.assertEqual((a.x, a.y), (1, 1))

    def test_负数坐标(self):
        self.assertEqual(Vector(1, 1) + Vector(-1, -2), Vector(0, -1))


class TestVectorSub(unittest.TestCase):
    def test_相减(self):
        self.assertEqual(Vector(5, 5) - Vector(1, 2), Vector(4, 3))


class TestVectorEq(unittest.TestCase):
    def test_相等(self):
        self.assertEqual(Vector(1, 2), Vector(1, 2))

    def test_不相等(self):
        self.assertNotEqual(Vector(1, 2), Vector(2, 1))


class TestVectorRepr(unittest.TestCase):
    def test_repr格式(self):
        self.assertEqual(repr(Vector(1, 2)), "Vector(1, 2)")

    def test_浮点坐标(self):
        self.assertEqual(repr(Vector(1.5, -2)), "Vector(1.5, -2)")


class TestBag(unittest.TestCase):
    def test_长度(self):
        self.assertEqual(len(Bag([1, 2, 3])), 3)

    def test_空袋子(self):
        self.assertEqual(len(Bag([])), 0)

    def test_包含(self):
        self.assertIn(2, Bag([1, 2, 3]))

    def test_不包含(self):
        self.assertNotIn(9, Bag([1, 2, 3]))

    def test_相加(self):
        self.assertEqual(len(Bag([1]) + Bag([2, 3])), 3)

    def test_相加返回新袋子(self):
        a = Bag([1])
        b = Bag([2])
        self.assertIsNot(a + b, a)

    def test_相加不改原袋子(self):
        a = Bag([1])
        a + Bag([2])
        self.assertEqual(len(a), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
