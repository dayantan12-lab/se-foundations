from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    isbn: int
    available: bool = True


book_1 = Book("To kill a mocking bird", "Harper Lee", 67, True)
book_4 = Book("To kill a mocking bird", "Harper Lee", 67, True)
# print(book_1.title)
# print(book_1.author)
# print(book_1.isbn)
# print(book_1.available)

book_2 = Book("Dune", "Frank Hilbert", 69, False)
book_3 = Book("Dune Messiah", "Frank Hilbert", 70, True)
# print(book_1 == book_2)
# print(book_1 == book_4)


class Library:
    def __init__(self):
        self.books = []

    def add_books(self, book):
        self.books.append(book)

    def find_by_author(self, author):
        matches = []
        for book in self.books:
            if book.author == author:
                matches.append(book.title)
        return matches
        # if using list comprehension
        # matches = [book.title for book in self.books if book.author == author]
        # return matches

    def checkout(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.available:
                    book.available = False
                    return f"Successfully borrowed {book.title}"
                else:
                    raise ValueError(
                        f"Book with isbn: {isbn} is not available")
        raise ValueError(f"No book with isbn: {isbn} in library")


thub = Library()

thub.add_books(book_1)
thub.add_books(book_2)
thub.add_books(book_3)

# print(thub.books)

# print(thub.find_by_author("Frank Hilbert"))
# print(thub.find_by_author("Harper Lee"))
# print(thub.checkout(67))
# print(thub.checkout(69))
# print(thub.checkout(70))
# print(thub.checkout(69))
# print(thub.checkout(70))


# print(thub.checkout(70))
# print(thub.checkout(70))
# print(thub.checkout(69))
# print(thub.checkout(999))
