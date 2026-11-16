"""Day 12 · 参考答案（先自己做完再看）"""


def run_length_encode(s: str) -> str:
    if not s:
        return ""
    result = ""
    prev = s[0]
    count = 1
    for ch in s[1:]:
        if ch == prev:
            count += 1
        else:
            result += f"{prev}{count}"
            prev = ch
            count = 1
    return result + f"{prev}{count}"


def is_anagram(a: str, b: str) -> bool:
    clean_a = "".join(a.lower().split())
    clean_b = "".join(b.lower().split())
    if len(clean_a) != len(clean_b):
        return False
    return sorted(clean_a) == sorted(clean_b)


def dedupe_keep_order(xs: list) -> list:
    result = []
    for x in xs:
        if x not in result:
            result.append(x)
    return result
