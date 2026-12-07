# Exercise 05 — Library Book Management

# Create a Book class with:

# Attributes:
# - title
# - author
# - is_available (default should be True)
# Methods:
# 1. display_details() — Display book information.
# 2. borrow_book() — Change availability to False if the book is available.
# 3. return_book() — Change availability to True if the book is borrowed.

class Book:
    def __init__(self,title,author,is_available=True):
        self.title=title
        self.author=author
        self.is_available=is_available

    def display_details(self):
        print(f'Book: {self.title} author: {self.author} Is Available : {self.is_available}')

    def borrow_book(self):
        if self.is_available:
            self.is_available = False
            print("Book Borrowed Successfully ")
        else:
            print("Book is already borrowed")

    def return_book(self):
        self.is_available = True


book = Book("Atomic Habits", "James Clear")

book.display_details()
book.borrow_book()
book.display_details()
book.return_book()
book.display_details()