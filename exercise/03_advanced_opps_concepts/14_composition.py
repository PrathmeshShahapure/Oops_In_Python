# Composition means building a class using objects of other classes.
# Inheritance	                                 Composition
# Represents an IS-A relationship         Represents a HAS-A relationship
# A child inherits from a parent	      A class contains another class's object
# Car is a Vehicle	                      Car has an Engine

# Engine
# - Attribute: horsepower
# - Method: start() → prints "Engine started"
# Car
# - Attributes: brand, engine
# - The constructor should accept brand and an Engine object.
# - Method: start_car() → calls the Engine's start() method.
# - Method: display_details() → displays brand and engine horsepower.

class Engine:

    def __init__(self,horsepower):
        self.horsepower=horsepower 

    def start(self):
        print(" Engine Started")

class Car:

    def __init__(self,brand,engine):
        self.brand=brand
        self.engine=engine

    def start_car(self):
        self.engine.start()

    def display_details(self):
        print("Brand:", self.brand)
        print("Horsepower:", self.engine.horsepower)




engine = Engine(150)

car = Car("Toyota", engine)

car.start_car()
car.display_details()