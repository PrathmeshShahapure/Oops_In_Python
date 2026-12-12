from abc import ABC,abstractmethod
class Vehicle(ABC):
    def __init__(self,vehicle_id, brand, daily_rate ):
        
        self.vehicle_id=vehicle_id
        self.brand=brand
        self.daily_rate=daily_rate
        self.__is_available=True

    @property
    def daily_rate(self):
        return   self.__daily_rate

    @daily_rate.setter
    def daily_rate(self,value):
        if value <=0:
            raise ValueError ("Daily rate must be greater than 0")
        else:
            self.__daily_rate=value
        

    def display_details(self):
        return f"Vehical ID: {self.vehicle_id} Brand: {self.brand}  Price Per Day : {self.__daily_rate} Availabilty= {self.__is_available}"
    
    @abstractmethod
    def calculate_rent(self,days):
        if days<1:
            raise ValueError ("Days must be at least 1")
        else:
            return self.__daily_rate*days

    def is_available(self):
        return self.__is_available 

    def mark_rented(self):
        self.__is_available=False

    def mark_returned(self):
        self.__is_available=True
   

class Car(Vehicle):
    def __init__(self,vehicle_id, brand, daily_rate ,seats):
        super().__init__(vehicle_id,brand,daily_rate)
        self.seats=seats

    def calculate_rent(self, days):
        return super().calculate_rent(days)+500

    def display_details(self):
       return f"{super().display_details()} No of Seats: {self.seats}"


class Bike(Vehicle):

    def __init__(self, vehicle_id, brand, daily_rate,helmet_included):
        super().__init__(vehicle_id,brand,daily_rate)
        self.helmet_included=helmet_included

    def calculate_rent(self,days):
        base_rent=super().calculate_rent(days)
        if days>5:
            off=base_rent*10/100
            return base_rent-off
        return base_rent

    def display_details(self):
        status= "available " if self.helmet_included else "not available"
        return f" {super().display_details()} helmet {status} "


class Customer:
  
    def __init__(self,customer_id,name,license_number):
        self.customer_id =customer_id
        self.name=name
        self.__license_number=license_number
        self.__rented_vehicle=None

    @property
    def masked_license(self):
        return f" ****{self.__license_number[-5:]}"
    
    @property
    def rented_vehicle(self):
        return  self.__rented_vehicle

    def assign_vehicle(self,vehicle):
        if  self.rented_vehicle:
            raise ValueError ("Already One Vehical rented")
        self.__rented_vehicle=vehicle

    def release_vehicle(self):
        if not self.rented_vehicle:
             raise ValueError ("Vehical was not rented")
        vehicle = self.__rented_vehicle
        self.__rented_vehicle=None
        return vehicle

class RentalShop:
    def __init__(self):
        self.__vlist={}

    def add_vehicle(self,vehicle):
        if vehicle.vehicle_id in self.__vlist:
            raise ValueError("Can't be Rented already Rented")
        self.__vlist[vehicle.vehicle_id]=vehicle

    def show_available(self):
        for i in self.__vlist.values():
           if i.is_available():
               print(i.display_details())

    

