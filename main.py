
from decimal import Decimal, InvalidOperation

from services.bank import Bank
from storage.json_storage import JSONStorage


def read_money(prompt):
    """Read and validate a monetary amount."""
    try:
        value = Decimal(input(prompt).strip())

        if not value.is_finite():
            raise InvalidOperation

        return value

    except (InvalidOperation, ValueError):
        print("Invalid amount. Enter a number such as 1500 or 1500.50.")
        return None


def show_menu():
    print("\n========== PYTHON BANKING SYSTEM ==========")
    print("1. Create Account")
    print("2. Deposit Money")
    print("3. Withdraw Money")
    print("4. Check Balance")
    print("5. View Transaction History")
    print("6. Exit")
    print("===========================================")


def create_account(bank):
    """Create a savings or current account."""

    print("\n========== CREATE ACCOUNT ==========")

    name = input("Customer name: ").strip()
    email = input("Email address: ").strip()
    phone = input("Phone number: ").strip()

    account_type = input(
        "Account type (savings/current): "
    ).strip().lower()

    if account_type not in ("savings", "current"):
        print("Invalid account type. Choose savings or current.")
        return

    opening = read_money("Opening balance: ")

    if opening is None:
        return

    if account_type == "savings":

        minimum = read_money(
            "Minimum balance (default 500): "
        )

        if minimum is None:
            return

        account = bank.create_account(
            name,
            email,
            phone,
            account_type,
            opening,
            minimum_balance=minimum
        )

    else:

        overdraft = read_money(
            "Overdraft limit (default 0): "
        )

        if overdraft is None:
            return

        account = bank.create_account(
            name,
            email,
            phone,
            account_type,
            opening,
            overdraft_limit=overdraft
        )

    print("\nAccount created successfully!")
    print("-----------------------------------")
    print("Account Number :", account.account_number)
    print("Customer ID    :", account.customer_id)
    print("Account Type   :", account.__class__.__name__)
    print("Balance        : Rs.", account.get_balance())
    print("-----------------------------------")


def deposit_money(bank):
    """Deposit money into an existing account."""

    account_number = input("Enter account number: ").strip()

    amount = read_money("Enter deposit amount: ")

    if amount is None:
        return

    new_balance = bank.deposit(account_number, amount)

    print("\nDeposit successful!")
    print("Updated Balance: Rs.", new_balance)


def withdraw_money(bank):
    """Withdraw money from an existing account."""

    account_number = input("Enter account number: ").strip()

    amount = read_money("Enter withdrawal amount: ")

    if amount is None:
        return

    new_balance = bank.withdraw(account_number, amount)

    print("\nWithdrawal successful!")
    print("Updated Balance: Rs.", new_balance)


def check_balance(bank):
    """Display account balance."""

    account_number = input("Enter account number: ").strip()

    account = bank.find_account(account_number)

    print("\n========== ACCOUNT DETAILS ==========")
    print("Account Number :", account.account_number)
    print("Customer ID    :", account.customer_id)
    print("Account Type   :", account.__class__.__name__)
    print("Balance        : Rs.", account.get_balance())
    print("=====================================")


def transaction_history(bank):
    """Display transaction history."""

    account_number = input("Enter account number: ").strip()

    history = bank.get_transaction_history(account_number)

    print("\n========== TRANSACTION HISTORY ==========")

    if not history:
        print("No transactions found.")
        return

    for item in history:
        print("-----------------------------------------")
        print("Date          :", item.timestamp)
        print("Transaction   :", item.transaction_type)
        print("Amount        : Rs.", item.amount)
        print("Balance After : Rs.", item.balance_after)

    print("-----------------------------------------")


def main():

    bank = Bank(JSONStorage())

    print("\nWelcome to Python Banking System!")

    while True:

        show_menu()

        choice = input("Enter your choice (1-6): ").strip()

        try:

            if choice == "1":
                create_account(bank)

            elif choice == "2":
                deposit_money(bank)

            elif choice == "3":
                withdraw_money(bank)

            elif choice == "4":
                check_balance(bank)

            elif choice == "5":
                transaction_history(bank)

            elif choice == "6":
                print("\nThank you for using Python Banking System!")
                print("Have a nice day.")
                break

            else:
                print("Invalid choice. Please select 1 to 6.")

        except (ValueError, KeyError) as error:
            print("\nOperation failed:", error)

        except KeyboardInterrupt:
            print("\n\nApplication interrupted.")
            break


if __name__ == "__main__":
    main()
