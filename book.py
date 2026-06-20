class Book:
   def __init__(self,book_id,title,author,copies):
      self.book_id = book_id
      self.title = title
      self.author = author
      self.copies = copies
   def display_info(self):
        print(f"Book ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Copies: {self.copies}")


   def update_title(self,new_title):
       self.title=new_title

   def update_author(self,new_author):
       self.author= new_author

   def update_copies(self,new_copies):
       self.copies = new_copies        


