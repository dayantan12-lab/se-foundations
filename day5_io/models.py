from dataclasses import dataclass


@dataclass
class Book:
    title: str
    author: str
    isbn: int
    available: bool = True


class BookNotAvailableError(Exception):
    pass


class CorruptFileError(Exception):
    pass
