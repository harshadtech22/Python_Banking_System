from decimal import Decimal, InvalidOperation
from services.bank import Bank
from storage.json_storage import JSONStorage

def read_money(prompt):
	try:
		value = Decimal(input(prompt).strip())
		if not value.is_finite():
			raise InvalidOperation
		return value
	except (InvalidOperation, ValueError):
		print("please enter a vaild amount, for example 1500 or 1500.50.")
		return None
def show_menu():
	print("\n===============PYTHON BANKING SYSTEM=================")
	print("1. Create account")
	print("2. Deposite money")
	print("3. Withdraw money")
	print("4. Check balance")
	print("5. View transaction history")
	print("6. Exit")


def main():
	bank = Bank(JSONStorage())
	print("Welcome to the Python Banking System!")
	
	while True:
		show_menu()
		choice = input("Enter your choice (1-6): ").strip()

		try:
			if choice == "1":
				name = input("Customer name:")
				email = input("Email address: ")
				phone = input("Phone number: ")
				account_type = input("Account type (saving/current): ").strip().lower()
				opening = read_money("Opening balance: ")
				if opening is None:
					continue
				if account_type == "savings":
					minimum = read_money("Minimum balance  (default 500):")
					if minimum is None:
						continue 
				account = bank.create_account(name, email, phone, account_type, opening, minimum_balance=minimum)
				if account_type == "current":
					overdraft = read_money("Overdraft limit (default 0): ")
					if overdraft is None:
						continue
					account = bank.create_account(name, email, phone, account_type, opening, overdraft_limit=overdraft)
				else:
					print("Choose savings or current.")
					continue
				print("\nAccount created successfully!")
				print("Account number:", account.account_number)
				print("Customer ID:", account.customer_id)
			elif choice in ("2", "3", "4", "5"):
				account_number = input("enter account number: ").strip()
				account = bank.find_account(account_number)
				
				if choice == "2":
					amount = read_money("Amount to despoit: ")
					if amount is not None:
						print("New balance: Rs.", bank.deposit(account_number, amount))
				elif choice == "3":
					amount = read_money("Amount to withdraw: ")
					if amount is not None:
						print("New balance: Rs.", bank.withdraw(account_number, amount))
				elif choice == "4":
					print("Account type:", account.__class__.__name__)
					print("Current balance: Rs.", account.get_balance())
				else:
					history = bank.get_transaction_history(account_number)
					if not history:
						print("No transaction found.")
					for item in history:
						print(
							item.timestamp, "|", item.transaction_type,
							"| Rs.", item.account, "| Balance: Rs.", item.balance_after
						     )
			elif choice == "6":
				print("Thank you for using the Banking System.")
				break
			else:
				print("Invaild choice. Select a number from 1 to 6.")
		except (ValueError, KeyError) as error:
			print("Error:", error)
if __name__ == "__main__":
	main()
		

				
















