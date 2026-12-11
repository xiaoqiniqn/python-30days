"""Day 24 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import parse_log_line, summarize, to_csv


class TestParseLogLine(unittest.TestCase):
    def test_普通一行(self):
        self.assertEqual(
            parse_log_line("2026-11-17 ERROR 磁盘空间不足"),
            {"date": "2026-11-17", "level": "ERROR", "msg": "磁盘空间不足"},
        )

    def test_消息里有空格(self):
        self.assertEqual(
            parse_log_line("2026-11-17 ERROR 内存 占用 85%")["msg"], "内存 占用 85%"
        )

    def test_字段不足返回None(self):
        self.assertIsNone(parse_log_line("坏数据"))

    def test_空字符串(self):
        self.assertIsNone(parse_log_line(""))

    def test_字段刚好三个(self):
        self.assertEqual(
            parse_log_line("2026-01-01 INFO ok"),
            {"date": "2026-01-01", "level": "INFO", "msg": "ok"},
        )

    def test_级别被正确取出(self):
        self.assertEqual(parse_log_line("2026-01-01 WARNING 慢")["level"], "WARNING")


class TestSummarize(unittest.TestCase):
    def setUp(self):
        self.records = [
            {"date": "2026-11-17", "level": "ERROR", "msg": "a"},
            {"date": "2026-11-16", "level": "INFO", "msg": "b"},
            {"date": "2026-11-17", "level": "ERROR", "msg": "c"},
        ]

    def test_总数(self):
        self.assertEqual(summarize(self.records)["total"], 3)

    def test_按级别计数(self):
        self.assertEqual(summarize(self.records)["by_level"], {"ERROR": 2, "INFO": 1})

    def test_最早日期(self):
        self.assertEqual(summarize(self.records)["first_date"], "2026-11-16")

    def test_空列表(self):
        self.assertEqual(summarize([]), {"total": 0, "by_level": {}, "first_date": None})

    def test_单一记录(self):
        result = summarize([{"date": "2026-05-05", "level": "DEBUG", "msg": "x"}])
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["first_date"], "2026-05-05")


class TestToCsv(unittest.TestCase):
    def test_一行(self):
        self.assertEqual(
            to_csv([{"date": "2026-01-01", "level": "INFO", "msg": "ok"}]),
            "date,level,msg\n2026-01-01,INFO,ok",
        )

    def test_消息含逗号要加引号(self):
        self.assertEqual(
            to_csv([{"date": "2026-01-01", "level": "INFO", "msg": "a,b"}]),
            'date,level,msg\n2026-01-01,INFO,"a,b"',
        )

    def test_空列表只有表头(self):
        self.assertEqual(to_csv([]), "date,level,msg")

    def test_多行(self):
        rows = [
            {"date": "2026-01-01", "level": "INFO", "msg": "a"},
            {"date": "2026-01-02", "level": "ERROR", "msg": "b"},
        ]
        self.assertEqual(len(to_csv(rows).split("\n")), 3)

    def test_没有逗号时不加引号(self):
        result = to_csv([{"date": "2026-01-01", "level": "INFO", "msg": "plain"}])
        self.assertNotIn('"', result)


if __name__ == "__main__":
    unittest.main(verbosity=2)
