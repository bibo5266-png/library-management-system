class BorrowRecord:
    def __init__(self,record_id,book_id,member_id,status="Borrowed"):
        self.record_id  = record_id
        self.book_id = book_id
        self.member_id = member_id
        self.status = status

    def display_record(self):
        print(f"Record ID:{self.record_id}")
        print(f"Book ID:{self.book_id}")
        print(f"Member ID:{self.member_id}")
        print(f"Status:{self.status}")

    def update_status(self, new_status):
        self.status= new_status

    def close_record(self):
        self.status = "Returned"

    def create_record(self):
        print("Borrow record created successfully.")                 