# Week 7 — Case Studies (ATM & Library Management)

## ATM Application (Python skeleton)
```python
# ATM skeleton: atm.py
class Account:
    def __init__(self, acc_no, pin, balance=0):
        self.acc_no = acc_no; self.pin = pin; self.balance = balance
    def authenticate(self, pin): return self.pin == pin
    def withdraw(self, amt):
        if amt <= self.balance: self.balance -= amt; return True
        return False
    def deposit(self, amt): self.balance += amt

class ATM:
    def __init__(self): self.accounts = {}
    def add_account(self, acc): self.accounts[acc.acc_no] = acc
    def run(self): pass  # CLI loop for insert card, enter pin, choose operations
```

### ATM Class Diagram (Mermaid)
```mermaid
classDiagram
    class ATM {
      +dict accounts
      +run()
    }
    class Account {
      -acc_no
      -pin
      -balance
      +authenticate(pin)
      +withdraw(amt)
      +deposit(amt)
    }
    ATM "1" --> "*" Account
```

## Library Management System (Python skeleton)
```python
# library.py
class Book:
    def __init__(self, isbn, title, author): ...
class Member:
    def __init__(self, member_id, name): ...
class Library:
    def add_book(self, book): ...
    def lend_book(self, isbn, member_id): ...
```

### Library Class Diagram (Mermaid)
```mermaid
classDiagram
    class Library { +add_book(book) +lend_book(isbn,member_id) +return_book(isbn) }
    class Book { -isbn -title -author }
    class Member { -member_id -name }
    Library "1" --> "*" Book
    Library "1" --> "*" Member
```
