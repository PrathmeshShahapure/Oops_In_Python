# Create an Employee class with:
# 1. name
# 2. employee_id
# 3. salary
# Implement these methods:
# - display_details() – Display employee information.
# - annual_salary() – Calculate and return annual salary.
# - increase_salary(percentage) – Increase salary by the given percentage.

class Employee:
    def __init__(self,name,employee_id,salary):
        self.name=name
        self.employee_id=employee_id
        self.salary=salary

    def display_details(self):
        print(f'name: {self.name} id:{self.employee_id} salary: {self.salary}')

    def  annual_salary(self):
        return f"Annual Salary : {self.salary*12}" 

    def increase_salary(self,percentage):
         add=self.salary*percentage/100
         self.salary+=add

e = Employee("Prath", 101, 30000)

e.display_details()
print(e.annual_salary())

e.increase_salary(10)
e.display_details()


    


        