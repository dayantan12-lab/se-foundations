# imports: argparse, Path, and your ExpenseTracker
import argparse
from pathlib import Path
import tracker 
import datetime
import models
# --- rules ---
# create the main parser
parser = argparse.ArgumentParser()
# create the subparsers
subparsers = parser.add_subparsers(dest="action", required=True)

# add a "list" command
list_subparser = subparsers.add_parser("list")
# add arguments to "list" command
list_subparser.add_argument("--category", default= None)
list_subparser.add_argument("--month", default= None)


# add a "add" command 
add_subparser = subparsers.add_parser("add")
# add arguments to the add action/subparser
add_subparser.add_argument("title")
add_subparser.add_argument("cost", type=int)
add_subparser.add_argument("category")
add_subparser.add_argument("--date", type= datetime.date.fromisoformat, default=datetime.date.today())


#add a "delete" command
delete_subparser = subparsers.add_parser("delete")
#add arguments to delete command
delete_subparser.add_argument("target_id", type= int)

# --- read what was typed ---
# parse the args
args = parser.parse_args()

# --- do the work ---
# build the path to the data file
data_file = Path(__file__).parent / "expenses_1.json"
# create a tracker and load the file
my_tracker = tracker.ExpenseTracker()
my_tracker.load(data_file)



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
        print(f"Deleted Expense: {args.target_id} ")
        my_tracker.save(data_file)

