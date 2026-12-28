
from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4


@dataclass
class Transaction:
    """Stores individual banking transaction details."""

    transaction_id: str
    account_number: str
    transaction_type: str
    amount: Decimal
    balance_after: Decimal
    timestamp: str
    note: str = ""

    @classmethod
    def create(
        cls,
        account_number,
        transaction_type,
        amount,
        balance_after,
        note=""
    ):
        """Create a new transaction with a unique ID and timestamp."""

        return cls(
            transaction_id=str(uuid4()),
            account_number=str(account_number),
            transaction_type=transaction_type,
            amount=Decimal(str(amount)),
            balance_after=Decimal(str(balance_after)),
            timestamp=datetime.now(timezone.utc).isoformat(
                timespec="seconds"
            ),
            note=note
        )

    def to_dict(self):
        """Convert transaction details into a JSON-compatible dictionary."""

        return {
            "transaction_id": self.transaction_id,
            "account_number": self.account_number,
            "transaction_type": self.transaction_type,
            "amount": str(self.amount),
            "balance_after": str(self.balance_after),
            "timestamp": self.timestamp,
            "note": self.note
        }

    @classmethod
    def from_dict(cls, data):
        """Convert saved JSON data back into a Transaction object."""

        data = data.copy()

        data["amount"] = Decimal(data["amount"])
        data["balance_after"] = Decimal(data["balance_after"])

        return cls(**data)
