"""Day 18 · 异常处理

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v

今天不许写裸 except，要写清楚捕获哪种异常。
"""


def safe_int(text, default: int) -> int:
    """尽力转整数；任何失败都返回 default。"""
    # TODO: try / except (ValueError, TypeError) —— 注意 text 可能是 None
    raise NotImplementedError("safe_int 还没写")


def safe_divide(a, b):
    """相除；除零或类型不对返回 None。"""
    # TODO
    raise NotImplementedError("safe_divide 还没写")


def retry(func, times: int):
    """最多试 times 次；全都失败就把最后一次异常抛出去。"""
    # TODO: for + try/except，记住 last_error
    raise NotImplementedError("retry 还没写")
