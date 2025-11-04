# Week 9 — Sequence & Communication Diagrams

## ATM: Sequence diagram for Withdraw Cash
```mermaid
sequenceDiagram
  participant Customer
  participant ATM
  participant BankServer
  Customer->>ATM: insert card, enter PIN
  ATM->>BankServer: validate credentials
  BankServer-->>ATM: success
  Customer->>ATM: request withdraw(amount)
  ATM->>BankServer: request withdrawal
  BankServer-->>ATM: approve & debit
  ATM-->>Customer: dispense cash, print receipt
```

## Library: Communication Diagram (simplified)
```mermaid
sequenceDiagram
  Member->>LibraryUI: search(title)
  LibraryUI->>CatalogService: query(title)
  CatalogService-->>LibraryUI: results
  LibraryUI->>Member: display results
```
