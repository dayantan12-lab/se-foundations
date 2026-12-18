# Learning log

## Day 2 -- GIT

So far i've learnt a lot on how to make commits i am testing whether adding and then adding again before committing will commit both changes 1st change 2nd change

## Day 3 -- OOP

I've learnt a bit on OOP and created a bankaccount class to experiment with OOP methods and learnt special methods such as **repr** and **str**.

## Day 4 -- OOP2

Completed Leetcode 283

Learning about inheritance this is OOP part b.

Learnt about is-a vs has-a when deciding if a class should inherit or be a composition

Also learnt how to use super() and that it accesses the parent class.

One bug I hit today was i forgot to add () onto a method and when i printed it out i got weird numbers versus when using with () i got what i actually needed in shapes.py

Something that surprised me 0.1 + 0.2 has some weird funky behaviour. And when i moved files into different folders i experienced a scare on git cause it said i deleted it but it was all quite simple to fix.

Something i'm still fuzzy on is name mangling; **y inside class A gets renamed to \_A**y, so a subclass's own \_\_y can't overwrite it by accident. It's not real privacy.

## Day 5 -- Modules, Exceptions, Input/Output, Loading/Saving, JSON files

Today i learnt a bit about everything in the title. I think main takeaway is how json files are used to store data and how to create files or json files to store data for my library.py so that i can store the list of books. 

Certain things to watch out for i noted are:
When a function hits an exception: 
1) if it can fix the problem itself, catch it and handle it in the except (e.g. a missing file → start with an empty library);

2) if it can't fix it but can explain it better, catch it and raise a clearer custom error from err so the original cause stays in the traceback (e.g. JSONDecodeError → CorruptFileError); 

3) if it can't fix it and has nothing useful to add, don't catch it at all and let it propagate to the caller, who decides what to do. Never catch an error and silently carry on if you haven't actually fixed it (that's "swallowing" it).

This is for exception handling and what should be the usual SOP(?)

Another thing is:
Rule on whether to include json into .gitignore: commit what's needed to build the thing(requirements.txt, code), and ignore what running it produces.

## Day 6 - Building my first project; A CLI expense tracker

Concerning def add() of ExpenseTracker: --> the evolution of my code and how i made it less repetitive
        # 1) change it to work out next id first then append  because if you add another field you would have to change more
        # 2) changed it so that max has a default value of 0 when list is empty. max still iterates over it but cant give any value and that's when
        # default value kicks in and returns that. 

## Day 7 - Building Project 1 - CLI expense tracker(Completed tasks 4-6 of PLAN.MD, major learning point was in filter() method)

Learnt basic argparse library and the differences between ArgumentParser(), add_subparsers as well as how to add arguments that are positional/required and optional, as well as type= which tells it what the value should be cause all of it is taken in as string through argparse. 
So argumentparser is like a form that contains the different sections, it splits up the CLI command into different sections and separates it into different sections. parse_args() then allows you to access the different values in the different sections.

Note on how type= works, it isn't "the type i want" but "What should i call with the text?" Argparse puts the typed text in the brackets for you.
so type=datetime.fromisoformat without brackets cause if with brackets it will call the method straightaway  and with no text it will crash.

Rule of thumb: raise where you notice the problem, and catch where you can do something about it.

For tracker.py filter() method:
Learning Point - handling the arguments being None in the tracker.py rather than main.py so that main.py can write a simple code of just 1 loop 
and in the filter() method only n if branches are required for n parameters, you start of with a list copy of the current list(so that the orginal list isn't changed) and then you narrow from there using the if branches. 

## Day 8 - Finished building Project 1 

One thing I learned today was that in git -d checks against a branch's upstream when it has one, not just against main. 
Today I learnt how to deal with bad input, specifically using argparse. I learnt the choices keyword argument, as well as how to combine my own function checkers with the type= keyword argument of argpase. 
I also learnt to let main.py handle the printing while tracker.py returns the arguments or raises errors that main.py should be the one handling. 
