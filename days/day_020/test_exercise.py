"""Day 20 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import days_between, roll_dice, shuffle_with_seed


class TestRollDice(unittest.TestCase):
    def test_长度正确(self):
        self.assertEqual(len(roll_dice(42, 5)), 5)

    def test_点数在1到6之间(self):
        for value in roll_dice(7, 50):
            self.assertIn(value, [1, 2, 3, 4, 5, 6])

    def test_同一seed结果相同(self):
        self.assertEqual(roll_dice(42, 5), roll_dice(42, 5))

    def test_不同seed通常不同(self):
        self.assertNotEqual(roll_dice(1, 10), roll_dice(2, 10))

    def test_零次(self):
        self.assertEqual(roll_dice(42, 0), [])

    def test_是整数列表(self):
        result = roll_dice(3, 2)
        self.assertIsInstance(result, list)
        self.assertIsInstance(result[0], int)


class TestShuffleWithSeed(unittest.TestCase):
    def test_元素没丢(self):
        xs = [1, 2, 3, 4, 5]
        self.assertEqual(sorted(shuffle_with_seed(7, xs)), [1, 2, 3, 4, 5])

    def test_同一seed结果相同(self):
        self.assertEqual(
            shuffle_with_seed(11, [1, 2, 3, 4, 5]), shuffle_with_seed(11, [1, 2, 3, 4, 5])
        )

    def test_不修改原列表(self):
        xs = [1, 2, 3, 4, 5]
        shuffle_with_seed(7, xs)
        self.assertEqual(xs, [1, 2, 3, 4, 5])

    def test_返回的是新列表(self):
        xs = [1, 2, 3]
        self.assertIsNot(shuffle_with_seed(5, xs), xs)

    def test_空列表(self):
        self.assertEqual(shuffle_with_seed(1, []), [])


class TestDaysBetween(unittest.TestCase):
    def test_同月(self):
        self.assertEqual(days_between("2026-01-01", "2026-01-31"), 30)

    def test_反向为负(self):
        self.assertEqual(days_between("2026-01-31", "2026-01-01"), -30)

    def test_同一天是零(self):
        self.assertEqual(days_between("2026-05-05", "2026-05-05"), 0)

    def test_跨闰年二月(self):
        self.assertEqual(days_between("2024-02-28", "2024-03-01"), 2)

    def test_平年二月(self):
        self.assertEqual(days_between("2025-02-28", "2025-03-01"), 1)

    def test_跨年(self):
        self.assertEqual(days_between("2025-12-31", "2026-01-01"), 1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
