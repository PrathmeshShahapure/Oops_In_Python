# Constructor attributes:
# - member_id
# - name
# - email
# - phone
# - borrowed_books (default empty list)
# Methods:
# - display_details()
# - borrow_book(book_id)
# - return_book(book_id)
# One challenge: In return_book(book_id), what should happen if that book ID isn't present in the member's borrowed-books list?

class Member:
    def __init__(self,member_id,name,email,phone,borrowed_books=None):
        self.member_id=member_id
        self.name=name
        self.email=email
        self.phone=phone
        self.borrowed_books=borrowed_books
        self.borrowed_books = borrowed_books if borrowed_books is not None else []

    def display_details(self):
                print(f""" 
------ Member Details ------ 
ID: {self.member_id} 
Name: {self.name} 
Email: {self.email} 
Phone: {self.phone} 
Borrowed Book: {self.borrowed_books}
""")

    def borrow_book(self,book_id):
           self.borrowed_books.append(book_id)


    def return_book(self,book_id):
           if book_id in self.borrowed_books:
                  self.borrowed_books.remove(book_id)
           else:
                  print("Invalid Book id")

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "borrowed_books": self.borrowed_books
        }

    