from exceptions import BookNotFoundError

from book import Book 
from member import Member
from borrow_record import  BorrowRecord 
from library import Library 

library= Library()

book1=Book(1,"python Basics","John Smith",5)
member1=Member(101,"Habiba")
record1=BorrowRecord(1,book1.book_id,member1.member_id)

library.add_book(book1)
library.add_member(member1)

print("\nAll Books:")
library.display_books()

print("\nBorrow Record:")
record1.display_record()




while True:
    print("\n==== library menu ====")
    print("1. view Books")
    print("2.search Book")
    print("3. Add Book")
    print("4. Save Books")
    print("5. save Members")
    print("6. Exit")

    choice = input("Enter your choice:")

    if choice =="1":
        library.display_books()


    elif choice =="2":
        try:
           title=input("Enter book title:")

           result=library.search_book(title)
           result.display_info()

        except BookNotFoundError as e:
            print(e)   




    elif choice=="3":
       
       try:  
           book_id=int(input("Enter Book ID:"))
           title= input("Enter Title:")
           author=input("Enter Author:")
           copies=int(input("Enter Copies:"))

           new_book = Book(book_id,title,author,copies)
           library.add_book(new_book)
       except ValueError:
           print("Invalid input.Book ID and Copies must be numbers.")   

    
    
    elif choice=="4":
        library.save_books()   


    elif choice =="5":
        library.save_members()    
    
    elif choice=="6":    
        print("Goodbye.")
        break        

    
        
   