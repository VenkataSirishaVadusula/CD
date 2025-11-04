# Week 8 — Use Case Diagrams and Scenarios

## ATM Use Case Diagram
```mermaid
usecaseDiagram
  actor Customer
  Customer --> (Authenticate)
  Customer --> (Withdraw Cash)
  Customer --> (Deposit Cash)
  Customer --> (Check Balance)
  Customer --> (Print Receipt)
```

### Use Case: Withdraw Cash
- Primary actor: Customer
- Precondition: Customer authenticated with valid PIN
- Main flow:
  1. Customer selects "Withdraw".
  2. System prompts for amount.
  3. Customer enters amount.
  4. System checks balance; dispenses cash if sufficient and updates balance.
  5. System prints receipt.
- Alternate flow: insufficient funds -> display error and abort.

## Library Use Case Diagram
```mermaid
usecaseDiagram
  actor Librarian
  actor Member
  Librarian --> (Add Book)
  Librarian --> (Update Inventory)
  Member --> (Search Book)
  Member --> (Borrow Book)
  Member --> (Return Book)
```

### Use Case: Borrow Book (scenario)
- Precondition: Member account active.
- Main flow: Member searches -> selects book -> system checks availability -> assigns book to member -> updates due date.
- Exception: book not available -> place hold.
