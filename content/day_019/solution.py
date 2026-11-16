"""Day 19 · 参考答案（先自己做完再看）"""


def write_lines(path, lines: list[str]) -> int:
    with open(path, "w", encoding="utf-8") as f:
        for line in lines:
            f.write(line + "\n")
    return len(lines)


def read_lines(path) -> list[str]:
    with open(path, "r", encoding="utf-8") as f:
        return [line.rstrip("\n") for line in f]


def append_line(path, text: str) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(text + "\n")
