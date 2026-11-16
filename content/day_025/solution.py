"""Day 25 · 参考答案（先自己做完再看）"""


class BankAccount:
    def __init__(self, owner: str, balance: float = 0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("存款金额必须大于 0")
        self.balance += amount
        return self.balance

    def withdraw(self, amount: float) -> float:
        if amount <= 0:
            raise ValueError("取款金额必须大于 0")
        if amount > self.balance:
            raise ValueError("余额不足")
        self.balance -= amount
        return self.balance


class Temperature:
    def __init__(self, celsius: float):
        if celsius < -273.15:
            raise ValueError("不能低于绝对零度")
        self.celsius = celsius

    def to_fahrenheit(self) -> float:
        return round(self.celsius * 9 / 5 + 32, 1)

    def to_kelvin(self) -> float:
        return round(self.celsius + 273.15, 2)
