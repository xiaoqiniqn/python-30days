"""Day 06 · 参考答案（先自己做完再看）"""


def clamp(n: int, lo: int, hi: int) -> int:
    if n < lo:
        return lo
    if n > hi:
        return hi
    return n


def fizzbuzz_str(n: int) -> str:
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def is_palindrome(text: str) -> bool:
    clean = "".join(text.lower().split())
    return clean == clean[::-1]
