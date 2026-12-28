import tempfile
import unittest
from decimal import Decimal

from services.bank import Bank
from storage.json_storage import JSONStorage


class BankingSystemTests(unittest.TestCase):
    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.bank = Bank(JSONStorage(self.temp_dir.name))
        self.account = self.bank.create_account(
            "Test User",
            "test@example.com",
            "9876543210",
            "savings",
            "1000",
            minimum_balance="500",
        )

    def tearDown(self):
        self.temp_dir.cleanup()

    def test_deposit(self):
        result = self.bank.deposit(self.account.account_number, "250")
        self.assertEqual(result, Decimal("1250.00"))

    def test_withdraw(self):
        result = self.bank.withdraw(self.account.account_number, "200")
        self.assertEqual(result, Decimal("800.00"))

    def test_savings_minimum_balance(self):
        with self.assertRaises(ValueError):
            self.bank.withdraw(self.account.account_number, "600")

    def test_invalid_deposit(self):
        with self.assertRaises(ValueError):
            self.bank.deposit(self.account.account_number, "0")

    def test_transaction_history(self):
        self.bank.deposit(self.account.account_number, "100")
        history = self.bank.get_transaction_history(self.account.account_number)
        self.assertEqual(len(history), 1)
        self.assertEqual(history[0].transaction_type, "DEPOSIT")

    def test_data_persists(self):
        new_bank = Bank(JSONStorage(self.temp_dir.name))
        loaded = new_bank.find_account(self.account.account_number)
        self.assertEqual(loaded.balance, Decimal("1000.00"))


if __name__ == "__main__":
    unittest.main()
