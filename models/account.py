from abc import ABC, abstractmethod
from decimal import Decimal, InvalidOperation

class Account (ABC):
    """Abstract base class for all account types."""
    def __init__(self, account_number,customer_id, opening_balance=Decimal("0.00")):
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
                raise ValueError("Amount must be a vaild number.")
            if not amount.is_finite():
                raise