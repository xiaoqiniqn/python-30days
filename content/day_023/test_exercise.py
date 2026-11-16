"""Day 23 判题测试 —— 不要修改这个文件。"""

import json
import shutil
import unittest
from pathlib import Path

from exercise import load_json, merge_config, save_json


class JsonFileTestCase(unittest.TestCase):
    def setUp(self):
        self.dir = Path("_tmp_json")
        if self.dir.exists():
            shutil.rmtree(self.dir)
        self.dir.mkdir()
        self.path = self.dir / "c.json"

    def tearDown(self):
        shutil.rmtree(self.dir, ignore_errors=True)


class TestSaveJson(JsonFileTestCase):
    def test_能存普通字典(self):
        save_json(self.path, {"a": 1})
        self.assertEqual(json.loads(self.path.read_text(encoding="utf-8")), {"a": 1})

    def test_中文不转义(self):
        save_json(self.path, {"名字": "小明"})
        raw = self.path.read_text(encoding="utf-8")
        self.assertIn("小明", raw)
        self.assertNotIn("\\u", raw)

    def test_有缩进便于人看(self):
        save_json(self.path, {"a": {"b": 1}})
        raw = self.path.read_text(encoding="utf-8")
        self.assertIn("\n", raw)

    def test_支持列表(self):
        save_json(self.path, [1, 2, 3])
        self.assertEqual(load_json(self.path), [1, 2, 3])


class TestLoadJson(JsonFileTestCase):
    def test_读回字典(self):
        self.path.write_text('{"x": [1, 2], "ok": true}', encoding="utf-8")
        self.assertEqual(load_json(self.path), {"x": [1, 2], "ok": True})

    def test_往返一致(self):
        data = {"名字": "小明", "分数": [98, 92], "已婚": False, "备注": None}
        save_json(self.path, data)
        self.assertEqual(load_json(self.path), data)


class TestMergeConfig(unittest.TestCase):
    def test_覆盖顶层键(self):
        self.assertEqual(merge_config({"theme": "dark"}, {"theme": "light"}), {"theme": "light"})

    def test_新增键(self):
        self.assertEqual(merge_config({"a": 1}, {"b": 2}), {"a": 1, "b": 2})

    def test_嵌套字典要递归合并(self):
        base = {"font": {"size": 12, "family": "mono"}}
        override = {"font": {"size": 16}}
        self.assertEqual(
            merge_config(base, override), {"font": {"size": 16, "family": "mono"}}
        )

    def test_不修改base(self):
        base = {"font": {"size": 12}}
        merge_config(base, {"font": {"size": 16}})
        self.assertEqual(base, {"font": {"size": 12}})

    def test_返回新字典(self):
        base = {"a": 1}
        self.assertIsNot(merge_config(base, {}), base)

    def test_空override(self):
        self.assertEqual(merge_config({"a": 1}, {}), {"a": 1})


if __name__ == "__main__":
    unittest.main(verbosity=2)
