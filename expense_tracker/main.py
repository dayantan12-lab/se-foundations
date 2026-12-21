# imports: argparse, Path, and your ExpenseTracker
import argparse
import datetime
import logging
import sys
from pathlib import Path

import models
import tracker

logger = logging.getLogger(__name__)


# add a parse_month function to check for valid month input
def parse_month(month: str) -> str:
    date = datetime.datetime.strptime(month, "%Y-%m")
    formatted_date = date.strftime("%Y-%m")
    return formatted_date


# add a positive_cents function to check for valid cost input
def positive_cents(cost: str) -> int:
    cents = int(cost)
    if cents <= 0:
        raise argparse.ArgumentTypeError("Input should be positive!")
    return cents


# add a normalise_category function to check for valid category input
CATEGORIES = ["food", "fun", "transport", "others", "clothes", "health"]


def normalise_category(category: str) -> str:
    return category.lower()


# --- rules ---
# create the main parser
def main():

    logging.basicConfig(
        level=logging.INFO,
        filename=Path(__file__).parent / "main.log",
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    parser = argparse.ArgumentParser(
        description="CLI expense tracker where you can see all expenses, add new expenses, delete existing expenses and see the total expenses in a month"
    )
    # create the subparsers
    subparsers = parser.add_subparsers(dest="action", required=True)

    # add a "list" command
    list_subparser = subparsers.add_parser(
        "list", help="Lists out all expenses and filter based on category and month"
    )
    # add arguments to "list" command
    list_subparser.add_argument(
        "--category",
        type=normalise_category,
        choices=CATEGORIES,
        default=None,
        help="Input one of the category choices",
    )
    list_subparser.add_argument(
        "--month",
        type=parse_month,
        default=None,
        help="Format is YYYY-MM E.g August 2026 is 2026-08",
    )

    # add a "add" command
    add_subparser = subparsers.add_parser("add", help="Adds an expense to the tracker")
    # add arguments to the add action/subparser
    add_subparser.add_argument("title", help="Input title of expense")
    add_subparser.add_argument(
        "cost", type=positive_cents, help="Input in cents e.g 650 = $6.50"
    )
    add_subparser.add_argument(
        "category",
        type=normalise_category,
        choices=CATEGORIES,
        help="Input one of the category choices",
    )
    add_subparser.add_argument(
        "--date",
        type=datetime.date.fromisoformat,
        default=datetime.date.today(),
        help="Format is YYYY-MM-DD e.g December 18th 2026 is 2026-12-18. Default value is today's date.",
    )

    # add a "delete" command
    delete_subparser = subparsers.add_parser(
        "delete", help="Deletes an expense using its id"
    )
    # add arguments to delete command
    delete_subparser.add_argument(
        "target_id",
        type=int,
        help="Input a target_id which is listed when you use list command",
    )

    # add a "total" command
    total_subparser = subparsers.add_parser(
        "total", help="Calculates total expenses for a specific month"
    )
    total_subparser.add_argument(
        "month", type=parse_month, help="Format is YYYY-MM E.g August 2026 is 2026-08"
    )

    # --- read what was typed ---
    # parse the args
    args = parser.parse_args()

    # --- do the work ---
    # build the path to the data file
    data_file = Path(__file__).parent / "expenses_1.json"
    # create a tracker and load the file
    my_tracker = tracker.ExpenseTracker()
    try:
        my_tracker.load(data_file)
    except models.CorruptFileError as err:
        logger.exception("Could not load %s", data_file)
        print(err, "fix or delete it!")
        sys.exit(1)

    # if the command is "list": print each expense on its own line
    if args.action == "list":
        for expense in my_tracker.filter(args.category, args.month):
            print(expense)
    elif args.action == "add":
        my_tracker.add(args.title, args.cost, args.category, args.date)
        my_tracker.save(data_file)
        for expense in my_tracker.all_expenses:
            print(expense)
    elif args.action == "delete":
        try:
            my_tracker.delete(args.target_id)
        except models.IdNotFoundError as e:
            print(e)
        else:
            my_tracker.save(data_file)
            print(f"Deleted Expense: {args.target_id} ")
    elif args.action == "total":
        print(
            f"Your total for {args.month} is ${(my_tracker.total(args.month) / 100):.2f}"
        )


if __name__ == "__main__":
    main()
