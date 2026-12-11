
class BankAccount:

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
        elif amount <= 0:
            print("Invalid amount")
        elif amount > self.__balance:
            print("Insufficient balance")
        else :
            self.__balance-=amount
            print(f"Your account is debited by {amount} .\n Avaliable Balance is {self.__balance}")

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


        