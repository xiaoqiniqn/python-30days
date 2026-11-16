"""Day 22 · 参考答案（先自己做完再看）"""

import argparse


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="greet", description="打招呼小工具")
    parser.add_argument("name", help="要打招呼的人")
    parser.add_argument("-n", "--times", type=int, default=1, help="重复次数")
    parser.add_argument("--shout", action="store_true", help="全大写")
    return parser


def main(argv=None) -> list[str]:
    args = build_parser().parse_args(argv)
    text = f"Hello, {args.name}!"
    if args.shout:
        text = text.upper()
    return [text] * args.times


if __name__ == "__main__":
    for line in main():
        print(line)
