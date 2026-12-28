# Python Banking System Using OOP
A modular, console-based banking simulator built with Python. It demonstrates classes, objects, constructors, encapsulation, inheritance, p## Features
- Create savings and current accounts.
- Deposit and withdraw money with validation.
- Check account balance.
- View transaction history.
- Persist customers, accounts, and transactions in JSON files.
- Enforce savings minimum balance and current-account overdraft limits.
- Run automated unit tests.
## Requirements
- Python 3.10 or later
- No third-party packages required
## Run the application
Open a terminal in the project folder:
```bash
python main.py
```
The `data` folder and JSON files are created automatically.
## Run tests
```bash
python -m unittest discover -s tests -v
```
## Project structure
```text
models/ Customer, Account, Transaction
services/ Banking business logic
storage/ JSON persistence
data/ Automatically generated JSON data
tests/ Unit tests
docs/ Class diagram and documentation
main.py Console application
```
## OOP concepts demonstrated
- Encapsulation: balance is maintained inside the Account class and changed through methods.
- Inheritance: SavingsAccount and CurrentAccount inherit Account.
- Polymorphism: account types provide different withdrawal rules.
- Abstraction: Account is an abstract base class.
## Important note
This project is an educational simulator only. It is not intended for real banking or storage of real customer financial information.
