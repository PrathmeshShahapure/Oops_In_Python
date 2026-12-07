# Create a parent class called Employee.

# Parent attributes:
# - name
# - salary
# Parent method:

# - calculate_bonus() → Returns 5% of salary.

# Now create two child classes:
# 1. Developer → Bonus should be 10%.
# 2. Manager → Bonus should be 20%.
# Both child classes must override calculate_bonus().

class Employee:

    def __init__(self,name,salary):
        self.name=name 
        self.salary=salary 

    def calculate_bonus(self):
        return self.salary*5/100

class Developer(Employee):
    
    def calculate_bonus(self):
        return self.salary*10/100

class Manager(Employee):

    def calculate_bonus(self):
        return self.salary*20/100

dev = Developer("Prath", 50000)
manager = Manager("Rahul", 80000)

print(dev.calculate_bonus())      # 5000
print(manager.calculate_bonus())  # 16000