"""Day 28 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import Task, pending, progress


class TestTask(unittest.TestCase):
    def test_默认未完成(self):
        self.assertFalse(Task("写作业").done)

    def test_默认标题(self):
        self.assertEqual(Task("写作业").title, "写作业")

    def test_可以指定完成状态(self):
        self.assertTrue(Task("写作业", True).done)

    def test_complete会改状态(self):
        t = Task("写作业")
        t.complete()
        self.assertTrue(t.done)

    def test_label未完成(self):
        self.assertEqual(Task("写作业").label(), "[ ] 写作业")

    def test_label已完成(self):
        self.assertEqual(Task("写作业", True).label(), "[x] 写作业")

    def test_同字段的实例相等(self):
        self.assertEqual(Task("a"), Task("a"))

    def test_不同字段不相等(self):
        self.assertNotEqual(Task("a"), Task("b"))


class TestProgress(unittest.TestCase):
    def test_一半完成(self):
        self.assertEqual(progress([Task("a", True), Task("b")]), 50.0)

    def test_全部完成(self):
        self.assertEqual(progress([Task("a", True)]), 100.0)

    def test_都没完成(self):
        self.assertEqual(progress([Task("a"), Task("b")]), 0.0)

    def test_空列表(self):
        self.assertEqual(progress([]), 0.0)

    def test_三分之一(self):
        self.assertEqual(progress([Task("a", True), Task("b"), Task("c")]), 33.3)

    def test_返回浮点数(self):
        self.assertIsInstance(progress([Task("a", True)]), float)


class TestPending(unittest.TestCase):
    def test_只返回未完成(self):
        self.assertEqual(pending([Task("a", True), Task("b"), Task("c")]), ["b", "c"])

    def test_空列表(self):
        self.assertEqual(pending([]), [])

    def test_全完成(self):
        self.assertEqual(pending([Task("a", True)]), [])

    def test_保持原顺序(self):
        self.assertEqual(pending([Task("z"), Task("a")]), ["z", "a"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
