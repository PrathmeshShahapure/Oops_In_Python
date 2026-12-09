from models.book import Book
from models.member import Member
from models.transaction import Transaction
from services.library import Library




book1 = Book("B001", "Atomic Habits", "James Clear", "Self-help")
member1 = Member("M001", "Rahul", "rahul@gmail.com", "9876543210")

library=Library()


library.add_book(book1)
library.add_member(member1)

library.issue_book("B001", "M001")

# print(book1.is_available)
# print(member1.borrowed_books)

library.return_book("B001", "M001")

print(book1.is_available)
print(member1.borrowed_books)

library.return_book("B002", "M001")
transaction = library.transactions["T001"]

fine = transaction.calculate_transaction_fine()

print("Fine:", fine)
