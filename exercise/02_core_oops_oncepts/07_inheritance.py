# Create a parent class called Vehicle.

# Vehicle attributes:
# - brand
# - model
# - year
# Vehicle method:

# - display_info() — Display all vehicle details.

# Now create two child classes:
# - Car
# - Bike
# Requirements:
# 1. Both classes should inherit from Vehicle.
# 2. Car should have an additional number_of_doors attribute.
# 3. Bike should have an additional bike_type attribute.
# 4. Both should reuse the parent's display_info() method.

class Vehicle:

    def __init__(self,brand,model,year):
        self.brand=brand
        self.model=model
        self.year=year

    def display_info(self):
        print(f'Brand: {self.brand} Model: {self.model} Year: {self.year}')

class Car(Vehicle):
    def __init__(self, brand, model, year,number_of_doors):
        super().__init__(brand, model, year)
        self.number_of_doors=number_of_doors

class Bike(Vehicle):
    def __init__(self, brand, model, year,bike_type):
        super().__init__(brand,model,year)
        self.bike_type=bike_type

    def display_info(self):
        super().display_info()
        print(f'Bike Type: {self.bike_type}')
                                                                    

car = Car("Toyota", "Fortuner", 2025, 4)
bike = Bike("Yamaha", "R15", 2025, "Sports")

car.display_info()
bike.display_info()

