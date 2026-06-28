import unittest
from oop.bank_account import BankAccount


class TestOOP(unittest.TestCase):
    def test_account_ops(self):
        acc = BankAccount('Vansh', 100.0)
        self.assertEqual(acc.deposit(50.0), 150.0)
        self.assertEqual(acc.withdraw(40.0), 110.0)
