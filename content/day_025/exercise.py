"""Day 25 · 类与对象

把两个类的 TODO 换成你的代码，然后运行：
    python -m unittest -v
"""


class BankAccount:
    """银行账户：余额不能为负，金额必须为正。"""

    def __init__(self, owner: str, balance: float = 0):
        # TODO: 保存 owner 和 balance 到 self
        raise NotImplementedError("BankAccount.__init__ 还没写")

    def deposit(self, amount: float) -> float:
        """存款，返回新余额。amount <= 0 抛 ValueError。"""
        # TODO
        raise NotImplementedError("deposit 还没写")

    def withdraw(self, amount: float) -> float:
        """取款，返回新余额。金额非法或余额不足抛 ValueError。"""
        # TODO: 先检查再扣钱
        raise NotImplementedError("withdraw 还没写")


class Temperature:
    """温度，不能低于 -273.15 摄氏度。"""

    def __init__(self, celsius: float):
        # TODO: 校验后保存
        raise NotImplementedError("Temperature.__init__ 还没写")

    def to_fahrenheit(self) -> float:
        """保留 1 位小数。"""
        raise NotImplementedError("to_fahrenheit 还没写")

    def to_kelvin(self) -> float:
        """保留 2 位小数。"""
        raise NotImplementedError("to_kelvin 还没写")
