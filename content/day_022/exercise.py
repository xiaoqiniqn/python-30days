"""Day 22 · 命令行参数

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v

这个文件也可以直接跑：python exercise.py Ada --shout
"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    """name（位置参数，必填）、-n/--times（int，默认 1）、--shout（开关）。"""
    # TODO: 三个 add_argument
    raise NotImplementedError("build_parser 还没写")


def main(argv=None) -> list[str]:
    """返回要打印的行列表。"""
    # TODO: parse_args(argv) → 拼文本 → 重复 times 次
    raise NotImplementedError("main 还没写")


if __name__ == "__main__":
    for line in main():
        print(line)
