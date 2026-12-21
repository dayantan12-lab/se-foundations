import datetime
import json
import logging
from dataclasses import asdict
from pathlib import Path

from models import CorruptFileError, Expense, IdNotFoundError

logger = logging.getLogger(__name__)


class ExpenseTracker:
    def __init__(self) -> None:
        self.all_expenses: list[Expense] = []
        self.last_id: int = 0

    def add(
        self, title: str, cost_cents: int, category: str, date: datetime.date
    ) -> None:
        self.last_id += 1
        self.all_expenses.append(
            Expense(title, cost_cents, category, date, self.last_id)
        )
        logger.debug(
            "%s, %s added", self.all_expenses[-1].title, self.all_expenses[-1].title
        )

    def delete(self, target_id: int) -> None:
        for expense in self.all_expenses:
            if expense.id == target_id:
                self.all_expenses.remove(expense)
                return
        raise IdNotFoundError(f"{target_id} does not exist!")

    def save(self, path: str | Path) -> None:
        # turn each expense into a dict so that it can be stored in json
        list_of_expenses_dict = [asdict(expense) for expense in self.all_expenses]
        # change each dict's date into text because datetime.date cannot be stored as json and must be converted into string first
        for e in list_of_expenses_dict:
            e["date"] = e["date"].isoformat()
        with open(path, "w", encoding="utf-8") as f:
            json_format = {"last_id": self.last_id, "expenses": list_of_expenses_dict}
            json.dump(json_format, f, indent=2)
        logger.info("%s saved successfully", path)

    def load(self, path: str | Path) -> None:
        try:
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                new_all_expenses = []
                if isinstance(data, dict):
                    last_id = data["last_id"]
                    list_of_expenses = data["expenses"]
                elif isinstance(data, list):
                    last_id = max((e["id"] for e in data), default=0)
                    list_of_expenses = data
                else:
                    raise CorruptFileError(f"{path} is corrupt")
                for expense_dict in list_of_expenses:
                    # convert the date text back into datetime.date object since json stores it as str
                    expense_dict["date"] = datetime.date.fromisoformat(
                        expense_dict["date"]
                    )
                    # convert the dictionary back into an Expense since that is how i store the expense data
                    new_all_expenses.append(Expense(**expense_dict))
                # assign self.all_expenses to the loaded list because if loading fails half way, the self.all_expenses isn't left half-filled
                self.all_expenses = new_all_expenses
                self.last_id = last_id
                logger.info("%s expenses loaded", len(self.all_expenses))
        except FileNotFoundError:
            logger.warning("%s is missing!", path)
            self.all_expenses = []
            self.last_id = 0
        except json.decoder.JSONDecodeError as err:
            raise CorruptFileError(f"{path} is corrupt") from err

    def filter(
        self, target_category: str | None, target_month: str | None
    ) -> list[Expense]:
        filtered_list = list(self.all_expenses)
        if target_category is not None:
            filtered_list = [e for e in filtered_list if e.category == target_category]
        if target_month is not None:
            filtered_list = [
                e for e in filtered_list if e.date.isoformat()[0:7] == target_month
            ]
        return filtered_list

    def total(self, month: str) -> int:
        """Return the total cost in cents for one month (format YYYY-MM)."""
        # reuse filter so the month-matching logic lives in one place.
        month_list = self.filter(None, month)
        # Sum the costs to return the total cents for all expenses of that month
        return sum(e.cost_cents for e in month_list)


if __name__ == "__main__":
    # coffee_1 = Expense("Coffee", 450, "food", datetime.date(2026, 7, 19), 1)
    # print(coffee_1)
    expense_tracker_1 = ExpenseTracker()
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 450, "food", datetime.date(2026, 7, 19))
    expense_tracker_1.add("Coffee", 550, "food", datetime.date(2026, 7, 19))
    print(expense_tracker_1.all_expenses)
    data_file = Path(__file__).parent / "expenses_1.json"
    # expense_tracker_1.save(data_file)

    expense_tracker_2 = ExpenseTracker()
    expense_tracker_2.load(data_file)
    print(expense_tracker_1.all_expenses == expense_tracker_2.all_expenses)

    # testing missing file
    expense_tracker_3 = ExpenseTracker()
    expense_tracker_3.load("missing_file.json")
    print(expense_tracker_3.all_expenses)

    # testing total method
    print(expense_tracker_2.total("2026-07"))
