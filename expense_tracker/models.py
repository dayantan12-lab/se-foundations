import datetime
from dataclasses import dataclass


@dataclass
class Expense:
    title: str
    cost_cents: int
    category: str
    date: datetime.date
    id: int

    def __str__(self):
        return f"{self.id}, {self.date}, {self.category}, {self.title}, ${(self.cost_cents / 100):.2f}"


class CorruptFileError(Exception):
    pass


class IdNotFoundError(Exception):
    pass


if __name__ == "__main__":
    coffee_1 = Expense("Coffee", 450, "food", datetime.date(2026, 7, 19), 1)
    print(coffee_1.date)
