"""Day 19 · 文件读写

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v

永远记得 encoding="utf-8" 和 with。
"""


def write_lines(path, lines: list[str]) -> int:
    """逐行写入（覆盖），每行加 \\n，返回写入行数。"""
    # TODO: open(path, "w", encoding="utf-8")
    raise NotImplementedError("write_lines 还没写")


def read_lines(path) -> list[str]:
    """读成列表，每个元素不带行尾换行符。"""
    # TODO: 逐行读，rstrip("\\n")
    raise NotImplementedError("read_lines 还没写")


def append_line(path, text: str) -> None:
    """在文件末尾追加一行（text + \\n）。"""
    # TODO: 模式用 "a"
    raise NotImplementedError("append_line 还没写")
