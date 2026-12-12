class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = f"${balance}"

    def withdraw(self, amount):
        if amount > self.balance:
            raise ValueError(
                f"Insufficient funds! balance:{self.balance} tried:{amount}")
        else:
            self.balance -= amount
            print(f" ${amount} successfully withdrawn!")

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Invalid input! Please input a correct amount")
        else:
            self.balance += amount
            print(
                f"Successfully deposited ${amount}. Current balance: ${self.balance}")


dayan = BankAccount("Dayan", 10000)


print(dayan.balance)
dayan.deposit(10000)
print(dayan.balance)
