# Create a Rectangle class with:
# 1. length
# 2. width
# Implement these methods:
# - area() — Return length × width.
# - perimeter() — Return 2 × (length + width).
# - is_square() — Return True if length and width are equal, otherwise False.

class Rectangle:
    def __init__(self,length,width):
        self.length=length
        self.width=width

    def area(self):
        return self.length*self.width

    def perimeter(self):
        return (self.length+self.width)*2

    def is_square(self):
            if(self.width==self.length):
                 return True
            else :
                 return False
        



r = Rectangle(10, 10)

print(r.area())       # 100
print(r.perimeter())  # 40
print(r.is_square())  # True