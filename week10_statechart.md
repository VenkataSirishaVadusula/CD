# Week 10 — State Chart Diagrams

## ATM Session Statechart
```mermaid
stateDiagram-v2
  [*] --> Idle
  Idle --> CardInserted : card_in
  CardInserted --> Authenticated : valid_pin
  Authenticated --> TransactionSelected : select_tx
  TransactionSelected --> Processing : process
  Processing --> Authenticated : complete
  Authenticated --> Idle : eject_card
  Authenticated --> CardInserted : timeout
```

## Book Lifecycle (Library)
```mermaid
stateDiagram-v2
  [*] --> Available
  Available --> Borrowed : lend
  Borrowed --> Overdue : due_date_passed
  Borrowed --> Returned : return
  Returned --> Available : process_return
```
