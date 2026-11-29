class Book:
    def __init__(self, title, author, available=True):
        self.title = title
        self.author = author
        self.available = available

    def __str__(self):
        status = "available" if self.available else "borrowed"
        return f"{self.title} by {self.author} - {status}"


class Library:
    def __init__(self):
        self.books = {}

    def add_book(self, title, author, available=True):
        self.books[title.lower()] = Book(title, author, available)

    def borrow(self, title):
        book = self.books.get(title.lower())
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if not book.available:
            return f"Error: '{book.title}' is already borrowed."
        book.available = False
        return f"'{book.title}' was successfully borrowed."

    def return_book(self, title):
        book = self.books.get(title.lower())
        if book is None:
            return f"Error: '{title}' does not exist in the library."
        if book.available:
            return f"Error: '{book.title}' was not borrowed."
        book.available = True
        return f"'{book.title}' was successfully returned."

    def show_books(self):
        print("\n--- Library Books ---")
        for book in self.books.values():
            print(book)


def read_text(prompt, allow_numeric=True):
    # input() always returns a string; here we also reject empty text
    # (and, for names such as authors, text made only of digits).
    while True:
        value = input(prompt).strip()
        if value and (allow_numeric or not value.isdigit()):
            return value
        print("Invalid input. Enter text (not empty).")


def read_int(prompt, minimum=1):
    while True:
        try:
            value = int(input(prompt))
            if value >= minimum:
                return value
            print(f"Enter a number >= {minimum}.")
        except ValueError:
            print("Invalid input. Enter a whole number.")


def read_status(prompt):
    while True:
        value = input(prompt).strip().lower()
        if value in ("available", "borrowed"):
            return value == "available"
        print("Type 'available' or 'borrowed'.")


def main():
    library = Library()
    count = read_int("Number of books to add: ")
    for i in range(1, count + 1):
        print(f"\nBook {i}")
        title = read_text("  Title: ")
        author = read_text("  Author: ", allow_numeric=False)
        status = read_status("  Status (available/borrowed): ")
        library.add_book(title, author, status)

    library.show_books()
    while True:
        print("\n1. Borrow  2. Return  3. Show books  4. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            print(library.borrow(read_text("Title to borrow: ")))
        elif choice == "2":
            print(library.return_book(read_text("Title to return: ")))
        elif choice == "3":
            library.show_books()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()