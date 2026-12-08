
# Method overriding is an OOP concept in which a child class provides its own implementation of a method that is 
# already defined in its parent class.

# In simple words:
# The child class replaces the inherited method's behaviour with its own behaviour.

class Phone():

    def __init__(self,phone,price,model):
        self.phone=phone
        self.__price=price
        self.model=model

    def buy(self):
        print("BUying a Phone")


class Smartphone(Phone):

    def buy(self):
        print("BUying a Smartphone")

s=Smartphone("Iphone",150000,17)
s.buy()

