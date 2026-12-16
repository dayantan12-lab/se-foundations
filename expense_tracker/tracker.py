

from models import Expense
import datetime


class ExpenseTracker:
    def __init__(self) -> None:
        self.all_expenses = []

    def add(self, title: str, cost_cents: int, category: str, date: datetime.date) -> None:
        # default = 0 so the first expense gets id 1
        next_id = max((e.id for e in self.all_expenses), default=0) + 1
        self.all_expenses.append(Expense(title, cost_cents, category, date, next_id))


if __name__ == "__main__":
    # coffee_1 = Expense("Coffee", 450, "food", datetime.date(2026, 7, 19), 1)
    # print(coffee_1)
    expense_tracker_1 = ExpenseTracker()
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 550, "food", datetime.date(2026, 7, 19))
    print(expense_tracker_1.all_expenses)
