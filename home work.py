class Book:
    def init(self, title):
        self.title = title
        self.available = True

class Library:
    def init(self):
        self.books = [
            Book("Python"),
            Book("C++"),
            Book("Data Science")
        ]

    def search_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                status = "Available" if book.available else "Borrowed"
                print(f"{book.title} - {status}")
                return
        print("Book not found.")

    def borrow_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if book.available:
                    book.available = False
                    print("Book successfully borrowed.")
                else:
                    print("Book already borrowed.")
                return
        print("Book not found.")

    def return_book(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                if not book.available:
                    book.available = True
                    print("Book successfully returned.")
                else:
                    print("Book was not borrowed.")
                return
        print("Book not found.")

def main():
    library = Library()

    while True:
        print("\n1. Search Book")
        print("2. Borrow Book")
        print("3. Return Book")
        print("4. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            name = input("Enter book title: ")
            library.search_book(name)
        elif choice == "2":
            name = input("Enter book title: ")
            library.borrow_book(name)
        elif choice == "3":
            name = input("Enter book title: ")
            library.return_book(name)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")

main()
