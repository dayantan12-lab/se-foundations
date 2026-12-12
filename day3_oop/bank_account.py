class BankAccount:
    bank_name = "DBS"

    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Please input a valid amount!")
        if amount > self.balance:
            raise ValueError(
                f"Insufficient funds! balance:{self.balance} tried:{amount}")
        else:
            self.balance -= amount
            print(f" ${amount} successfully withdrawn! Balance: {self.balance}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid input! Please input a correct amount")
        else:
            self.balance += amount
            print(
                f"Successfully deposited ${amount}. Current balance: ${self.balance}")

    def __repr__(self):
        return f"BankAccount(owner={self.owner!r}, balance={self.balance!r})"

    def __str__(self):
        return f"{self.owner.title()}'s {self.bank_name} account has ${self.balance}"


dayan = BankAccount("dayan", 10000)
other = BankAccount("bob", 50)
# print(repr(dayan))
# print(BankAccount.__repr__(dayan))
# print(str(dayan))
# print(dayan)
# print(vars(BankAccount))
accounts = [dayan, other]
print(other)
