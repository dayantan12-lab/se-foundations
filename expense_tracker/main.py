# imports: argparse, Path, and your ExpenseTracker
import argparse
from pathlib import Path
import tracker 
import datetime
import models
import sys
#add a parse_month function to check for valid month input\
def parse_month(month: str) -> str:
    date = datetime.datetime.strptime(month, "%Y-%m")
    formatted_date = date.strftime("%Y-%m")
    return formatted_date

#add a positive_cents function to check for valid cost input
def positive_cents(cost: str) -> int:
    if int(cost) <= 0:
        raise argparse.ArgumentTypeError("Input should be positive!")
    else:
        return int(cost)
#add a category_checker function to check for valid category input
CATEGORIES = ['food','fun','transport','others','clothes','health']
def normalise_category(category: str) -> str:
    return category.lower()

# --- rules ---
# create the main parser
parser = argparse.ArgumentParser()
# create the subparsers
subparsers = parser.add_subparsers(dest="action", required=True)

# add a "list" command
list_subparser = subparsers.add_parser("list")
# add arguments to "list" command
list_subparser.add_argument("--category", type=normalise_category, choices= ['food','fun','transport','others','clothes','health'] ,default= None)
list_subparser.add_argument("--month", type=parse_month, default= None)


# add a "add" command 
add_subparser = subparsers.add_parser("add")
# add arguments to the add action/subparser
add_subparser.add_argument("title")
add_subparser.add_argument("cost", type=positive_cents)
add_subparser.add_argument("category", type=normalise_category , choices= CATEGORIES)
add_subparser.add_argument("--date", type= datetime.date.fromisoformat, default=datetime.date.today())

#add a "delete" command
delete_subparser = subparsers.add_parser("delete")
#add arguments to delete command
delete_subparser.add_argument("target_id", type= int)

#add a "total" command
total_subparser = subparsers.add_parser("total")
total_subparser.add_argument("month", type=parse_month)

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
    print(err,"fix or delete it!")
    sys.exit(1)


# if the command is "list": print each expense on its own line
if args.action == "list":
    for expense in my_tracker.filter(args.category, args.month):
        print(expense)
elif args.action =="add":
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
    print(f"Your total for {args.month} is ${(my_tracker.total(args.month) / 100):.2f}")
