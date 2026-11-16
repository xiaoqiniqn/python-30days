"""Day 03 · 参考答案（先自己做完再看）"""


def parse_int(text: str) -> int:
    return int(text.strip())


def celsius_to_fahrenheit(c: float) -> float:
    return round(c * 9 / 5 + 32, 1)


def format_price(amount: float) -> str:
    return f"¥{amount:.2f}"
