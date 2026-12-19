# AKANKSHA PRASAD
# RU-25-10124
# UNIT-3


class BankAccount:
    total_accounts = 0
    interest_rate = 5.0

    def __init__(self, account_no, name, balance):
        self._account_no = account_no
        self.name = name
        self.__balance = balance
        self.transaction_history = []

        BankAccount.total_accounts += 1

    @staticmethod
    def validate_account(account_no):
        return account_no.isdigit() and len(account_no) == 10

    def deposit(self, amount):
        if amount <= 0:
            print("Invalid amount")
        else:
            self.__balance += amount
            self.transaction_history.append(
                "Deposited: " + str(amount))
            print("Deposit successful")

    def withdraw(self, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            self.transaction_history.append(
                "Withdrawn: " + str(amount))
            print("Withdrawal successful")

    def transfer(self, other, amount):
        if amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else:
            self.__balance -= amount
            other.__balance += amount

            self.transaction_history.append(
                "Transferred: " + str(amount))
            other.transaction_history.append(
                "Received: " + str(amount))

            print("Transfer successful")

    def show_balance(self):
        print("Account Number:", self._account_no)
        print("Name:", self.name)
        print("Balance:", self.__balance)

    @classmethod
    def update_interest_rate(cls, rate):
        if rate >= 0:
            cls.interest_rate = rate
            print("Interest rate updated")
        else:
            print("Invalid interest rate")

    def show_history(self):
        for transaction in self.transaction_history:
            print(transaction)


accounts = {}

while True:
    print("\n===== BANK MENU =====")
    print("1. Create Account")
    print("2. Deposit")
    print("3. Withdraw")
    print("4. Transfer")
    print("5. Check Balance")
    print("6. Transaction History")
    print("7. Update Interest Rate")
    print("8. Total Accounts")
    print("9. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        acc = input("Enter 10 digit account number: ")

        if not BankAccount.validate_account(acc):
            print("Invalid account number")
        elif acc in accounts:
            print("Account already exists")
        else:
            name = input("Enter name: ")
            balance = float(input("Enter opening balance: "))

            if balance < 0:
                print("Invalid balance")
            else:
                accounts[acc] = BankAccount(
                    acc, name, balance)
                print("Account created successfully")

    elif choice == "2":
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].deposit(amount)
        else:
            print("Account not found")

    elif choice == "3":
        acc = input("Enter account number: ")

        if acc in accounts:
            amount = float(input("Enter amount: "))
            accounts[acc].withdraw(amount)
        else:
            print("Account not found")

    elif choice == "4":
        sender = input("Sender account: ")
        receiver = input("Receiver account: ")

        if sender in accounts and receiver in accounts:
            amount = float(input("Enter amount: "))
            accounts[sender].transfer(
                accounts[receiver], amount)
        else:
            print("Account not found")

    elif choice == "5":
        acc = input("Enter account number: ")

        if acc in accounts:
            accounts[acc].show_balance()
        else:
            print("Account not found")

    elif choice == "6":
        acc = input("Enter account number: ")

        if acc in accounts:
            accounts[acc].show_history()
        else:
            print("Account not found")

    elif choice == "7":
        rate = float(input("Enter new interest rate: "))
        BankAccount.update_interest_rate(rate)

    elif choice == "8":
        print("Total Accounts:", BankAccount.total_accounts)

    elif choice == "9":
        print("Thank you for banking!")
        break

    else:
        print("Invalid choice")


      #  PS C:\Users\VICTUS\Desktop\AKANKSHA PYTHON!!> 

#===== BANK MENU =====
# 1. Create Account
# 2. Deposit
# 3. Withdraw
# 4. Transfer
# 5. Check Balance
# 6. Transaction History
# 7. Update Interest Rate
# 8. Total Accounts
# 9. Exit
# Enter choice: 1
# Enter 10 digit account number: 1234567890
# Enter name: Akanksha
# Enter opening balance: 10000
# Account created successfully