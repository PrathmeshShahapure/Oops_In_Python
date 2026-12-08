# Encapsulation is about protecting data inside a class.
# It means keeping data (properties) and methods together in a class, while controlling how the data can be accessed from outside the class.
# This prevents accidental changes to your data and hides the internal details of how your class works.


# Abstraction  is the process of hiding implementation details and exposing only the essential functionality of an object.
#  It focuses on what an object does rather than how it performs the operation.

from abc import ABC,abstractmethod 

class Vehical(ABC):

    @abstractmethod
    def start():
        pass

class Car(Vehical):

    def start(self):
        print("Car engine started! ")


class Bike(Vehical):

    def start(self):
        print("Bike engine started! ")

c1=Car()
c1.start()

b1=Bike()
b1.start()

