class Library:
    def __init__(self,availablebooks):
        self.books=availablebooks
    def display(self):
        print("\nBooks available in the library:")
        for idx, book in enumerate(self.books,1):
            print(f"{idx}.{book}")
    def borrow_book(self,book):
        if book in self.books:
            self.books.remove(book)
            print(f"\nyou have borrowed '{book}'. Please return it on time!")
            return True
        else:
            print(f"\nsorry, '{book}' is not available right now.")
            return False
    def return_book(self,book):
        self.books.append(book)
        print(f"\n Thank you for returning '{book}'!")
class Student:
    def __init__(self):
        self.borrowed_books=[]
    def request_book(self):
        return input("enter your book name")
    def return_book(self):
        return input("enter book name")
def main():
    library = Library(["Python Basics","Data Structure","Algorithm","Machine Learning"])
    student=Student()
    while True:
        print("\n==== Student Library Menu ====")
        print("1. Display all available books")
        print("2. Borrow a book")
        print("3. Return a book")
        print("4. Exit")
        choice = input("Enter your choice:")
        if choice == '1':
            library.display()
        elif choice == '2':
            book = student.request_book()
            if library.borrow_book(book):
                student.borrowed_books.append(book)
        elif choice =='3':
            book=student.return_book()
            if book in student.borrowed_books:
                library.return_book(book)
                student.borrowed_books.remove(book)
            
        else:
            print("Invalid choice")
            exit(0)
if __name__=="__main__":
    main()

        
