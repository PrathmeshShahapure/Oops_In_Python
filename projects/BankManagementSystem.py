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

    @classmethod
    def change_bank_name(cls, new_name):
        cls.bank_name = new_name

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
       
    @staticmethod
    def is_valid_pin(pin):
        return len(pin) == 4 and pin.isdigit()
    
    def change_pin(self,old_pin, new_pin):
        if(old_pin != self.__pin ):
            print("Old Pin is incorrect ")
        elif not BankAccount.is_valid_pin(new_pin):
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

    def __str__(self):
        return f"{self.account_type()} | {self.account_number} | {self.holder_name} | {self.balance}"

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


class Customer:

    def __init__(self,customer_id ,name):
        self.customer_id=customer_id
        self.name=name
        self.accounts=[]

    def add_account(self,account):
        self.accounts.append(account)

    def total_balance(self):
        s=0
        for i in self.accounts:
            s+=i.balance
        return s

class Bank:

    def __init__(self,name):
        self.name=name
        self.customers=[]

    def add_customer(self,customer):
        self.customers.append(customer)

    def find_account(self,account_number):
        for i in self.customers:
            for j in i.accounts:
                if(j.account_number==account_number):
                    return j
        return None

    def transfer(self,from_no, to_no, amount, pin):
        f=self.find_account(from_no)
        t= self.find_account(to_no)
        if not f:
             print(f" Acc {from_no} not found")
             return False
        
        elif not t:
             print(f" Acc {to_no} not found")
             return False

        if f.withdraw(amount,pin):
            t.deposit(amount)
            return True
        else :
            print("Transfer failed")
            return False

        
    def __len__(self):
        return len(self.customers)




        