# Python doesn't support true overloading (a second def with the same name replaces the first), 
# but there are three common ways to get the same effect.

# 1. Default arguments

class Cal:
    def Add(self,a,b,c=0):
        return a+b+c

a=Cal()
print(a.Add(3,4))
print(a.Add(3,4,2))

# 2. *args (any number of arguments)

class Calculator:
    def add(self, *args):
        return sum(args)

calc = Calculator()
print(calc.add(2, 3))          # 5
print(calc.add(2, 3, 4, 5))    # 14
print(calc.add(2.5, 3.5))      # 6.0

# 3. Checking the type inside the method