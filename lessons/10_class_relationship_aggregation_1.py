
class Customer():
    def __init__(self,name,gender,address):
        self.name=name
        self.gender=gender
        self.address=address


# customer ** HAS A ** address

class Address():
    def __init__(self,city,state):
        self.city=city
        self.state=state

add=Address("kolhapur","Maharastra")
cust=Customer("Prath","Male",add)

print(cust.address.state)
print(cust.address.city)