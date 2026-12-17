class Bank_account:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount
        print(f"Deposited: {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")

class Savings_account(Bank_account):
    def __init__(self, balance, min_balance):
        # I used super.init() based on a research this allows us to update the code from the parent class without impacting the child class.
        super().__init__(balance)
        self.min_balance = min_balance

    def withdraw(self, amount):
        if self.balance - amount < self.min_balance:
            print("Insufficient funds, the minimum balance requirement is not met")
        else:
            self.balance -= amount
            print(f"Withdrew: {amount}. New balance: {self.balance}")

bank_acc = Bank_account(1000)
bank_acc.deposit(500)
bank_acc.withdraw(200)
savings_acc = Savings_account(1000, 500)
savings_acc.deposit(500)
savings_acc.withdraw(200)
savings_acc.withdraw(1000)  # This should trigger the insufficient funds message due to min_balance constraint
