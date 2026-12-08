# Attribute	Purpose
# book_id	Unique book identifier
# title	Book title
# author	Author's name
# category	Book category
# is_available	Defaults to True

# Implement these three methods:
# - display_details() — display all book information.
# - mark_as_issued() — change availability to False.
# - mark_as_available() — change availability to True.

class Book:

    def __init__(self,book_id,title,author,category,is_available=True):
        self.book_id=book_id
        self.title=title
        self.author=author
        self.category=category
        self.is_available=is_available

    def display_details(self):
        print(f""" 
------ Book Details ------ 
ID: {self.book_id} 
Title: {self.title} 
Author: {self.author} 
Category: {self.category} 
Available: {self.is_available}
""")


    def mark_as_issued(self):
        self.is_available = False

    def mark_as_available(self):
        self.is_available = True

        


book1 = Book("B001", "Atomic Habits", "James Clear", "Self-help")

book1.display_details()

book1.mark_as_issued()
print(book1.is_available)  # False

book1.mark_as_available()
print(book1.is_available)  # True