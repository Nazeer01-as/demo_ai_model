
# Custom Exception 1
class NegativeAmountException(Exception):
    pass

# Custom Exception 2
class InsufficientBalanceException(Exception):
    pass


class BankAccount:

    def __init__(self):
        self.balance = 0

    # 1. Current Balance
    def current_balance(self):
        print("Current Balance:", self.balance)

    # 2. Update Balance (Deposit)
    def update_balance(self, amount):
        if amount <= 0:
            raise NegativeAmountException(
                "Amount must be greater than zero"
            )

        self.balance += amount
        print("Amount deposited successfully!")

    # 3. Withdraw
    def withdraw(self, amount):
        if amount <= 0:
            raise NegativeAmountException(
                "Withdrawal amount must be positive"
            )

        if amount > self.balance:
            raise InsufficientBalanceException(
                "Insufficient Balance!"
            )

        self.balance -= amount
        print("Withdrawal successful!")


# Main Program
account = BankAccount()

while True:
    print("\n1. Current Balance")
    print("2. Update Balance")
    print("3. Withdraw")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    try:
        if choice == 1:
            account.current_balance()

        elif choice == 2:
            amount = float(input("Enter deposit amount: "))
            account.update_balance(amount)

        elif choice == 3:
            amount = float(input("Enter withdrawal amount: "))
            account.withdraw(amount)

        elif choice == 4:
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

    except NegativeAmountException as e:
        print("Exception:", e)

    except InsufficientBalanceException as e:
        print("Exception:", e)
