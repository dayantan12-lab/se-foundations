
# Expense Tracker (CLI)

CLI expense tracker where you can see all expenses, add new expenses, delete existing expenses and see the total expenses in a month.

## Setup

Requires Python 3.10 or newer. No packages to install — only the standard library.

1. Clone the repo and go into the project folder:

   ```powershell
   git clone https://github.com/dayantan12-lab/se-foundations.git
   cd se-foundations/expense_tracker
   ```

2. Create and activate a virtual environment (optional but recommended):

   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1
   ```

   On Mac/Linux, activate with `source .venv/bin/activate`.

## Usage

Run `python main.py -h` to see all commands, or `python main.py <command> -h` for one command.

### Add an expense
```powershell
# Without date
python main.py add Coffee 550 Food
# With date
python main.py add Coffee 550 Food --date 2026-12-07
```
**Output:**

```text
1, (Today's date), food, Coffee, $5.50
2, 2026-12-07, food, Coffee, $5.50
```

### List expenses
```powershell
python main.py list
python main.py list --category health
python main.py list --month 2026-12
```
**Output:**
```text
1, 2026-07-19, food, Coffee, $4.50
2, 2026-07-19, food, Coffee, $4.50
3, 2026-07-19, food, Coffee, $5.50
4, 2026-12-17, health, Gym, $55.00
5, 2026-08-20, health, Medicine, $500.00
6, 2026-07-25, others, PC Monitor, $500.00
7, 2026-11-05, fun, Computer, $1000.00
8, 2026-12-18, food, BACON SUB, $6.90
9, 2026-12-18, food, Lunch, $6.50
```

### Delete an expense
```powershell
python main.py delete 5
```

**Output:**
```text
Deleted Expense: 5
```
if id of 5 does not exist;

**Output:**
```text
5 does not exist!
```

### Monthly total
```powershell
python main.py total 2026-12
```
**Output:**
```text
Your total for 2026-12 is $68.40
```

## Good to know

- Cost: in cents e.g 650 = $6.50
- Categories: Choose from ['food', 'fun', 'health', 'transport', 'clothes', 'others'], case-insensitive
- Dates: Format: type in YYYY-MM-DD format, default value is today's date
- Months: Format: type in YYYY-MM format
- Titles with spaces: If with spaces enclose in "". E.g "Bacon sub"

## Data
Expenses are saved in a expenses_1.json file next to main.py and files are not in Git because every user has a different set of data so it shouldn't be stored in Git.
