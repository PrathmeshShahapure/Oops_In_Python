# Task: Create a shape calculator.

# Requirements:
# 1. Create an abstract class called Shape.
# 2. Declare an abstract method called area().
# 3. Create two child classes: Rectangle and Circle.
# 4. Implement area() in both child classes.
# Use:
# - Rectangle area = length × width
# - Circle area = π × radius²

from abc import ABC,abstractmethod
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass

class Rectangle(Shape):

    def __init__(self,a,b):
        self.a=a
        self.b=b

    def area(self):
        return self.a*self.b

class Circle(Shape):

    def __init__(self,r):
        self.r=r

    def area(self):
        return 3.14*self.r*self.r
   
rectangle = Rectangle(10, 5)
circle = Circle(7)

print(rectangle.area()) 
print(circle.area())