from bank import Bank

# Create a bank
my_bank = Bank(
    name="Global Bank",
    ifsc_code="GB001234",
    line1="123 Main Street",
    line2="Suite 101",
    city="Metropolis",
    zip_code="123456"
)

print(f"Bank created: {my_bank.name}, IFSC: {my_bank.ifsc_code}, Address: {my_bank}")

# Bank creates accounts
account1 = my_bank.create_account(
    holder_name="Alice Johnson",
    line1="456 Elm Street",
    line2="Apt 7",
    city="Metropolis",
    zip_code="123456",
    pin="1234",
    balance=1000,
    account_type="Savings"
)

account2 = my_bank.create_account(
    holder_name="Bob Smith",
    line1="789 Oak Avenue",
    line2="Apt 12",
    city="Metropolis",
    zip_code="123456",
    pin="5678",
    balance=2000,
    account_type="Checking"
)

# Perform operations
account1.deposit(500)
account1.withdraw(200)
account1.check_balance()

account2.deposit(300)
account2.withdraw(1500)
account2.check_balance()