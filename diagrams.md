# Mermaid Diagrams

## Flowchart

```mermaid
flowchart TD
    A[Start] --> B{Is it working?}
    B -->|Yes| C[Great!]
    B -->|No| D[Debug]
    D --> E{Found issue?}
    E -->|Yes| F[Fix it]
    E -->|No| G[Ask for help]
    F --> B
    G --> B
    C --> H[End]
    F --> H
```

## Sequence Diagram

```mermaid
sequenceDiagram
    participant User
    participant Client
    participant Server
    participant Database

    User->>Client: Request data
    Client->>Server: API call
    Server->>Database: Query
    Database-->>Server: Results
    Server-->>Client: Response
    Client-->>User: Display data
```

## Class Diagram

```mermaid
classDiagram
    class Animal {
        +String name
        +int age
        +makeSound()
    }
    class Dog {
        +String breed
        +bark()
    }
    class Cat {
        +boolean indoor
        +meow()
    }

    Animal <|-- Dog : inherits
    Animal <|-- Cat : inherits
```

## ER Diagram

```mermaid
erDiagram
    CUSTOMER {
        int id PK
        string name
        string email
        date created_at
    }
    ORDER {
        int id PK
        int customer_id FK
        date order_date
        string status
    }
    PRODUCT {
        int id PK
        string name
        decimal price
    }
    ORDER_ITEM {
        int id PK
        int order_id FK
        int product_id FK
        int quantity
    }

    CUSTOMER ||--o{ ORDER : places
    ORDER ||--o{ ORDER_ITEM : contains
    PRODUCT ||--o{ ORDER_ITEM : included_in
```

## Multi-Diagram Test

### Sub-diagram 1

```mermaid
flowchart LR
    A[Start] --> B[Process]
    B --> C[End]
```

### Sub-diagram 2

```mermaid
flowchart TD
    X[Input] --> Y{Decision}
    Y -->|Yes| Z[Output]
    Y -->|No| W[Retry]
    W --> X
```