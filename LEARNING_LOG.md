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
