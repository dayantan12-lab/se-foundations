

from models import Expense
import datetime
from dataclasses import asdict
import json
from pathlib import Path

class ExpenseTracker:
    def __init__(self) -> None:
        self.all_expenses = []

    def add(self, title: str, cost_cents: int, category: str, date: datetime.date) -> None:
        # default = 0 so the first expense gets id 1
        next_id = max((e.id for e in self.all_expenses), default=0) + 1
        self.all_expenses.append(Expense(title, cost_cents, category, date, next_id))

    def save(self, path: str | Path) -> None:
        # turn each expense into a dict
        list_of_expenses = [asdict(expense) for expense in self.all_expenses]
        # change each dict's date into text
        for e in list_of_expenses:
            e['date']= e['date'].isoformat()
        with open(path, "w", encoding="utf-8") as f:
            json.dump(list_of_expenses, f, indent =2)


if __name__ == "__main__":
    # coffee_1 = Expense("Coffee", 450, "food", datetime.date(2026, 7, 19), 1)
    # print(coffee_1)
    expense_tracker_1 = ExpenseTracker()
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 550, "food", datetime.date(2026, 7, 19))
    # print(expense_tracker_1.all_expenses)
    data_file = Path(__file__).parent / "expenses_1.json"
    expense_tracker_1.save(data_file)
