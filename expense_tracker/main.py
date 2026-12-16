# imports: argparse, Path, and your ExpenseTracker
import argparse
from pathlib import Path
import tracker 

# --- rules ---
# create the main parser
parser = argparse.ArgumentParser()
# create the subparsers
subparsers = parser.add_subparsers(dest="action", required=True)
# add a "list" command
subparsers.add_parser("list")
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
    for expense in my_tracker.all_expenses:
        print(expense)
