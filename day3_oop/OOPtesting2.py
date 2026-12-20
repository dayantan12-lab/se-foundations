# Learning about class objects


class Person:
    i = 12345


dayan = Person()

print(dayan.i)

print(vars(dayan))
print(Person.__dict__)
