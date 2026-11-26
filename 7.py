class BankAccount:
    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        self.balance -= amount

    def display_balance(self):
        print("Remaining Balance:", self.balance)


account = BankAccount(1000)

account.deposit(500)
account.withdraw(200)
account.deposit(300)
account.withdraw(400)

account.display_balance()