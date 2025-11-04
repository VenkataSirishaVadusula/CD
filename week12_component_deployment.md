# Week 12 — Component & Deployment Diagrams

## Component Diagram (IEKart)
```mermaid
graph TD
  UI[Web UI] --> API[REST API]
  API --> AuthService[Auth Service]
  API --> OrderService[Order Service]
  API --> InventoryService[Inventory Service]
  InventoryService --> DB[(Inventory DB)]
  OrderService --> DBOrders[(Orders DB)]
```

## Deployment Diagram
```mermaid
graph LR
  Browser[Client Browser] -->|HTTPS| LB[Load Balancer]
  LB --> Web[Web Servers (Node/Express) x3]
  Web --> App[App Servers (Microservices)]
  App --> DB[(Cloud DB Cluster)]
  App --> Cache[(Redis Cache)]
```

## Notes
- Use HTTPS, secure channels between components.
- Deploy DB as managed service; use replication for HA.
- Containerize services and use orchestration (K8s) for production.
