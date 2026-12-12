class Employee:  # instance as first argument
    # instance is passed in automatically ; so is it the object the variable points to
    # will be considered as self?
    # yep the object the variable name points to gets passed into
    # self
    raise_amount = 1.04

    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.Email = first + last + "@gmail.com"

    def fullname(self):
        return f"{self.first} {self.last}"


emp_1 = Employee('Dayan', 'Tan', 5000)
emp_2 = Employee('Test', 'User', 2000)

# without innit method
# emp_1.Email = "dayanpot@gmail.com"
# emp_2.Email = "testuser@gmail.com"

print(emp_1.Email)
print(emp_2.Email)
# with innit method

emp_1 = Employee("Dayan", "Tan", 5000)
print(vars(emp_1))              # is raise_amount in here?
print(emp_1.raise_amount)       # ...but this still works?

emp_1.raise_amount = 2.0
print(vars(emp_1))              # what's new?
print(vars(Employee)["raise_amount"])
