"""Day 10 · 字符串方法

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v

记住：字符串不可变，方法都返回新字符串。
"""


def normalize(s: str) -> str:
    """去两端空白 + 全小写 + 连续空白压成一个空格。"""
    # TODO: " ".join(s.split()).lower()
    raise NotImplementedError("normalize 还没写")


def count_words(text: str) -> int:
    """单词个数（按空白分隔）。"""
    # TODO: 一行
    raise NotImplementedError("count_words 还没写")


def initials(full_name: str) -> str:
    """每个单词首字母大写，用 . 连接并结尾加点。空输入返回空字符串。"""
    # TODO: 先 split，再取首字母
    raise NotImplementedError("initials 还没写")
