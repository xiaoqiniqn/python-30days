"""Day 08 · while 循环

把每个函数里的 TODO 换成你的代码，然后运行：
    python -m unittest -v

如果测试卡住不动，多半是死循环，Ctrl+C 停掉。
"""


def count_digits(n: int) -> int:
    """n 有几位数字。负数取绝对值，0 算 1 位。"""
    # TODO: % 10 拿末位，// 10 砍末位
    raise NotImplementedError("count_digits 还没写")


def collatz_steps(n: int) -> int:
    """偶数除 2，奇数乘 3 加 1，返回走到 1 需要几步。"""
    # TODO: while n != 1
    raise NotImplementedError("collatz_steps 还没写")


def first_divisor(n: int) -> int:
    """n 最小的 >1 因数；质数返回 n 自己；n<=1 返回 n。"""
    # TODO: d 从 2 开始试，d * d <= n 就够了
    raise NotImplementedError("first_divisor 还没写")
