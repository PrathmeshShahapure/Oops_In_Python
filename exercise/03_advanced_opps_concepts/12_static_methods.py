# Calculator Utilities
# Create a Calculator class with:
# 1. A static method add(a, b) that returns the sum.
# 2. A static method subtract(a, b) that returns the difference.
# 3. A static method multiply(a, b) that returns the product.

class Calculator:

    @staticmethod
    def add(a,b):
        return a+b

    @staticmethod
    def subtract(a,b):
            return a-b

    @staticmethod
    def multiply(a,b):
            return a*b


print(Calculator.add(10, 5))       # 15
print(Calculator.subtract(10, 5))  # 5
print(Calculator.multiply(10, 5))  # 50


# Note:
# Instance method → self
# Class method → cls
# Static method → neither self nor cls