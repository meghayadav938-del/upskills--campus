class BankAccount:
    def __init__(self, name, account_number, balance=0):
        self.name = name
        self.account_number = account_number
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"₹{amount} deposited successfully.")

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            print(f"₹{amount} withdrawn successfully.")
        else:
            print("Insufficient balance!")

    def check_balance(self):
        print(f"Current Balance: ₹{self.balance}")


# Dictionary to store multiple accounts
accounts = {}

def create_account():
    name = input("Enter your name: ")
    acc_no = input("Enter account number: ")

    if acc_no in accounts:
        print("Account already exists!")
    else:
        accounts[acc_no] = BankAccount(name, acc_no)
        print("Account created successfully!")

def login():
    acc_no = input("Enter account number: ")

    if acc_no in accounts:
        account = accounts[acc_no]
        print(f"Welcome {account.name}!")

        while True:
            print("\n1. Deposit")
            print("2. Withdraw")
            print("3. Check Balance")
            print("4. Logout")

            choice = input("Enter choice: ")

            if choice == "1":
                amount = float(input("Enter amount: "))
                account.deposit(amount)

            elif choice == "2":
                amount = float(input("Enter amount: "))
                account.withdraw(amount)

            elif choice == "3":
                account.check_balance()

            elif choice == "4":
                print("Logged out successfully!")
                break

            else:
                print("Invalid choice!")

    else:
        print("Account not found!")


# Main program loop
while True:
    print("\n===== Banking System =====")
    print("1. Create Account")
    print("2. Login")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        create_account()

    elif choice == "2":
        login()

    elif choice == "3":
        print("Thank you for using Banking System!")
        break

    else:
        print("Invalid choice!")