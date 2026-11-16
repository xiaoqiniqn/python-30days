"""Day 17 · 参考答案（先自己做完再看）"""


def apply_all(f, xs: list) -> list:
    return [f(x) for x in xs]


def stats(*nums) -> dict:
    if not nums:
        return {"count": 0}
    return {
        "count": len(nums),
        "min": min(nums),
        "max": max(nums),
        "avg": round(sum(nums) / len(nums), 2),
    }


def make_multiplier(n: int):
    def multiplier(x):
        return x * n

    return multiplier
