# Lesson 15: Classes, Objects & @dataclass
# Run this file with:  python3 ex15_classes.py
# (No hints — try from memory!)

# TODO 1: Create a class named `BankAccount`:
#   - constructor takes `owner` and `balance` (default balance = 0)
#   - method `deposit(amount)` adds `amount` to balance
#   - method `withdraw(amount)`:
#       - if amount > balance, print "Insufficient funds" and do NOT change balance
#       - otherwise subtract `amount` from balance
#   - method `summary()` returns f"{owner}: {balance}"
#
# Test it:
#   - create account for "Vikas" with starting balance 1000
#   - deposit 500
#   - withdraw 200
#   - try to withdraw 5000 (should print "Insufficient funds")
#   - print summary (Expected: "Vikas: 1300")


class BankAccount:

    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount > self.balance:
            print("Insufficient funds")
        else:
            self.balance -= amount

    def summary(self):
        return f"{self.owner}: {self.balance}"


account = BankAccount("Vikas", 1000)
account.deposit(500)
account.withdraw(200)
account.withdraw(5000)
print(account.summary())


# TODO 2: Create a dataclass named `Book`:
#   - fields: `title` (str), `author` (str), `pages` (int)
#   - create TWO separate Book objects with the exact same values:
#       ("Clean Code", "Robert Martin", 464)
#   - print the first book (check the nice output!)
#   - print whether the two books are equal by value (Expected: True)
from dataclasses import dataclass


@dataclass
class Book:
    title : str
    author : str
    pages : int


book1 = Book("Clean Code", "Robert Martin", 464)
book2 = Book("Clean Code", "Robert Martin", 464)

print(book1.__repr__())
print(book1==book2)
