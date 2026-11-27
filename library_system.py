
# ── BOOK CLASS ─────────────────────────────────────────────────

class Book:

    def __init__(self, title, author):
        self.title = title
        self.author = author
        self.is_borrowed = False

    def borrow(self):
        if self.is_borrowed == True:
            print(self.title, "is already borrowed!")
        else:
            self.is_borrowed = True
            print(self.title, "has been borrowed successfully!")

    def return_book(self):
        if self.is_borrowed == False:
            print(self.title, "was not borrowed!")
        else:
            self.is_borrowed = False
            print(self.title, "has been returned successfully!")

    def __str__(self):
        if self.is_borrowed == True:
            return self.title + " by " + self.author + " [Borrowed]"
        else:
            return self.title + " by " + self.author + " [Available]"


book1 = Book("Harry Potter", "J.K. Rowling")
book2 = Book("The Jungle Book", "Rudyard Kipling")
book3 = Book("Wings of Fire", "A.P.J. Abdul Kalam")

print("=" * 42)
print("         LIBRARY SYSTEM")
print("=" * 42)

print("\nInitial Book List:")
print(book1)
print(book2)
print(book3)

print("\nBorrowing Books:")
book1.borrow()
book2.borrow()

book1.borrow()

print("\nReturning Books:")
book1.return_book()

book3.return_book()

print("\nUpdated Book List:")
print(book1)
print(book2)
print(book3)
