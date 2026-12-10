# Build a Library Management System that runs in the terminal. It's easy to picture, and every OOP concept fits naturally:

# Concept	Where you'll use it
# Class and object	Book, Member, Library
# Encapsulation	A book's availability is private and changes only through borrow() and return_item()
# Inheritance	Book and DVD inherit from LibraryItem
# Polymorphism	Book and DVD calculate late fees differently
# Abstraction	LibraryItem says every item must have a late_fee() method
from abc import ABC,abstractmethod
class LibraryItem(ABC):
    def __init__(self,title):
        self.title=title
        self.__isAvailable=True

    def borrow(self):
        if not self.__isAvailable:
            print(f"Item {self.title} is already borrowed")
            return False
        self.__isAvailable=False
        return True

    def return_item(self):
        if  self.__isAvailable:
            print(f"Item {self.title} is already returned")
            return False
        self.__isAvailable=True
        return True

    def isAvailable(self):
        return self.__isAvailable
    
    @abstractmethod
    def late_fee(self,days):
        pass

class Book(LibraryItem):
    def __init__(self,title,author):
        super().__init__(title)
        self.author=author
        

    def show(self):
       status='available' if self.isAvailable() else 'not available'
       print(f"The Book {self.title} by {self.author} is {status}")

    def late_fee(self, days):
       return  2*days if days>0 else 0
       

class DVD(LibraryItem):

    def __init__(self,title,duration):
        super().__init__(title)
        self.duration=duration

    def show(self):
       status='available' if self.isAvailable() else 'not available'
       print(f"The DVD {self.title} is {status} and its duration is {self.duration}")

    def late_fee(self, days):
       return  5*days if days>0 else 0



class Member:
    def __init__(self,name):
        self.name=name
        self.borrowed=[]

    def borrow_item(self,item):
        if item.borrow():
            self.borrowed.append(item)
            print(f"{self.name} borrowed {item.title}")

    def return_item(self,item):
        if item in self.borrowed:
            item.return_item()
            self.borrowed.remove(item)
            print(f"{item.title} returned by {self.name}")
        else:
            print(f"{self.name} doesn't have {item.title}")


class Library:
    def __init__(self):
        self.items = []      
        self.members = []    

    def add_item(self, item):
        if  item in self.items:
            print(f"{item.title} already Exist")
            return
        self.items.append(item)

    def add_member(self, member):
        if  member in self.members:
            print(f"{member.name} already Exist")
            return
        self.members.append(member)

    def show_items(self):
        for i in self.items:
            i.show()

    def find_item(self, title):
        for item in self.items:
            if item.title.lower() == title.lower():
                return item
        return None
    
library = Library()
library.add_item(Book("Chhava", "Shivaji Sawant"))
library.add_item(DVD("Interstellar", 169))
member = Member("Asha")
library.add_member(member)

while True:
    print("\n1. Show items  2. Borrow  3. Return  4. Exit")
    choice = input("Choose: ")

    if choice == "1":
        library.show_items()
    elif choice == "2":
        title = input("Which item do you want? ")
        item = library.find_item(title)
        if item:
            member.borrow_item(item)
        else:
            print("Item not found")
    elif choice == "3":
        title = input("Which item are you returning? ")
        item = library.find_item(title)
        if item:
            member.return_item(item)
        else:
            print("Item not found")
    elif choice == "4":
        break
    else:
        print("Invalid choice")
        


        