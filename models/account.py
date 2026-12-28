
from abc import ABC, abstractmethod
from decimal import Decimal, InvalidOperation


class Account(ABC):

    def __init__(self, account_number, customer_id, opening_balance=Decimal("0.00")):
        self.account_number = str(account_number)
        self.customer_id = str(customer_id)
        self._balance = self._money(opening_balance)

        if self._balance < 0:
            raise ValueError("Opening balance cannot be negative.")

    @staticmethod
    def _money(value):
        try:
            amount = Decimal(str(value)).quantize(Decimal("0.01"))
        except (InvalidOperation, ValueError):
            raise ValueError("Enter a valid monetary amount.")

        if not amount.is_finite():
            raise ValueError("Amount must be finite.")

        return amount

    @property
    def balance(self):
        return self._balance

    def get_balance(self):
        return self._balance

    def deposit(self, amount):
        amount = self._money(amount)

        if amount <= 0:
            raise ValueError("Deposit amount must be greater than zero.")

        self._balance += amount
        return self._balance

    @abstractmethod
    def withdraw(self, amount):
        pass

    def to_dict(self):
        return {
            "account_type": self.__class__.__name__,
            "account_number": self.account_number,
            "customer_id": self.customer_id,
            "balance": str(self._balance)
        }


class SavingsAccount(Account):

    def __init__(
        self,
        account_number,
        customer_id,
        opening_balance=Decimal("0.00"),
        minimum_balance=Decimal("500.00")
    ):
        super().__init__(account_number, customer_id, opening_balance)

        self.minimum_balance = self._money(minimum_balance)

        if self.minimum_balance < 0:
            raise ValueError("Minimum balance cannot be negative.")

        if self._balance < self.minimum_balance:
            raise ValueError("Opening balance is below minimum balance.")

    def withdraw(self, amount):
        amount = self._money(amount)

        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if self._balance - amount < self.minimum_balance:
            raise ValueError("Minimum balance must be maintained.")

        self._balance -= amount
        return self._balance

    def to_dict(self):
        data = super().to_dict()
        data["minimum_balance"] = str(self.minimum_balance)
        return data


class CurrentAccount(Account):

    def __init__(
        self,
        account_number,
        customer_id,
        opening_balance=Decimal("0.00"),
        overdraft_limit=Decimal("0.00")
    ):
        super().__init__(account_number, customer_id, opening_balance)

        self.overdraft_limit = self._money(overdraft_limit)

        if self.overdraft_limit < 0:
            raise ValueError("Overdraft limit cannot be negative.")

    def withdraw(self, amount):
        amount = self._money(amount)

        if amount <= 0:
            raise ValueError("Withdrawal amount must be greater than zero.")

        if self._balance - amount < -self.overdraft_limit:
            raise ValueError("Overdraft limit exceeded.")

        self._balance -= amount
        return self._balance

    def to_dict(self):
        data = super().to_dict()
        data["overdraft_limit"] = str(self.overdraft_limit)
        return data
