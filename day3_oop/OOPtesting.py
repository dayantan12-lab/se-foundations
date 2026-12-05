class Employee:  # instance as first argument
    # instance is passed in automatically ; so is it the variable
    # will be considered as self?
    # yep the variable name gets passed into
    # self
    def __init__(self, first, last, pay):
        self.first = first
        self.last = last
        self.pay = pay
        self.Email = first + last + "@gmail.com"


emp_1 = Employee('Dayan', 'Tan', 5000)
emp_2 = Employee('Test', 'User', 2000)

# without innit method
# emp_1.Email = "dayanpot@gmail.com"
# emp_2.Email = "testuser@gmail.com"

print(emp_1.Email)
print(emp_2.Email)
# with innit method
