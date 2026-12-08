
class Customer:
    def __init__(self,name,age,address):
        self.name=name
        self.age=age
        self.address=address

    def edit_profile(self,new_name,new_age,new_city):
        self.name=new_name
        self.age=new_age
        self.address.change_city(new_city)
    
    



class Address:
    def __init__(self,city):
        self.city=city

    def change_city(self,new_city):
        self.city=new_city


add=Address("Bengalore")
cust=Customer("prath",22,add)
print(cust.name)
print(cust.address.city)

cust.edit_profile("Pratik",18,'Vaibhavwadi')
print(cust.name)
print(cust.address.city)