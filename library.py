import csv 
from exceptions import BookNotFoundError
class Library:
    def __init__(self):
        self.books =[]
        self.members =[]
        self.record =[]
         
    def add_book(self,book):
        self.books.append(book)
        print("Book added successfully.")

    def add_member(self,member):
        self.members.append(member)
        print("Member added successfully.")

    def display_books(self):
        if not self.books:
            print("No books available.")
        else:
            for book in self.books:
                book.display_info() 


    def search_book(self,title):
        for book in self.books:
            if book.title.lower()==title.lower():
                return book 

        raise BookNotFoundError("Book not found.")

    def save_books(self):
        with open("books.csv","w",newline="") as file:
             writer=csv.writer(file)
             writer.writerow(["Book ID","Title","Author","Copies"])

             for book in self.books:
                 writer.writerow([
                     book.book_id,
                     book.title,
                     book.author,
                     book.copies
                 ])
        print("Books saved succssfully.") 


    def save_members(self):
        with open("members.csv","w",newline="") as file:
             writer=csv.writer(file)
             writer.writerow(["Member ID","Name"])

             for member in self.members:
                writer.writerow([
                    member.member_id,
                    member.name
                ])
        print("Mmbers saved successfully.")         


