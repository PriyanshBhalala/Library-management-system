from abc import ABC, abstractmethod

#custom exceptions
class bookNotAvailableError(Exception):
    pass
class BorrowLimitReachedError(Exception):
    pass
class UserNotFoundError(Exception):
    pass

#Abstract Base Class
class LibraryItem(ABC):

    @abstractmethod
    def borrow(self):
        pass

    @abstractmethod
    def return_item(self):
        pass

    @abstractmethod
    def display_info(self):
        pass

#Book Class
class Book(LibraryItem):
    def __init__(self, id, title, author, total_copies):
        self.id = id
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.available_copies = total_copies

    def borrow(self):
        if self.available_copies <= 0:
            raise bookNotAvailableError(
                f"'{self.title}' is not available."
            )
        self.available_copies -= 1

    def return_item(self):
        if self.available_copies >= self.total_copies:
            print("all copies already returned.")
            return
        self.available_copies += 1

    def display_info(self):
        print(
            f"Book ID: {self.id}\n"
            f"Title: {self.title}\n"
            f"Author: {self.author}\n"
            f"Available: {self.available_copies}/{self.total_copies}"
        )

    def __str__ (self):
        return(f"Book[{self.id}]"
               f"{self.title} by {self.author}"
               f"({self.available_copies}/{self.total_copies})")
    
#Magazine Class
class Magazine(LibraryItem):
    def __init__(self, id, title, issue_no):
        self.id = id
        self.title = title
        self.issue_no = issue_no
    
    def borrow(self):
        print(f"magazine '{self.title}' borrowed.")

    def return_item(self):
        print(f"magazine '{self.title}' returned.")

    def display_info(self):
        print(
            f"Magazine ID: {self.id}\n"
            f"Title: {self.title}"
            f"Issue No: {self.issue_no}"
        )

    def __str__(self):
        return f"magazine[{self.id}] {self.title} Issue-{self.issue_no}"
    
#User Class

class User:

    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name
        self.__borrowed_books = [] #encapsulation

    def get_borrow_books(self):
        return self.__borrowed_books
   
    def can_borrow(self):
        return True
    
    def borrow_book(self, book):

        if book in self.__borrowed_books:
            print("cannot borrow same book twice.")
            return
        
        if not self.can_borrow():
            raise BorrowLimitReachedError(
                f"{self.name}reach borrow limit."
            )
        book.borrow()
        self.__borrowed_books.append(book)

        print(f"{self.name} borrowed '{book.title}'")
    
    def return_book(self, book):

        if book not in self.__borrowed_books:
            print("Book not borrowed by user. ")
            return
        self.__borrowed_books.remove(book)
        book.return_item()

        print(f"{self.name} returned '{book.title}'")

    def display_profile(self):

        print(f"User ID: {self.user_id}")
        print(f"Name: {self.name}")

        print("Borrowed Books:")

        for book in self.__borrowed_books:
            print("-", book.title)

    def __str__(self):
        return (f"user[{self.user_id}]"
                f"{self.name}"
                f"Borrowed:{len(self.__borrowed_books)}")
    
#Student Class

class Student(User):
    MAX_BOOKS = 3

    def can_borrow(self):
        return len(self.get_borrow_books()) < self.MAX_BOOKS
    
#Faculty Class

class Faculty(User):
    MAX_BOOKS = 5

    def can_borrow(self):
        return len(self.get_borrow_books()) < self.MAX_BOOKS
    
#Library Class

class Library:

    def __init__(self):
        self.books = {}
        self.users = {}

    def add_book(self, book):
        self.books[book.id] = book

    def remove_book(self, book_id):
        self.books.pop(book_id, None)

    def register_user(self, user):
        self.users[user.user_id] = user

    def issue_book(self, user_id, book_id):

        if user_id not in self.users:
            raise UserNotFoundError("User not found.")

        user = self.users[user_id]
        book = self.books[book_id]

        user.borrow_book(book)

    def accept_return(self, user_id, book_id):

        if user_id not in self.users:
            raise UserNotFoundError("User not found.")

        user = self.users[user_id]
        book = self.books[book_id]

        user.return_book(book)

#polymorphism Function

def print_item(item):
    item.display_info()

#testing

library = Library()

book1 = Book(101, "Python Basics", "John Smith", 2)
book2 = Book(102, "Data Structures", "Alice Brown", 1)

mag1 = Magazine(201, "Tech Monthly", 45)

library.add_book(book1)
library.add_book(book2)

student = Student(1, "Rahul")
faculty = Faculty(2, "Dr.Sharma")

library.register_user(student)
library.register_user(faculty)

try:
    library.issue_book(1, 101)
    library.issue_book(1, 102) 

except (bookNotAvailableError,
        BorrowLimitReachedError,
        UserNotFoundError) as e:
    print("Error:", e)

print("\n--- Book Info ---")
print(book1)

print("\n--- User Profile ---")
student.display_profile()

print("\n--- Polymorphism Demo ---")
print_item(book1)
print()
print_item(mag1)

print("\n--- Return Book ---")
library.accept_return(1, 101)

print(book1)
