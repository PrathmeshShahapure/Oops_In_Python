# Create three classes:
# - CreditCard
# - UPI
# - NetBanking
# Each class should have a method:
# def pay(self, amount):    ...
# Each method should print a different payment message.

class CreditCard:

    def pay(self,amount):
        self.amount=amount
        print(f"Paid {self.amount} using Credit Card")


class UPI:
    def pay(self,amount):
        self.amount=amount
        print(f"Paid {self.amount} using UPI ")


class NetBanking:
    def pay(self,amount):
        self.amount=amount
        print(f"Paid {self.amount} using  NetBanking")

payments = [
    CreditCard(),
    UPI(),
    NetBanking()
]

for payment in payments:
    payment.pay(1000)