import json
from models import Book, CorruptFileError, BookNotAvailableError
import dataclasses
import sys


class Library:
    def __init__(self) -> None:
        self.books: list[Book] = []

    def add_books(self, book: Book) -> None:
        self.books.append(book)

    def find_by_author(self, author: str) -> list[str]:
        matches = []
        for book in self.books:
            if book.author == author:
                matches.append(book.title)
        return matches
        # if using list comprehension
        # matches = [book.title for book in self.books if book.author == author]
        # return matches

    def checkout(self, isbn: int) -> str:
        for book in self.books:
            if book.isbn == isbn:
                if book.available:
                    book.available = False
                    return f"Successfully borrowed {book.title}"
                else:
                    raise BookNotAvailableError(
                        f"Book with isbn: {isbn} is not available"
                    )
        raise ValueError(f"No book with isbn: {isbn} in library")

    def save(self, path: str) -> None:
        with open(path, "w", encoding="utf-8") as f:
            list_of_books = [dataclasses.asdict(book) for book in self.books]
            json.dump(list_of_books, f, indent=2)

    def load(self, path: str) -> None:
        try:
            with open(path, "r", encoding="utf-8") as f:
                new_books = []
                for book_dict in json.load(f):
                    new_books.append(Book(**book_dict))
                self.books = new_books
        except FileNotFoundError:
            self.books = []
        except json.decoder.JSONDecodeError as err:
            raise CorruptFileError(f"{path} is corrupt") from err


if __name__ == "__main__":
    book_1 = Book("To kill a mocking bird", "Harper Lee", 67, True)
    book_2 = Book("Dune", "Frank Hilbert", 69, True)
    book_3 = Book("Dune Messiah", "Frank Hilbert", 70, True)
    thub = Library()
    thub.add_books(book_1)
    thub.add_books(book_2)
    thub.add_books(book_3)
    try:
        print(thub.checkout(69))
        thub.checkout(69)
    except BookNotAvailableError as e:
        print(e)
    # 1 testing equality after loading
    thub.save("thub_books.json")
    new_lib_0 = Library()
    new_lib_0.load("thub_books.json")
    print(new_lib_0.books == thub.books)

    # 2 testing loading of non-existent libraries
    new_lib_1 = Library()
    new_lib_1.load("does_not_exist.json")
    print(new_lib_1.books)

    # testing loading of corrupt libraries)
    new_lib_2 = Library()

    try:
        new_lib_2.load("thub_books_copy.json")
    except CorruptFileError as e:
        print(e)
        sys.exit(1)
    else:
        print(new_lib_2.books)
