# Create a BankAccount class.

# Requirements:
# 1. account_holder should be public.
# 2. balance should be private.
# 3. Create a deposit(amount) method.
# 4. Create a withdraw(amount) method.
# 5. Create a get_balance() method to retrieve the balance.
# Important conditions:
# - Don't allow direct access to the private balance using the normal attribute name.
# - Don't allow negative deposits.
# - Don't allow withdrawals greater than the available balance.


class BankAccount:
    def __init__(self,account_holder,balance):
        self.__balance=balance
        self.account_holder=account_holder

    def deposit(self,amount):
        if(amount<=0):
            print("Enter a Valid amount")
        else:
            self.__balance+=amount
    
    def withdraw(self,amount):
        if(amount>self.__balance):
            print("insufficent Funds")
        elif amount > self.__balance:
           print("Insufficient funds")
        else:
           self.__balance -= amount

    def get_balance(self):
        print(self.__balance)
    
b=BankAccount("prath",6000)
b.deposit(-5000)
b.deposit(500)
b.withdraw(10000)
b.withdraw(2000)
b.get_balance()