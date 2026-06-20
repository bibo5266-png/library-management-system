class Member :
 def __init__(self,member_id,name):
   self. member_id = member_id
   self.name = name 
   self.borrowed_books = []
 

 def display_member(self):
    print(f"Member ID:{self.member_id}")
    print(f"Name:{self.name}")
    print(f"Borrowed books:{self.borrowed_books}")

 def update_name(self,new_name):
    self.name = new_name

 def borrow_book(self,book_title):
    self.borrowed_books.append(book_title)

 def return_book(self,book_title):
    if book_title in self.borrowed_books:
       self.borrowed_books.remove(book_title)
    else:
        print("this book was not borrowed by this number.")


    


     
