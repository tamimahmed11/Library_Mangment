class Library:
    # class attribute
    book_list = []

    @classmethod
    def entry_book(cls, book):
        cls.book_list.append(book)

    @classmethod
    def find_book_by_id(cls, book_id):
        for book in cls.book_list:
            if book.get_book_id() == book_id:
                return book
        return None

    @classmethod
    def view_all_books(cls):
        if not cls.book_list:
            print("\nNo books available in the library.\n")
            return
        print("\n--- Library Books ---")
        for book in cls.book_list:
            book.view_book_info()
        print()


class Book:
    def __init__(self, book_id, title, author, availability=True):
        # protected attributes
        self._book_id = book_id
        self._title = title
        self._author = author
        self._availability = availability

        # automatically add book to library
        Library.entry_book(self)

    # getter methods (for privacy)
    def get_book_id(self):
        return self._book_id

    def is_available(self):
        return self._availability

    def borrow_book(self):
        if self._availability:
            self._availability = False
            print("Book borrowed successfully.\n")
        else:
            raise Exception("This book is already borrowed.")

    def return_book(self):
        if not self._availability:
            self._availability = True
            print("Book returned successfully.\n")
        else:
            raise Exception("This book was not borrowed.")

    def view_book_info(self):
        status = "Available" if self._availability else "Borrowed"
        print(f"ID: {self._book_id} | Title: {self._title} | Author: {self._author} | Status: {status}")


# ----------- Manual Book Initialization -----------
Book(1, "Clean Code", "Robert C. Martin")
Book(2, "Python Crash Course", "Eric Matthes")
Book(3, "Introduction to Algorithms", "Thomas H. Cormen")


# ----------- Menu Driven System -----------
def menu():
    while True:
        print("===== Library Menu =====")
        print("1. View All Books")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Exit")

        choice = input("Enter your choice (1-4): ")

        try:
            if choice == "1":
                Library.view_all_books()

            elif choice == "2":
                book_id = int(input("Enter Book ID to borrow: "))
                book = Library.find_book_by_id(book_id)
                if not book:
                    raise Exception("Invalid Book ID.")
                book.borrow_book()

            elif choice == "3":
                book_id = int(input("Enter Book ID to return: "))
                book = Library.find_book_by_id(book_id)
                if not book:
                    raise Exception("Invalid Book ID.")
                book.return_book()

            elif choice == "4":
                print("Exiting Library System. Goodbye!")
                break

            else:
                print("Invalid choice. Please select between 1-4.\n")

        except Exception as e:
            print(f"Error: {e}\n")


# Run the program
menu()
