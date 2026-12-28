from uuid import uuid4
from decimal import Decimal

from models.customer import Customer
from models.account import SavingsAccount, CurrentAccount
from models.transaction import Transaction


class Bank:
    """Coordinates customers, accounts, transactions, and persistence."""

    def __init__(self, storage):
        self.storage = storage
        self.customers = {c.customer_id: c for c in storage.load_customers()}
        self.accounts = storage.load_accounts()
        self.transactions = storage.load_transactions()

    def create_account(
        self,
        name,
        email,
        phone,
        account_type,
        opening_balance,
        minimum_balance="500.00",
        overdraft_limit="0.00",
    ):
        customer_id = str(uuid4())[:8].upper()
        account_number = str(uuid4().int)[:10]
        customer = Customer(customer_id, name, email, phone)

        if account_type.lower() == "savings":
            account = SavingsAccount(
                account_number, customer_id, opening_balance, minimum_balance
            )
        elif account_type.lower() == "current":
            account = CurrentAccount(
                account_number, customer_id, opening_balance, overdraft_limit
            )
        else:
            raise ValueError("Account type must be 'savings' or 'current'.")

        self.customers[customer_id] = customer
        self.accounts[account_number] = account
        self._save_all()
        return account

    def find_account(self, account_number):
        account = self.accounts.get(str(account_number).strip())
        if account is None:
            raise ValueError("Account not found.")
        return account

    def deposit(self, account_number, amount):
        account = self.find_account(account_number)
        new_balance = account.deposit(amount)
        self._record(account, "DEPOSIT", amount, new_balance)
        self._save_all()
        return new_balance

    def withdraw(self, account_number, amount):
        account = self.find_account(account_number)
        new_balance = account.withdraw(amount)
        self._record(account, "WITHDRAWAL", amount, new_balance)
        self._save_all()
        return new_balance

    def get_transaction_history(self, account_number):
        self.find_account(account_number)
        return [
            t
            for t in self.transactions
            if t.account_number == str(account_number)
        ]

    def get_customer(self, customer_id):
        try:
            return self.customers[customer_id]
        except KeyError:
            raise ValueError("Customer not found.")

    def _record(self, account, transaction_type, amount, balance_after):
        transaction = Transaction.create(
            account.account_number,
            transaction_type,
            Decimal(str(amount)).quantize(Decimal("0.01")),
            balance_after,
        )
        self.transactions.append(transaction)

    def _save_all(self):
        self.storage.save_customers(self.customers)
        self.storage.save_accounts(self.accounts)
        self.storage.save_transactions(self.transactions)
