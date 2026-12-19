# Name: Chunendra Chouhan | Roll No: RU-25-10434 | Unit: 3 | Question: 3.1
class BankAccount:
    total_accounts = 0
    interest_rate = 0.04

    def __init__(self, account_number, holder, opening_balance=0.0):
        if not self.validate_account_number(account_number):
            raise ValueError("Account number must contain 6-12 digits.")
        if opening_balance < 0:
            raise ValueError("Opening balance cannot be negative.")
        self._account_number = account_number  # protected by convention
        self.holder = holder
        self.__balance = float(opening_balance)
        self.history = []
        BankAccount.total_accounts += 1
        self.history.append(f"Account opened with {opening_balance:.2f}")

    @staticmethod
    def validate_account_number(number):
        return str(number).isdigit() and 6 <= len(str(number)) <= 12

    @classmethod
    def update_interest_rate(cls, rate):
        if rate < 0:
            raise ValueError("Interest rate cannot be negative.")
        cls.interest_rate = rate

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Deposit must be positive.")
        self.__balance += amount
        self.history.append(f"Deposited {amount:.2f}")

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Withdrawal must be positive.")
        if amount > self.__balance:
            raise ValueError("Insufficient balance; overdraft is not allowed.")
        self.__balance -= amount
        self.history.append(f"Withdrew {amount:.2f}")

    def transfer(self, other, amount):
        self.withdraw(amount)
        other.deposit(amount)
        self.history.append(f"Transferred {amount:.2f} to {other._account_number}")
        other.history.append(f"Received {amount:.2f} from {self._account_number}")

    def show(self):
        print(f"{self.holder} | Account: {self._account_number} | Balance: {self.__balance:.2f}")

accounts = {}
while True:
    print("1.Create account\n2.Deposit\n3.Withdraw\n4.Transfer\n5.Show accounts")
    print("6.Update interest rate\n7.Show history\n0.Exit")
    choice = input("Choice: ").strip()
    try:
        if choice == "0":
            break
        elif choice == "1":
            number = input("Account number (6-12 digits): ")
            holder = input("Holder name: ")
            balance = float(input("Opening balance: "))
            if number in accounts:
                print("Account already exists.")
                continue
            accounts[number] = BankAccount(number, holder, balance)
            print("Account created.")
        elif choice in {"2", "3"}:
            number = input("Account number: ")
            if number not in accounts:
                print("Account not found.")
                continue
            amount = float(input("Amount: "))
            (accounts[number].deposit if choice == "2" else accounts[number].withdraw)(amount)
            print("Transaction successful.")
        elif choice == "4":
            source = input("From account: ")
            target = input("To account: ")
            amount = float(input("Amount: "))
            if source not in accounts or target not in accounts or source == target:
                print("Check account numbers.")
                continue
            accounts[source].transfer(accounts[target], amount)
            print("Transfer successful.")
        elif choice == "5":
            for account in accounts.values():
                account.show()
            print("Total accounts:", BankAccount.total_accounts)
        elif choice == "6":
            BankAccount.update_interest_rate(float(input("New annual rate (e.g. 0.05): ")))
            print("Interest rate updated:", BankAccount.interest_rate)
        elif choice == "7":
            number = input("Account number: ")
            if number in accounts:
                print("\n".join(accounts[number].history))
            else:
                print("Account not found.")
        else:
            print("Invalid choice.")
    except ValueError as error:
        print("Error:", error)
