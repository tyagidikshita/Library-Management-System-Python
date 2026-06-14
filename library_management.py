class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False

    def display(self):
        print(f"\nBook ID : {self.book_id}")
        print(f"Title   : {self.title}")
        print(f"Author  : {self.author}")
        print(f"Issued  : {self.issued}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self):
        book_id = int(input("Enter Book ID: "))
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        book = Book(book_id, title, author)
        self.books.append(book)

        print("Book Added Successfully!")

    def display_books(self):
        if len(self.books) == 0:
            print("No Books Available.")
        else:
            for book in self.books:
                book.display()

    def issue_book(self):
        book_id = int(input("Enter Book ID to Issue: "))

        for book in self.books:
            if book.book_id == book_id:
                if not book.issued:
                    book.issued = True
                    print("Book Issued Successfully!")
                else:
                    print("Book Already Issued!")
                return

        print("Book Not Found!")

    def return_book(self):
        book_id = int(input("Enter Book ID to Return: "))

        for book in self.books:
            if book.book_id == book_id:
                if book.issued:
                    book.issued = False
                    print("Book Returned Successfully!")
                else:
                    print("Book Was Not Issued!")
                return

        print("Book Not Found!")

    def search_book(self):
        book_id = int(input("Enter Book ID to Search: "))

        for book in self.books:
            if book.book_id == book_id:
                book.display()
                return

        print("Book Not Found!")


library = Library()

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. Display Books")
    print("3. Issue Book")
    print("4. Return Book")
    print("5. Search Book")
    print("6. Exit")

    choice = int(input("Enter Your Choice: "))

    if choice == 1:
        library.add_book()

    elif choice == 2:
        library.display_books()

    elif choice == 3:
        library.issue_book()

    elif choice == 4:
        library.return_book()

    elif choice == 5:
        library.search_book()

    elif choice == 6:
        print("Thank You!")
        break

    else:
        print("Invalid Choice!")