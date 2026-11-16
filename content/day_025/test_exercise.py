"""Day 25 判题测试 —— 不要修改这个文件。"""

import unittest

from exercise import BankAccount, Temperature


class TestBankAccount(unittest.TestCase):
    def test_初始余额默认是零(self):
        self.assertEqual(BankAccount("小明").balance, 0)

    def test_记住owner(self):
        self.assertEqual(BankAccount("小明").owner, "小明")

    def test_存款返回新余额(self):
        acc = BankAccount("小明", 50)
        self.assertEqual(acc.deposit(100), 150)

    def test_存款后余额变了(self):
        acc = BankAccount("小明")
        acc.deposit(30)
        self.assertEqual(acc.balance, 30)

    def test_取款(self):
        acc = BankAccount("小明", 100)
        self.assertEqual(acc.withdraw(40), 60)

    def test_存款为零报错(self):
        with self.assertRaises(ValueError):
            BankAccount("小明").deposit(0)

    def test_负数存款报错(self):
        with self.assertRaises(ValueError):
            BankAccount("小明").deposit(-10)

    def test_余额不足报错(self):
        with self.assertRaises(ValueError):
            BankAccount("小明", 10).withdraw(20)

    def test_取款金额为零报错(self):
        with self.assertRaises(ValueError):
            BankAccount("小明", 10).withdraw(0)

    def test_报错后余额不变(self):
        acc = BankAccount("小明", 10)
        with self.assertRaises(ValueError):
            acc.withdraw(20)
        self.assertEqual(acc.balance, 10)

    def test_两个账户互不影响(self):
        a = BankAccount("A")
        b = BankAccount("B")
        a.deposit(10)
        self.assertEqual(b.balance, 0)


class TestTemperature(unittest.TestCase):
    def test_保存摄氏温度(self):
        self.assertEqual(Temperature(100).celsius, 100)

    def test_转华氏(self):
        self.assertEqual(Temperature(100).to_fahrenheit(), 212.0)

    def test_零度(self):
        self.assertEqual(Temperature(0).to_fahrenheit(), 32.0)

    def test_转开尔文(self):
        self.assertEqual(Temperature(100).to_kelvin(), 373.15)

    def test_绝对零度合法(self):
        self.assertEqual(Temperature(-273.15).to_kelvin(), 0.0)

    def test_低于绝对零度报错(self):
        with self.assertRaises(ValueError):
            Temperature(-300)


if __name__ == "__main__":
    unittest.main(verbosity=2)
