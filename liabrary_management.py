
class Book:
    def __init__(self, title):
        self.title = title
        self.issued = False


class Member:
    def __init__(self, name):
        self.name = name


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(book.title, "added successfully.")

    def issue_book(self, title):
        for book in self.books:
            if book.title == title and not book.issued:
                book.issued = True
                print(title, "issued successfully.")
                return
        print("Book not available.")

    def return_book(self, title):
        for book in self.books:
            if book.title == title and book.issued:
                book.issued = False
                print(title, "returned successfully.")
                return
        print("Book was not issued.")

    def display_available_books(self):
        print("\nAvailable Books:")
        for book in self.books:
            if not book.issued:
                print(book.title)


# Creating Library
library = Library()

# Adding Books
library.add_book(Book("Python Programming"))
library.add_book(Book("Data Structures"))
library.add_book(Book("Machine Learning"))

# Display Available Books
library.display_available_books()

# Issue a Book
library.issue_book("Python Programming")

# Display Available Books
library.display_available_books()

# Return a Book
library.return_book("Python Programming")

# Display Available Books
library.display_available_books()