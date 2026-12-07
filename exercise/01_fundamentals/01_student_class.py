# Create a Student class with name, age, and marks attributes. Add a method called display_details() that prints all student information.

class Student :
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks

    def display_details(self):
        print(f"Name = {self.name } Age ={self.age} Marks = {self.marks} ")

s=Student("Sura",21,80)
s.display_details()