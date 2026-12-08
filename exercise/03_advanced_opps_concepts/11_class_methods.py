
# Instance method → Works with an individual object's data (self).
# Class method → Works with class-level data (cls).
# Static method → Doesn't automatically receive self or cls. 

# Instance methods receive the object as self. They can read and change that particular object's data, and can reach class data too.
# Class methods receive the class as cls. They can't see any particular object's data, but they can work with class-level state. Their most common use is as alternative constructors
# Static methods receive nothing automatically. They're ordinary functions placed inside the class because they logically belong there.

# Create an Employee class.

# Requirements:
# 1. Create a class variable employee_count = 0.
# 2. Every time an employee object is created, increment the count.
# 3. Create a class method called get_employee_count().
# 4. Return the total number of employees

class Employee:
    employee_count=0 # class attribute 

    def __init__(self,name,role):
        Employee.employee_count+=1
        self.name=name
        self.role=role
        
    @classmethod
    def get_employee_count(cls): # class method
        return cls.employee_count

e1=Employee("prath","Founder")
e2=Employee("Pratik","Gynac")

print(e1.get_employee_count())
print(e2.get_employee_count())

e3 = Employee("Amit", "Developer")
print(Employee.get_employee_count())  # 3

# cls is the class itself, passed in automatically, just as self is the object. If you call Employee.get_employee_count(), then cls is Employee. The name is only a convention, but stick with it.