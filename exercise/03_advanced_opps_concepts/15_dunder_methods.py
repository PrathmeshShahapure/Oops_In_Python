# Dunder stands for Double Underscore.
# These are special methods in Python whose names begin and end with double underscores.
# __init__()
# __str__()
# __len__()
# __add__()

# Create a ShoppingCart class.

# Requirements:
# 1. __init__() should initialize an empty items list.
# 2. add_item(item) should add an item to the list.
# 3. __len__() should return the number of items.
# 4. __str__() should return a readable list of items.
# 5. __add__() should combine the items of two shopping carts and return a new ShoppingCart object.

class ShoppingCart:

    def __init__(self):
        self.li=[]

    def add_item(self,item):
        self.li.append(item)

    def __len__(self):
        return len(self.li)

    def __str__(self):
        return  str(self.li)

    def __add__(self,other):
        new_cart = ShoppingCart()
        new_cart.li = self.li + other.li
        return new_cart


cart1 = ShoppingCart()
cart1.add_item("Laptop")
cart1.add_item("Mouse")

cart2 = ShoppingCart()
cart2.add_item("Keyboard")

cart3 = cart1 + cart2

print(cart3)
print(len(cart3))