#7.Library class with private __books list.

class Library:
    def __init__(self):
        self.__books = []
        
    def add_book(self, title):
        self.__books.append(title)
        print(f"Added book: {title}")
        
    def remove_book(self, title):
        if title in self.__books:
            self.__books.remove(title)
            print(f"Removed book: {title}")
        else:
            print(f"Book not found: {title}")
            
    def list_books(self):
        if not self.__books:
            print("No books in the library.")
        else:
            print("Books in the library:", ",".join(self.__books))
lib = Library()
lib.add_book("Atomic Habits")
lib.add_book("Clean Code")
lib.list_books()
lib.remove_book("Atomic Habits")
lib.list_books()