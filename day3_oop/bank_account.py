class BankAccount:
    bank_name = "DBS"

    def __init__(self, owner, balance):
        self.owner = owner
        self._balance = balance

    @property
    def balance(self):
        return self._balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Please input a valid amount!")
        if amount > self.balance:
            raise ValueError(
                f"Insufficient funds! balance:{self.balance} tried:{amount}")
        else:
            self._balance -= amount
            print(
                f"${amount} successfully withdrawn! Current Balance: {self.balance}")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid input! Please input a correct amount")
        else:
            self._balance += amount
            print(
                f"Successfully deposited ${amount}. Current Balance: ${self.balance}")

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
# accounts = [dayan, other]


print(dayan.balance)
# dayan.balance = 5
dayan.deposit(500)
dayan.withdraw(500)
print(dayan)
