# Implement this class:
# Attribute	Initial value
# transaction_id	Constructor argument
# book_id	Constructor argument
# member_id	Constructor argument
# issue_date	Today's date
# due_date	Issue date + 14 days
# return_date	None

# Implement two methods:
# 1. mark_as_returned() — sets return_date to today's date.
# 2. display_details() — displays all transaction information.
# One additional challenge: Import date and timedelta from datetime yourself.

from datetime import date, timedelta

class Transaction:

    def __init__(self,transaction_id,book_id,member_id):
        self.transaction_id=transaction_id
        self.book_id=book_id
        self.member_id=member_id
        self.issue_date= date.today()
        self.due_date= self.issue_date + timedelta(days=14)
        self.return_date=None

    def mark_as_returned(self):
        self.return_date=date.today()

    def display_details(self):
                        print(f""" 
------ Transaction Details ------ 
ID: {self.transaction_id} 
Book ID: {self.book_id} 
Member ID: {self.member_id} 
Issue Date: {self.issue_date} 
Due Date: {self.due_date} 
Return Date: {self.return_date}
""")

        