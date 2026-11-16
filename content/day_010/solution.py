"""Day 10 · 参考答案（先自己做完再看）"""


def normalize(s: str) -> str:
    return " ".join(s.split()).lower()


def count_words(text: str) -> int:
    return len(text.split())


def initials(full_name: str) -> str:
    parts = full_name.split()
    if not parts:
        return ""
    letters = [p[0].upper() for p in parts]
    return ".".join(letters) + "."
