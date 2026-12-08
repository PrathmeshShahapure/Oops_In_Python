# Create a Product class with:
# - Class variable: total_products = 0
# - Instance variables: name, price
# - Increment total_products whenever a product is created.
# - Create a method display_details() to display the product's name and price.

class Product:

    total_products=0
    li=[]

    def __init__(self,name,price):
        self.name=name
        self.price=price

        Product.total_products+=1
        Product.li.append({"Name":self.name,"Price":self.price})


    @classmethod
    def display_all_products(cls):
        for l in cls.li:
            print(l)

    def display_details(self):
        print(f"Name: {self.name}")
        print(f"Price: {self.price}")




p1 = Product("Laptop", 50000)
p2 = Product("Phone", 20000)
p3 = Product("Tablet", 30000)

print(Product.total_products)  # 3
p1.display_details()
Product.display_all_products() 