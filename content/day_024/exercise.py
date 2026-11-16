"""Day 24 · 阶段复习（19-23 天）

先自己写。运行：
    python -m unittest -v
"""


def parse_log_line(line: str):
    """'日期 级别 消息' → dict；字段不足 3 个返回 None。"""
    # TODO: split(maxsplit=2)
    raise NotImplementedError("parse_log_line 还没写")


def summarize(records: list[dict]) -> dict:
    """返回 total / by_level / first_date。"""
    # TODO: 计数 + min
    raise NotImplementedError("summarize 还没写")


def to_csv(records: list[dict]) -> str:
    """表头 date,level,msg，msg 含逗号时用双引号包住。"""
    # TODO
    raise NotImplementedError("to_csv 还没写")
