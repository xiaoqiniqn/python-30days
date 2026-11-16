"""Day 15 · 参考答案（先自己做完再看）"""


def group_by_length(words: list[str]) -> dict[int, list[str]]:
    groups = {}
    for w in words:
        groups.setdefault(len(w), []).append(w)
    return groups


def total_price(cart: list[dict]) -> float:
    total = 0
    for item in cart:
        total += item["price"] * item["qty"]
    return round(total, 2)


def top_n(scores: dict[str, int], n: int) -> list[str]:
    items = sorted(scores.items(), key=lambda kv: (-kv[1], kv[0]))
    return [key for key, _ in items[:n]]
