"""Day 30 判题测试 —— 不要修改这个文件。"""

import shutil
import unittest
from pathlib import Path

from exercise import TodoList


class TestAddAndPending(unittest.TestCase):
    def test_新清单是空的(self):
        self.assertEqual(TodoList().tasks, [])

    def test_add返回下标(self):
        todo = TodoList()
        self.assertEqual(todo.add("a"), 0)
        self.assertEqual(todo.add("b"), 1)

    def test_pending保持顺序(self):
        todo = TodoList()
        todo.add("a")
        todo.add("b")
        self.assertEqual(todo.pending(), ["a", "b"])

    def test_空清单的pending(self):
        self.assertEqual(TodoList().pending(), [])


class TestComplete(unittest.TestCase):
    def test_完成后不再pending(self):
        todo = TodoList()
        todo.add("a")
        todo.add("b")
        todo.complete(0)
        self.assertEqual(todo.pending(), ["b"])

    def test_done_count(self):
        todo = TodoList()
        todo.add("a")
        todo.add("b")
        todo.complete(0)
        self.assertEqual(todo.done_count(), 1)

    def test_没完成时是零(self):
        todo = TodoList()
        todo.add("a")
        self.assertEqual(todo.done_count(), 0)

    def test_越界报错(self):
        todo = TodoList()
        todo.add("a")
        with self.assertRaises(IndexError):
            todo.complete(99)


class TestRemove(unittest.TestCase):
    def test_删除后pending变化(self):
        todo = TodoList()
        todo.add("a")
        todo.add("b")
        todo.remove(0)
        self.assertEqual(todo.pending(), ["b"])

    def test_删除已完成的任务(self):
        todo = TodoList()
        todo.add("a")
        todo.add("b")
        todo.complete(0)
        todo.remove(0)
        self.assertEqual(todo.done_count(), 0)

    def test_越界报错(self):
        with self.assertRaises(IndexError):
            TodoList().remove(0)

    def test_删到空(self):
        todo = TodoList()
        todo.add("a")
        todo.remove(0)
        self.assertEqual(todo.pending(), [])


class TestSaveLoad(unittest.TestCase):
    def setUp(self):
        self.dir = Path("_tmp_todo")
        if self.dir.exists():
            shutil.rmtree(self.dir)
        self.dir.mkdir()
        self.path = self.dir / "todo.json"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)

    def test_存盘再读回来(self):
        todo = TodoList()
        todo.add("买牛奶")
        todo.add("写代码")
        todo.complete(1)
        todo.save(self.path)

        again = TodoList.load(self.path)
        self.assertEqual(again.pending(), ["买牛奶"])
        self.assertEqual(again.done_count(), 1)

    def test_load返回TodoList(self):
        todo = TodoList()
        todo.save(self.path)
        self.assertIsInstance(TodoList.load(self.path), TodoList)

    def test_空清单存读(self):
        TodoList().save(self.path)
        self.assertEqual(TodoList.load(self.path).pending(), [])

    def test_中文不转义(self):
        todo = TodoList()
        todo.add("中文标题")
        todo.save(self.path)
        raw = self.path.read_text(encoding="utf-8")
        self.assertIn("中文标题", raw)
        self.assertNotIn("\\u", raw)

    def test_存两份互不影响(self):
        a = TodoList()
        a.add("x")
        a.save(self.path)
        b = TodoList.load(self.path)
        b.add("y")
        self.assertEqual(a.pending(), ["x"])
        self.assertEqual(b.pending(), ["x", "y"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
