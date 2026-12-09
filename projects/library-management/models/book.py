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

    
    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "is_available": self.is_available
        }
