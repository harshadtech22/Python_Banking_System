from dataclasses import dataclass
from datetime import datetime, timezone
from decimal import Decimal
from uuid import uuid4

@dataclass
class Transaction:
    transcation_id: str
    account_number: str
    transcation_type:str
    amount:Decimal
    balance_after:Decimal
    timestamp:str
    note:str = ""

    @classmethod
    def create(cls, account_number,transaction_type,amount,balance_after,note=""):
        return cls(
            transaction_id=str(uuid4()),
            account_number=account_number,
            transaction_type=transaction_type,
            amount=amount,
            balance_after=balance_after,
            timestamp=datetime.now(timezone.utc).isoformat(timespec="seconds"),
            note=note,
        )
    def to_dict(self):
        return{
            "transcation_id":self.transaction_id,
            "account_number":self.account_number,
            "transaction_type":self.transaction_type,
            "amount":str(self.amount),
            "balance_after":str(self.balance_after),
            "timestamp":self.timestamp,
            "note":self.note,
        }
    @classmethod
    def from_dict(cls, data):
        data = data.copy()
        data["amount"] = Decimal(data["balance_after"])
        return cls(**data)
    
        