"""Day 18 · 参考答案（先自己做完再看）"""


def safe_int(text, default: int) -> int:
    try:
        return int(text.strip())
    except (ValueError, TypeError, AttributeError):
        return default


def safe_divide(a, b):
    try:
        return a / b
    except (ZeroDivisionError, TypeError):
        return None


def retry(func, times: int):
    last_error = None
    for _ in range(times):
        try:
            return func()
        except Exception as e:
            last_error = e
    if last_error is None:
        raise ValueError("times 必须大于 0")
    raise last_error
