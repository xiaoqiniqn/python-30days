"""Day 22 判题测试 —— 不要修改这个文件。"""

import contextlib
import io
import unittest

from exercise import build_parser, main


def quiet_main(argv):
    """跑 main，同时把 argparse 往 stderr 打的用法信息吃掉。"""
    with contextlib.redirect_stderr(io.StringIO()):
        return main(argv)


class TestBuildParser(unittest.TestCase):
    def test_能解析基本参数(self):
        args = build_parser().parse_args(["Ada"])
        self.assertEqual(args.name, "Ada")

    def test_times默认是1(self):
        args = build_parser().parse_args(["Ada"])
        self.assertEqual(args.times, 1)

    def test_times支持短写(self):
        args = build_parser().parse_args(["Ada", "-n", "3"])
        self.assertEqual(args.times, 3)

    def test_times支持长写(self):
        args = build_parser().parse_args(["Ada", "--times", "4"])
        self.assertEqual(args.times, 4)

    def test_times会被转成int(self):
        args = build_parser().parse_args(["Ada", "-n", "2"])
        self.assertIsInstance(args.times, int)

    def test_shout默认为False(self):
        args = build_parser().parse_args(["Ada"])
        self.assertFalse(args.shout)

    def test_shout打开(self):
        args = build_parser().parse_args(["Ada", "--shout"])
        self.assertTrue(args.shout)


class TestMain(unittest.TestCase):
    def test_最简调用(self):
        self.assertEqual(main(["Ada"]), ["Hello, Ada!"])

    def test_重复两次(self):
        self.assertEqual(main(["Ada", "-n", "2"]), ["Hello, Ada!", "Hello, Ada!"])

    def test_全大写(self):
        self.assertEqual(main(["Bob", "--shout"]), ["HELLO, BOB!"])

    def test_大写加重复(self):
        self.assertEqual(main(["Bob", "--shout", "-n", "2"]), ["HELLO, BOB!", "HELLO, BOB!"])

    def test_零次(self):
        self.assertEqual(main(["Ada", "--times", "0"]), [])

    def test_中文名字(self):
        self.assertEqual(main(["小明"]), ["Hello, 小明!"])


class TestMissingArg(unittest.TestCase):
    def test_不给名字会退出(self):
        with self.assertRaises(SystemExit):
            quiet_main([])

    def test_times不是数字会退出(self):
        with self.assertRaises(SystemExit):
            quiet_main(["Ada", "-n", "abc"])


if __name__ == "__main__":
    unittest.main(verbosity=2)
