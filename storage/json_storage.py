
import json
from pathlib import Path

from models.customer import Customer
from models.account import SavingsAccount, CurrentAccount
from models.transaction import Transaction


class JSONStorage:
    """Reads and writes application data to local JSON files."""

    def __init__(self, data_dir="data"):
        self.data_dir = Path(data_dir)
        self.data_dir.mkdir(parents=True, exist_ok=True)

        # Initialize JSON file paths
        self.customers_file = self.data_dir / "customers.json"
        self.accounts_file = self.data_dir / "accounts.json"
        self.transactions_file = self.data_dir / "transactions.json"

        # Create JSON files if they do not exist
        for path in (
            self.customers_file,
            self.accounts_file,
            self.transactions_file
        ):
            if not path.exists():
                path.write_text("[]", encoding="utf-8")

    @staticmethod
    def _read(path):
        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError(f"{path.name} must contain a JSON list.")

            return data

        except json.JSONDecodeError as exc:
            raise ValueError(
                f"{path.name} contains invalid JSON."
            ) from exc

    @staticmethod
    def _write(path, data):
        temp_path = path.with_suffix(path.suffix + ".tmp")

        with temp_path.open("w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

        temp_path.replace(path)

    def load_customers(self):
        return [
            Customer.from_dict(item)
            for item in self._read(self.customers_file)
        ]

    def save_customers(self, customers):
        self._write(
            self.customers_file,
            [item.to_dict() for item in customers.values()]
        )

    def load_accounts(self):
        accounts = {}

        for item in self._read(self.accounts_file):
            account_type = item["account_type"]

            common = (
                item["account_number"],
                item["customer_id"],
                item["balance"]
            )

            if account_type == "SavingsAccount":
                account = SavingsAccount(
                    *common,
                    minimum_balance=item["minimum_balance"]
                )

            elif account_type == "CurrentAccount":
                account = CurrentAccount(
                    *common,
                    overdraft_limit=item["overdraft_limit"]
                )

            else:
                raise ValueError(
                    f"Unknown account type: {account_type}"
                )

            accounts[account.account_number] = account

        return accounts

    def save_accounts(self, accounts):
        self._write(
            self.accounts_file,
            [item.to_dict() for item in accounts.values()]
        )

    def load_transactions(self):
        return [
            Transaction.from_dict(item)
            for item in self._read(self.transactions_file)
        ]

    def save_transactions(self, transactions):
        self._write(
            self.transactions_file,
            [item.to_dict() for item in transactions]
        )
