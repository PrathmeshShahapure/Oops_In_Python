from abc import ABC,abstractmethod 
class BankAccount(ABC):

    bank_name="State Bank"
    total_accounts=0

    def __init__(self,account_number,holder_name,pin,balance=0):
        self.account_number=account_number
        self.holder_name=holder_name
        self.__pin=pin
        self.__balance=balance
        BankAccount.total_accounts+=1

    @property
    def balance(self):
        return self.__balance

    def deposit(self,amount):
        if(amount<=0):
            print("Please Enter a Valid Amount ")
        else :
            self.__balance+=amount
            print(f"Your account is credited by {amount} .\n Avaliable Balance is {self.__balance}")
    
    def withdraw(self,amount,pin):
        if not  self.verify_pin(pin):
          print("Incorrect Pin")
          return False
        elif amount <= 0:
            print("Invalid amount")
            return False
        elif amount > self.withdraw_limit():
            print("Insufficient balance")
            return False
        else :
            self.__balance-=amount
            print(f"Your account is debited by {amount} .\n Avaliable Balance is {self.__balance}")
            return True

    def display_info(self):
        print(f"Account: {self.account_number} | Name: {self.holder_name} | Balance: {self.__balance}")

    def verify_pin(self,pin):
        if self.__pin == pin:
            return True
        else:
            return False

    def change_pin(self,old_pin, new_pin):
        if(old_pin != self.__pin ):
            print("Old Pin is incorrect ")
        elif (len(new_pin)!=4 or not new_pin.isdigit() ):
            print("New Pin Must have Length 4 and it should be of all numbers ")
        else:
            self.__pin =new_pin
            print("Your Pin has been changed Successfully ")

    @abstractmethod
    def withdraw_limit(self):
       pass

    @abstractmethod
    def account_type(self):
        pass

class SavingsAccount(BankAccount):

    def __init__(self,account_number, holder_name, pin, balance=0, interest_rate=4):
        super().__init__(account_number, holder_name, pin, balance)
        self.interest_rate=interest_rate

    def add_interest(self):
        interest=self.balance*self.interest_rate/100
        self.deposit(interest)

    def withdraw_limit(self):
        return self.balance-1000
    
    def account_type(self):
        return "Savings"

class CurrentAccount(BankAccount):

    def __init__(self,account_number, holder_name, pin, balance=0, business_name=""):
        super().__init__(account_number, holder_name, pin, balance)
        self.business_name=business_name

    def show_business(self):
        print(f"Business: {self.business_name}")

    def account_type(self):
        return "Current"

    def withdraw_limit(self):
        return self.balance+5000
    
try:
    a1 = BankAccount(1001, "Amit", "1111", 2000)
except TypeError:
    print("Cannot create a BankAccount object directly")

s1 = SavingsAccount(2001, "Rahul", "1234", 5000)
c1 = CurrentAccount(3001, "Priya", "4321", 10000, "Priya Traders")

for acc in [s1, c1]:
    print(acc.account_type(), acc.withdraw_limit())

print("Total accounts:", BankAccount.total_accounts)