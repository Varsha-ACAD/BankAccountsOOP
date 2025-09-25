from address import Address

class BankAccount(Address): 
    def __init__(self, holder_name, line1, line2, city, zip_code, pin, balance = 0, account_type="Savings"):
        # calling the init function of the parent class (super class)
        super().__init__(line1, line2, city, zip_code)
        self.holder_name = holder_name
        self.pin = pin
        self.balance = balance
        self.account_type = account_type

    def deposit(self, amount):
        if amount > 0:
            self.balance += amount
            print(f"Deposited {amount}. New balance: {self.balance}")

    def withdraw(self, amount):
        if 0 < amount <= self.balance:
            self.balance -= amount
            print(f"Withdrew {amount}. New balance: {self.balance}")
        else:
            print("Insufficient balance or invalid amount.")

    def check_balance(self):
        print(f"Current balance: {self.balance}")