from Book import Book

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        if isinstance(book, Book):
            self.books.append(book)
        return self

    def __iadd__(self, book):
        return self.add_book(book)

    def remove_book(self, book):
        if book in self.books:
            self.books.remove(book)
        return self

    def __isub__(self, book):
        return self.remove_book(book)

    def __contains__(self, book):
        return book in self.books

    def __len__(self):
        return len(self.books)
    
# ----------------------------------------------
b1 = Book("1984", 328)
b2 = Book("The Master and Margarita", 480)

my_lib = Library()

my_lib += b1
my_lib.add_book(b2)

print(f"Total books in library: {len(my_lib)}")
print(f"Is '1984' in the library? {b1 in my_lib}")

print(f"Does '{b1.title}' have fewer pages than '{b2.title}'? {b1 < b2}")

my_lib -= b1
print(f"Books remaining after removal: {len(my_lib)}")