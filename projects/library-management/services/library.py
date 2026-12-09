from models.book import Book
from models.member import Member
from models.transaction import Transaction

class Library:

    transaction_counter=0 
    
    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = {}    

    def add_book(self,book):
        if book.book_id  in self.books:
            print("Book already Exist ")
            return
        self.books[book.book_id]=book
        print("Book added Successfully")

    def remove_book(self,book_id):
        if book_id in self.books:
            if self.books[book_id].is_available:
                self.books.pop(book_id)
                print("Book removed successfully!")
            else:
                print("Book is not Available")
                return
        else :
            print("Book not Found")
            return

    def search_book(self,book_id):
        return self.books.get(book_id)

    def display_books(self):
        if len(self.books) <1:
            print("No books available in library")
            return

        for book in self.books.values():
           book.display_details()

    def add_member(self,member):
        if member.member_id in self.members:
            print("Member already Exists")
            return
        else:
            self.members[member.member_id]=member
            print("Member added Successfully")

    def search_member(self,member_id):
        return self.members.get(member_id)

    def display_members(self):
        if len(self.members)<1:
            print("No Members available in library")
            return 
        for mem in  self.members.values():
            mem.display_details()

    def issue_book(self, book_id, member_id):

        if book_id not in self.books:
            print("Book is not present in Library")
            return 
        
        if member_id not in self.members:
            print("User is not a Member of Library ")
            return 
        
        avaiable =self.books[book_id].is_available
        if not avaiable:
            print("Book is not available")
            return

        self.books[book_id].mark_as_issued()
        self.members[member_id].borrow_book(book_id)

        Library.transaction_counter+=1
        transaction_id= f"T{Library.transaction_counter:03d}"

        t=Transaction(transaction_id,book_id,member_id)
        self.transactions[transaction_id]=t

        print(f"Book issued successfully! Transaction ID: {transaction_id}")


    def return_book(self,book_id,member_id):
        if book_id not in self.books:
            print(" The Book is not from this Library")
            return  
        
        if member_id not in self.members:
            print("Your are not a Member of Library ")
            return     


        for trans in self.transactions.values():
            if trans.book_id==book_id and trans.member_id==member_id :
                if(trans.return_date is not None):
                    print("Book is already returned !!!")
                    return 
                
                trans.mark_as_returned()
                self.books[book_id].mark_as_available()
                self.members[member_id].return_book(book_id)
                print("Book returned successfully!")
                return
        print("No active transaction found for this member and book.")


    def search_transaction(self,transaction_id):
        return self.transactions.get(transaction_id)

    def display_transactions(self):
        for i in self.transactions.values():
            i.display_details()







   

    


     


