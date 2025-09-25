from account import BankAccount
from address import Address

class Bank(Address):
    def __init__(self, name, ifsc_code, line1, line2, city, zip_code):
        # calling the init function of the parent class (super class)
        super().__init__(line1, line2, city, zip_code)
        self.name = name
        self.ifsc_code = ifsc_code
        self.accounts = []

    def create_account(self, holder_name, line1, line2, city, zip_code, pin, balance=0, account_type="Savings"):
        """Bank is responsible for creating accounts"""
        account = BankAccount(holder_name, line1, line2, city, zip_code, pin, balance, account_type)
        self.accounts.append(account)
        print(f"Account for {holder_name} opened successfully at {self.name}.")
        return account