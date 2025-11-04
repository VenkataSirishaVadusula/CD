# Week 11 — Activity Diagrams

## ATM Withdraw Activity
```mermaid
flowchart TD
  A[Start] --> B[Authenticate]
  B --> C{Authenticated?}
  C -- No --> D[End]
  C -- Yes --> E[Enter amount]
  E --> F{Sufficient balance?}
  F -- No --> G[Show error] --> D
  F -- Yes --> H[Dispense cash] --> I[Print receipt] --> D
```

## Mapping to 3-layer objects
- Presentation: ATM UI (card reader, display)
- Business: Auth service, Transaction logic
- Data: Account database / BankServer
