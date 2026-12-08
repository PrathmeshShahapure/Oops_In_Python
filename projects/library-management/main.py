from models.book import Book
from models.member import Member
from models.transaction import Transaction

book = Book("B001", "Atomic Habits", "James Clear", "Self-help")
member = Member("M001", "Rahul", "rahul@gmail.com", "9876543210")

transaction = Transaction("T001", book.book_id, member.member_id)

book.mark_as_issued()
member.borrow_book(book.book_id)

transaction.display_details()
member.display_details()
book.display_details()