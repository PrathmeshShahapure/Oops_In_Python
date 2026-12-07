# Create a BankAccount class with:
# 1. account_holder attribute.
# 2. balance attribute.
# 3. deposit(amount) method to add money.
# 4. withdraw(amount) method to deduct money.
# 5. display_balance() method to display the current balance.
# Additional condition: Do not allow withdrawals greater than the available balance.

class BankAccount:
    def __init__(self,account_holder,balance):
        self.balance=balance
        self.account_holder=account_holder

    def deposit(self,amount):
        self.balance+=amount
    
    def withdraw(self,amount):
        if(amount>self.balance):
            print("insufficent Funds")
        else:
            self.balance-=amount

    def display_balance(self):
        print(self.balance)
    
b=BankAccount("prath",1)
b.deposit(5000)
b.withdraw(6000)
b.withdraw(2000)
b.display_balance()