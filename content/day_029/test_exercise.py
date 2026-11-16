"""Day 29 判题测试 —— 不要修改这个文件，改 exercise.py。"""

import unittest

from exercise import average, chunk, is_perfect


class TestAverage(unittest.TestCase):
    def test_普通平均(self):
        self.assertEqual(average([1, 2, 3]), 2.0)

    def test_空列表不能崩(self):
        self.assertEqual(average([]), 0.0)

    def test_单个元素(self):
        self.assertEqual(average([2]), 2.0)

    def test_保留两位小数(self):
        self.assertEqual(average([1, 2]), 1.5)

    def test_除不尽(self):
        self.assertEqual(average([1, 1, 2]), 1.33)


class TestChunk(unittest.TestCase):
    def test_除不尽时最后一组要保留(self):
        self.assertEqual(chunk([1, 2, 3, 4, 5], 2), [[1, 2], [3, 4], [5]])

    def test_正好整除(self):
        self.assertEqual(chunk([1, 2, 3, 4], 2), [[1, 2], [3, 4]])

    def test_块比列表还长(self):
        self.assertEqual(chunk([1, 2, 3], 5), [[1, 2, 3]])

    def test_空列表(self):
        self.assertEqual(chunk([], 2), [])

    def test_n为零要报错(self):
        with self.assertRaises(ValueError):
            chunk([1, 2], 0)

    def test_n为负要报错(self):
        with self.assertRaises(ValueError):
            chunk([1, 2], -1)


class TestIsPerfect(unittest.TestCase):
    def test_六是完美数(self):
        self.assertTrue(is_perfect(6))

    def test_二十八是完美数(self):
        self.assertTrue(is_perfect(28))

    def test_十二不是(self):
        self.assertFalse(is_perfect(12))

    def test_一不是完美数(self):
        self.assertFalse(is_perfect(1))

    def test_零不是完美数(self):
        self.assertFalse(is_perfect(0))

    def test_七不是(self):
        self.assertFalse(is_perfect(7))

    def test_四百九十六是(self):
        self.assertTrue(is_perfect(496))


if __name__ == "__main__":
    unittest.main(verbosity=2)
