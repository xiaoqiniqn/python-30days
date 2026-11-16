"""Day 01 · 参考答案（先自己做完再看）"""


def greet(name: str) -> str:
    return f"Hello, {name}!"


def print_banner(text: str) -> str:
    line = "=" * len(text)
    return "\n".join([line, text, line])


def repeat_word(word: str, times: int) -> str:
    return " ".join([word] * times)
