"""Day 23 · JSON 与配置

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""

import json


def save_json(path, data) -> None:
    """ensure_ascii=False、indent=2、UTF-8 写入。"""
    # TODO
    raise NotImplementedError("save_json 还没写")


def load_json(path):
    """读 JSON 文件，返回 Python 对象。"""
    # TODO
    raise NotImplementedError("load_json 还没写")


def merge_config(base: dict, override: dict) -> dict:
    """深度合并，override 优先，返回新字典，不改 base。"""
    # TODO: 两边都是 dict 时递归
    raise NotImplementedError("merge_config 还没写")
