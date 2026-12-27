# Learning log
 
---
 
## Day 2 -- GIT
 
- So far I've learnt a lot about how to make commits.
- Experiment: tested whether adding, then adding again before committing, commits both changes (1st change + 2nd change).
 
---
 
## Day 3 -- OOP
 
- Learnt a bit about OOP and created a `BankAccount` class to experiment with OOP methods.
- Learnt special (dunder) methods such as `__repr__` and `__str__`.
 
---
 
## Day 4 -- OOP2
 
### LeetCode
- Completed LeetCode 283 (Move Zeroes).
 
### What I learnt
- Inheritance (OOP part b).
- **is-a vs has-a**: how to decide whether a class should inherit (is-a) or use composition (has-a).
- `super()` gives access to the parent class's methods.
 
### Bugs I hit
- I forgot the `()` on a method in `shapes.py`. Printing it without `()` gave weird numbers (the method object itself); with `()` I got the actual result.
 
### Surprises
- `0.1 + 0.2` has some weird, funky behaviour (floating-point rounding).
- Moving files into different folders gave me a scare: Git said I'd deleted them, but it was quite simple to fix.
 
### Still fuzzy on
- **Name mangling:** `__y` inside class `A` gets renamed to `_A__y`, so a subclass's own `__y` can't overwrite it by accident. It's not real privacy.
 
---
 
## Day 5 -- Modules, Exceptions, Input/Output, Loading/Saving, JSON files
 
### Main takeaway
- Learnt a bit about everything in the title. The main takeaway is how JSON files are used to store data, and how to create (JSON) files to store the list of books for my `library.py`.
 
### Exception handling: the usual SOP
When a function hits an exception:
1. **It can fix the problem itself** → catch it and handle it in the `except` (e.g. a missing file → start with an empty library).
2. **It can't fix it, but can explain it better** → catch it and `raise` a clearer custom error `from err`, so the original cause stays in the traceback (e.g. `JSONDecodeError` → `CorruptFileError`).
3. **It can't fix it and has nothing useful to add** → don't catch it at all; let it propagate to the caller, who decides what to do.
 
Never catch an error and silently carry on if you haven't actually fixed it (that's "swallowing" it).
 
### What goes in `.gitignore`?
- Rule: commit what's needed to build the thing (`requirements.txt`, code), and ignore what running it produces (e.g. the JSON data file).
 
---
 
## Day 6 - Building my first project; A CLI expense tracker
 
### Evolution of `ExpenseTracker.add()` (making it less repetitive)
1. Changed it to work out the next id first, then append, because if you add another field you would otherwise have to change more.
2. Gave `max` a default value of `0` for when the list is empty. `max` still iterates over the list but can't find any value, and that's when the default kicks in and is returned.
 
---
 
## Day 7 - Building Project 1 - CLI expense tracker (Completed tasks 4-6 of PLAN.MD, major learning point was in filter() method)
 
### argparse basics
- Learnt the basic `argparse` library: the differences between `ArgumentParser()` and `add_subparsers()`, how to add positional (required) and optional arguments, and `type=`, which tells it what the value should be, because argparse takes everything in as a string.
- `ArgumentParser` is like a form that contains different sections: it splits the CLI command up into those sections. `parse_args()` then lets you access the values in each section.
 
### How `type=` works
- It isn't "the type I want" but "what should I call with the text?" argparse puts the typed text in the brackets for you.
- So it's `type=datetime.date.fromisoformat` **without** brackets: with brackets, it would call the method straight away with no text and crash.
 
### Rule of thumb for errors
- Raise where you notice the problem, and catch where you can do something about it.
 
