from dataclasses import dataclass
import datetime

@dataclass
class Expense:
    title: str
    cost_cents: int
    category: str
    date: datetime.date
    id: int

class CorruptFileError(Exception):
    pass

if __name__ == "__main__":
    coffee_1 = Expense("Coffee", 450, "food", datetime.date(2026, 7, 19), 1)
    print(coffee_1.date)