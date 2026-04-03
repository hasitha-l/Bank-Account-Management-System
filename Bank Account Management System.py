class Bank_Account:
    def __init__(self, account_number, balance=0):
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print("Deposit successful.")
            print("Current balance:", self.balance)
        else:
            print("Invalid deposit amount.")

    def withdraw(self, amount):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                print("Withdrawal successful.")
                print("Current balance:", self.balance)
            else:
                print("Insufficient balance.")
        else:
            print("Invalid withdrawal amount.")

    def transfer(self, amount, recipient_account):
        if amount > 0:
            if self.balance >= amount:
                self.balance -= amount
                recipient_account.balance += amount
                print("Transfer successful.")
                print("Current balance:", self.balance)
            else:
                print("Insufficient balance.")
        else:
            print("Invalid transfer amount.")
            
    def check_balance(self, account_number):
        account = self.get_account(account_number)
        if account:
          print("Current balance:", account.balance)
        else:
          print("Account not found.")


class Bank:
    def __init__(self):
        self.accounts = {}

    def create_account(self, account_number, initial_deposit):
        if account_number not in self.accounts:
            if initial_deposit >= 0:
                self.accounts[account_number] = Bank_Account(account_number, initial_deposit)
                print("Account created successfully.")
            else:
                print("Initial deposit cannot be negative.")
        else:
            print("Account already exists.")

    def get_account(self, account_number):
        return self.accounts.get(account_number, None)


def main():
    bank = Bank()

    while True:
        print("\nBank Account Management System")
        print("1. Create Account")
        print("2. Deposit")
        print("3. Withdraw")
        print("4. Check Balance")
        print("5. Transfer")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            account_number = input("Enter account number: ")
            initial_deposit = float(input("Enter initial deposit amount: "))
            bank.create_account(account_number, initial_deposit)
        elif choice == '2':
            account_number = input("Enter account number: ")
            account = bank.get_account(account_number)
            if account:
                amount = float(input("Enter deposit amount: "))
                account.deposit(amount)
            else:
                print("Account not found.")
        elif choice == '3':
            account_number = input("Enter account number: ")
            account = bank.get_account(account_number)
            if account:
                amount = float(input("Enter withdrawal amount: "))
                account.withdraw(amount)
            else:
                print("Account not found.")
        elif choice == '4':
            account_number = input("Enter account number: ")
            account = bank.get_account(account_number)
            if account:
                print("Current balance:", account.balance)
            else:
                print("Account not found.")
        elif choice == '5':
            from_account_number = input("Enter your account number: ")
            to_account_number = input("Enter recipient's account number: ")
            from_account = bank.get_account(from_account_number)
            to_account = bank.get_account(to_account_number)
            if from_account and to_account:
                amount = float(input("Enter transfer amount: "))
                from_account.transfer(amount, to_account)
            else:
                print("One or both accounts not found.")
        elif choice == '6':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please choose again.")


if __name__ == "__main__":
    main()