### Learning point: `tracker.py` `filter()` method
- Handle the arguments being `None` in `tracker.py` rather than `main.py`, so `main.py` can be just one simple loop.
- In `filter()`, only **n** `if` branches are needed for **n** parameters: start with a copy of the current list (so the original list isn't changed), then narrow it down with each `if` branch.
 
---
 
## Day 8 - Finished building Project 1
 
### Git
- `git branch -d` checks against a branch's upstream when it has one, not just against `main`.
 
### Dealing with bad input (argparse)
- Learnt the `choices=` keyword argument.
- Learnt to combine my own checker functions with argparse's `type=` keyword argument.
 
### Separating responsibilities
- `main.py` handles the printing, while `tracker.py` returns values or raises errors, which `main.py` should be the one handling.
 
---
 
## Day 9 - Sat 19 Dec 2026: ruff, clean code, pytest
 
### LeetCode 121: Best Time to Buy and Sell Stock (solo)
 
**Pattern:** dynamic sliding window
- A left pointer that updates to the right pointer whenever a new lowest value is found, and a right pointer that moves by 1 each iteration of the for loop.
- A `max_profit` value that keeps updating to find the maximum profit, found by taking `prices[right] - prices[left]`.
- Time O(n), space O(1). My first attempt (brute force, two for loops) was O(n²) and was too slow on a big test case.
 
**Variation: return the buy/sell days (indexes) instead of the profit**
- Learning point: save a snapshot at the moment something improves, not at the end, because the variables keep changing.
- Bug I hit: my `return` was inside the for loop, so the function returned after the first day. If every input gives the same answer, check the indentation.
 
### Ruff (linter + formatter)
- `ruff check [file]` checks for lint problems (possible bugs and style issues), e.g. unused imports, undefined names.
- One I encountered: `I001`, my imports were not sorted in ruff's format (standard library → third-party → my own modules, alphabetical, with a blank line between groups).
- `ruff check [file] --fix` fixes the ones marked `[*]` automatically.
- `ruff rule [CODE]` explains what a rule code means.
- `ruff format [file]` rewrites the layout (spaces after `#`, double quotes, splitting long lines at 88 characters, trailing commas). It never changes what the code does. Use `--diff` to preview first.
- Linter = finds problems ("is anything wrong?"). Formatter = makes it look consistent ("does it look the same everywhere?").
 
### Clean code
- Comments: good comments explain why; the code already says what.
- Guard clause: handle the bad case first (`raise`), then `return` the happy path. No `else` needed after a `raise`.
- Refactor = change how the code is written without changing what it does.
 
### Pytest
 
#### Function-based tests
- Name the test file `test_filename.py` or `filename_test.py`.
- Functions in the test file are named `test_<function you're testing>` for readability (and pytest only runs functions that start with `test`).
- `with pytest.raises(ERROR):` checks that an error is raised correctly. It proves my code fails correctly on bad input.
 
#### Class-based tests
Create a class for the tests, e.g. `class TestCircle:`
1. **Setup method**: runs before each test method. Aside from just printing, it can create the object the test methods then use, e.g. `self.circle = shapes.Circle(10)`.
   - Most tests need something ready first (here, a circle). Writing `Circle(10)` in every test is repetitive, so pytest gives you a hook that runs automatically.
2. **Teardown method**: runs at the end of each test method (after).
 
**Question:** What's the point of these, and why can't you do it in function-based tests? Also, why does it print with `pytest -s filename` and not when I run the file normally? And why must I have a test inside for it to print? Without any tests the functions never ran.
 
> **Answer:**
> - **The point:** every test gets a fresh object (tests must be independent, so one test changing the circle can't break another), you don't repeat setup code, and teardown cleans up afterwards (closing a database connection, deleting a temp file), even if the test failed.
> - **Function-based tests can do it too:** that's exactly what fixtures are. For teardown, a fixture uses `yield` instead of `return`: the code before `yield` is setup, and the code after it is teardown.
> - **Why `-s`:** pytest captures (hides) `print` output by default and only shows it for failing tests. `-s` turns capturing off.
> - **Why running the file normally does nothing:** a test file only defines classes and functions; nothing in it calls them. pytest is the runner that finds the tests and calls them (plus setup/teardown) for you.
> - **Why it needs a test:** setup/teardown run *around each test*. No tests means nothing to set up for, so pytest never calls them.
 
**Question:** Must the setup always be named `def setup_method` and `teardown_method`? Is that how pytest recognises it?
 
> **Answer:** Yes. pytest finds them by their exact names, the same way it finds `test_` functions. Misspell one (e.g. `setUp_method`) and pytest silently never runs it. Other names exist for other scopes: `setup_class` / `teardown_class` (once per class), `setup_function` / `teardown_function` (around each plain test function) and `setup_module` / `teardown_module` (once per file).
 
#### Fixtures (for function-based tests)
Solves a similar problem to class-based setup, without having to create a new object in every test.
 
```python
@pytest.fixture
def my_rectangle():
    return shapes.Rectangle(10, 20)
```
 
- Use the function name `my_rectangle` as a parameter of a test function to access it: pytest sees the matching name and passes the fixture's return value in.
- `conftest.py`: fixtures defined there can be used in every test file in that folder, without importing them.
- Built-in fixture I'll use: `tmp_path`, a fresh temporary folder for each test, so save/load tests never touch my real `expenses_1.json`.
 
#### Marking and parametrizing
 
**Marking** lets you conditionally run tests:
1. `@pytest.mark.slow`, then `pytest -m slow` in the terminal runs only the tests marked slow.
2. `@pytest.mark.skip(reason="This feature is currently broken")`
3. `@pytest.mark.xfail(reason="We know we cannot divide by zero")`
 
**Question:** What's the point of marking xfail? So you know it will fail, and when it does fail it's actually expected?
 
> **Answer:** Yes. xfail ("expected to fail") is for a test of something that *should* work but currently doesn't: a known bug that isn't fixed yet, or a feature that's half built. The test stays in the suite and documents the problem, without turning the whole run red. It shows as `x` (xfailed). If it suddenly passes, pytest reports `XPASS`, which tells you the bug got fixed and the mark can be removed (with `strict=True`, an unexpected pass counts as a failure, so you can't forget).
> Careful: for code that is *supposed* to raise an error (like dividing by zero), don't use xfail. Use `pytest.raises`. That's a passing test that proves the correct behaviour.
 
**Parametrizing**: trying the same test with different values, rather than using a for loop, which can get messy.
 
```python
@pytest.mark.parametrize("side_length, expected_area", [(5, 25), (4, 16), (9, 81)])
def test_multiple_square_areas(side_length, expected_area):
    assert shapes.Square(side_length).area() == expected_area
 
 
@pytest.mark.parametrize("side_length, expected_perimeter", [(3, 12), (4, 16), (5, 20)])
def test_multiple_perimeters(side_length, expected_perimeter):
    assert shapes.Square(side_length).perimeter() == expected_perimeter
```
 
**Question:** How exactly can a for loop get messy, and why is parametrize preferred?
 
> **Answer:** With a for loop inside one test:
> - **It stops at the first failure.** If `(5, 25)` fails, `(4, 16)` and `(9, 81)` never run, so you don't know whether they'd fail too.
> - **It's harder to see which value failed.** It's one test, so the report just says the test failed somewhere in the loop.
> - **It counts as 1 test, not 3.**
>
> With parametrize, each value becomes its own test with its own name in the output, e.g. `test_multiple_square_areas[5-25]`. All cases run, each passes or fails independently, you can rerun one case alone, and adding a case is just adding data to the list.
 
#### assert
- The `assert` statement tests a condition, as an aid to debugging. In pytest, it's how a test checks a result. pytest upgrades plain `assert` so a failure shows the actual values on both sides (e.g. `assert 24 == 25`).
 
 #### Using fixtures together with parametrize
- A test function asks for a fixture by **putting the fixture's name as a parameter**: `def test_x(filled_tracker):`. pytest sees the name, runs the fixture, and passes in what it returns.
- This also works alongside parametrize: `def test_x(filled_tracker, target_category, target_month, expected_ids):`
  - names listed in the `@pytest.mark.parametrize("...")` string → filled in from each row
  - any other name → pytest looks for a fixture with that name
- Each parametrize row holds the inputs **and** the expected result, e.g. `("health", None, [3])`.
- Every row gets a fresh fixture, so the rows are independent.
- An empty expected result (`[]`) is a valid test ("should return nothing"), but mix it with rows that expect something, or a function that always returns `[]` would pass.

#### How I come up with test cases (checklist)
A test checks a **promise**. First list what the function promises, then check each one.

1. **Happy path**: normal input → the normal result
2. **Edges**: vary the input using a checklist, not a guess:
   - **lists:** size 0 / 1 / many; first / middle / last item; do the same action twice
   - **numbers:** 0, negative, 1, very large, the boundary
   - **strings:** empty `""`, different case (`"FOOD"`), extra spaces, wrong format
   - **dates/months:** first/last day, a month with no data
3. **Errors**: what bad input could arrive, and what should happen (`pytest.raises`)
4. **Side effects**: what else changes, or should NOT change (e.g. filter must not change the original list)
5. **History**: bugs I've already hit and design decisions I made on purpose

Rules:
- **One test per promise**, not one per category. Merge tests that check the same thing.
- **One reason to fail** per test, and the **name says the promise** (`test_delete_missing_id_raises`).
- **Arrange → Act → Assert.**
- **Write the expected answer by hand** (`[2, 3]`), not computed with the same logic as the code.
- **Test the promise, not the implementation** (e.g. "the id is not in [1, 2, 3]", not "the id is 4").
- Only the line that should raise goes **inside** `with pytest.raises(...)`.
- **Test each promise where it lives** (lowercasing is `normalise_category`'s job, not the tracker's).
- Bugs hide at boundaries (empty, one, first, last), e.g. my Day 6 `max()` crash on an empty list.

## Sun 20 Dec — Day 10 (debugging) part 1 

### Testing (pytest)
- **Arrange → Act → Assert**: set up, do ONE thing, check the result. Fixtures are the "Arrange" pytest does for you.
- **Test promises, not functions**: a round trip (save + load together) is one promise; "missing file" and "corrupt file" are promises of load alone.
- **`tmp_path`**: built-in fixture → a fresh, empty, real folder in the OS temp dir for each test.
  - `tmp_path / "x.json"` is just an **address** (Path object); the file only exists once something writes to it.
  - Why not my own fixed path: leftovers from earlier runs, cleanup, test-order dependence, risk of overwriting real data. Tests must be **independent and repeatable**.
- **Can this test fail?** Temporarily break the code or the input → expect red (e.g. `DID NOT RAISE`). Breaking code on purpose to check tests = mutation testing.
- **Boundary value testing**: test both sides of the line ("0" rejected, "1" accepted) → catches off-by-one bugs.
- **Separate tests for separate promises/exceptions** (ArgumentTypeError vs ValueError) instead of `pytest.raises((A, B))`: more precise.
- **Brittle tests**: asserting internal details (`last_id`) breaks on harmless refactors and can miss real bugs. Assert what callers can see (expense ids, return values).
- **Regression**: a change that breaks something that used to work. My `add()` change made every add after a restart start at id 1 → only an "add after save/load" test caught it.
- `("banana")` is just a string; a 1-item tuple needs a comma: `("banana",)`.

### Python
- Multi-line strings need **triple quotes** `"""..."""`; they also let you mix `'` and `"` (handy for JSON).
- **Generators are lazy**: `(x for x in ...)` is a recipe, not values. `[(... for ...)]` = a list holding one generator. Use `[x for x in ...]` or `list(...)`; `max(x for x in ...)` consumes it directly.
- **`strptime` parses** text → datetime object (validates for free); **`strftime` formats** object → text (`%m` always 2 digits → "2026-7" becomes "2026-07").
- **Dates: text vs object**: the CLI only gives strings → `type=date.fromisoformat` turns "2026-12-06" into a date object. `date(2026, 12, 6)` and `date.fromisoformat("2026-12-06")` are two constructors for the same thing. `print(d)` → `2026-12-06` (str), REPL → `datetime.date(2026, 12, 6)` (repr). "Text at the edges, objects inside."
- **File cursor**: reading moves an invisible position forward; `json.load(f)` reads to the end, so a second call finds nothing → JSONDecodeError. Read once into a variable (`f.seek(0)` rewinds).
- **`if __name__ == "__main__":` + `main()`**: without the guard, `import main` ran argparse on pytest's `sys.argv` → "arguments are required" + SystemExit. Wrap the actions in `main()`: no accidental globals, callable from tests, needed for packaging.
- Instance attribute (`self.x` in `__init__`, one per object) vs class attribute (shared by all objects).

### Design
- **Permanent ids**: "max existing id + 1" has no memory → deleted ids come back. Fix: a counter `last_id` (only the max was ever used, so one int instead of a list of all ids).
- **Persist state with the data**: chose ONE file `{"last_id": N, "expenses": [...]}` over a second file (two files can get out of sync) or recomputing (breaks after restart). Things that must stay in sync belong in one place.
- **Backwards compatibility / data migration**: old files are a bare list → `isinstance(data, list)` branch, `last_id = max id`. Test it with a hand-written old file, because no other test ever runs that path. Always back up real data before migrating.
- **DRY**: branch only on what differs (where expenses/last_id come from); share the conversion loop.
- **All-or-nothing updates**: build into local variables, assign `self.all_expenses` and `self.last_id` together at the end (databases: transactions).
- **`open(..., "w")` empties the file immediately**: prepare all the data before opening (pro version: write a temp file, then rename = atomic write).
- If/elif on input you don't control needs an `else` for "anything else".

### Debugging (VS Code)
- **Breakpoint**: pauses BEFORE that line runs; **F10 Step Over** runs one line; **F11 Step Into** goes inside a call; **F5 Continue**.
- **Conditional breakpoint** (right-click → Edit Breakpoint → `title == "Pizza"`): pause only on the interesting call.
- **Variables panel**: see all state; **Debug Console**: evaluate expressions while paused (no print needed).
- Testing panel → right-click a test → **Debug Test**.
- Read a traceback from the bottom: `list indices must be integers or slices, not str` = I used a str key on a list.

### Tools
- **ruff vs Pylance vs pytest**: different tools, different verdicts (style / imports & types / behaviour). Hover to see which tool is complaining.
- Ruff I001 flip-flop: first-party vs third-party grouping depends on where ruff runs → fix with `ruff.toml` at the repo root: `src = [".", "expense_tracker"]`.
- `ruff format` / `--fix` from the repo root changes EVERY folder → check `git diff --stat` before committing.

### Git
- One idea per commit (formatting of old exercises separate from the id fix).
- `git add -A` stages the whole repo, even from a subfolder.
- Check the branch (`git status`, first line) before committing; on teams `main` is protected → branch + PR (Day 12).
- A fast-forward merge just moves the label, so committing on main vs on the branch and merging gives the same history.

### DSA: Contains Duplicate II (sliding window)
- Hash map of last-seen index: O(n) time, O(n) space (update the index even when it's too far, so later repeats are still checked).
- Sliding-window set: keep only the last k values → check → add → remove `nums[i - k]` (sets remove by value; the list gives the value). O(n) time, O(k) space.
- From map to set: old entries can never matter again → evict them → whatever's left is automatically within k → the index is pointless → dict without values = set.
- Don't rebuild the window each step (O(n·k)); update it (+1 in, −1 out).
- Interviews: clarify → say the brute force + Big-O → optimise out loud → code → trace an edge case → analyse trade-offs. OAs are auto-graded with hidden edge cases (duplicates near the start, k ≥ len).

hello testing merge conflict main.py part!!!

## Tue 22 Dec: Day 12 (Git workflow)

- Learnt how to manage merge conflicts
- Solidified Git pull requests: how to make them and how to use them
- What surprised me: what git merge --abort does; exits the paused merge 

## Wed 23 Dec: Day 13 (How the web works)

### What I did
- Used `curl.exe -i` and `-v` to read a raw request and response.
- Triggered a 404 on purpose and sent a JSON POST to httpbin.
- Found an XHR request in the DevTools Network tab.
- Saved an API response with `-o user.json` and read it with `json.load`.
- 10-min rebuild: `parse_month`, right first time.

### What I learnt
- URL → page: DNS → TCP → TLS → HTTP request → response.
- 4xx = the request was wrong; 5xx = the server broke.
- HTTP is stateless; cookies are how a server recognises me.
- 304 = nothing changed, so the browser uses its saved copy.
- `json.load` reads a file; `json.loads` reads a string.

## Day 14 - Thu 24 Dec 2026: Calling APIs with requests

### Habit to watch: using variables from outside a function
- I've done this three times: `books` (Day 4), `thub` (Day 5) and `username` (today).
- Why it's a problem: the function only works if a variable with that exact
  name exists outside it, so it's hard to reuse or test.
- Fix: pass the value in, e.g. `def get_user_data(username):`.
- Quick check: does every variable in my function come from its parameters,
  from `self`, or from inside the function? (Imports and constants are fine.)

### Testing "no internet" without unplugging anything
- Change the host to one ending in `.invalid`, e.g. `https://api.github.invalid`.
- `.invalid` is reserved so it never exists, so my computer can't find a server.
- It raises `requests.exceptions.ConnectionError`, the same error as having
  no internet, so it tests the same `except` block.
- Python has its own built-in `ConnectionError`, which is a different class,
  so use the full `requests.exceptions` name.

### Did the server reply?
- Yes: I get a status code, even for a 404 or 500. Check it, or use `raise_for_status()`.
- No (timeout, no connection): I get an exception and there's no `r`. Use `try/except`.

### Still fuzzy on
- nil

## Day 15 - Fri 25 Dec 2026: Christmas! .env

### Why .env exists
- Secrets (tokens, API keys) and settings go in `.env`, which Git ignores, so they never end up on GitHub.
- `.env.example` is committed with fake values, so others know what to fill in.
- `load_dotenv()` loads the file into environment variables, and `os.getenv("NAME")` reads one.
- If a variable is already set for real (e.g. in PowerShell or on a server), it wins over `.env`.

### Checking that Git ignores it
- `git check-ignore -v .env` shows which rule ignores it. No output means it isn't ignored.
- A rule matches the whole name, so `.env` doesn't ignore `.env.example`.

### When a value is missing
- Don't use a made-up default like `"no token"`: it looks like real data and hides the real problem.
- If the program can't work without it, stop with a clear message using `sys.exit()`.
- Bug I hit: `DEFAULT_USER=` left blank gives `""`, not `None`, so `is None` missed it.

### params vs headers vs body
- `params=` goes in the URL: what I want (e.g. page 2).
- `headers=` travels beside the URL: information about the request (e.g. who I am).
- `json=` goes in the body: the data I'm sending.

### Which step failed?
DNS → TCP → TLS → request → response → render
- "Connection refused" (TCP): the computer was found, but no program is listening on that port.
- "Certificate has expired" (TLS): the request was never sent, so a token in it stays safe.

### Git
- Delete a branch on GitHub: `git push origin --delete branch_name` (no `origin/` in front of the name).

### Still fuzzy on
- POST vs PUT: when to use each in real life, and how to put data in the body.
- Why a request can get stuck without a timeout.