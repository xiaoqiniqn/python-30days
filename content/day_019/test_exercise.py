"""Day 19 判题测试 —— 不要修改这个文件。"""

import shutil
import unittest
from pathlib import Path

from exercise import append_line, read_lines, write_lines


class FileTestCase(unittest.TestCase):
    def setUp(self):
        self.dir = Path("_tmp_files")
        if self.dir.exists():
            shutil.rmtree(self.dir)
        self.dir.mkdir()
        self.path = self.dir / "test.txt"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)


class TestWriteLines(FileTestCase):
    def test_写入两行(self):
        n = write_lines(self.path, ["x", "y"])
        self.assertEqual(n, 2)

    def test_文件内容正确(self):
        write_lines(self.path, ["x", "y"])
        content = self.path.read_text(encoding="utf-8")
        self.assertEqual(content, "x\ny\n")

    def test_空列表得到空文件(self):
        write_lines(self.path, [])
        self.assertEqual(self.path.read_text(encoding="utf-8"), "")

    def test_会覆盖旧内容(self):
        write_lines(self.path, ["old"])
        write_lines(self.path, ["new"])
        self.assertEqual(read_lines(self.path), ["new"])

    def test_支持中文(self):
        write_lines(self.path, ["你好", "世界"])
        self.assertEqual(read_lines(self.path), ["你好", "世界"])


class TestReadLines(FileTestCase):
    def test_读回列表(self):
        self.path.write_text("a\nb\n", encoding="utf-8")
        self.assertEqual(read_lines(self.path), ["a", "b"])

    def test_不带换行符(self):
        self.path.write_text("a\n", encoding="utf-8")
        self.assertEqual(read_lines(self.path), ["a"])

    def test_空文件(self):
        self.path.write_text("", encoding="utf-8")
        self.assertEqual(read_lines(self.path), [])

    def test_保留行首空格(self):
        self.path.write_text("    indented\n", encoding="utf-8")
        self.assertEqual(read_lines(self.path), ["    indented"])


class TestAppendLine(FileTestCase):
    def test_追加到末尾(self):
        self.path.write_text("a\n", encoding="utf-8")
        append_line(self.path, "b")
        self.assertEqual(read_lines(self.path), ["a", "b"])

    def test_文件不存在时创建(self):
        append_line(self.path, "first")
        self.assertEqual(read_lines(self.path), ["first"])

    def test_连续追加三次(self):
        append_line(self.path, "1")
        append_line(self.path, "2")
        append_line(self.path, "3")
        self.assertEqual(read_lines(self.path), ["1", "2", "3"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
