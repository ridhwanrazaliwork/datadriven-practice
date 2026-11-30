# Approval and After

*Approved, declined, or pending. Design the tables that say so.*

[Data Modeling · Medium · on DataDriven](https://datadriven.io/problems/approval_and_after)

## How it went

| | |
|---|---|
| Solved | 2026-11-30 |
| Accepted | on the 3rd submission |
| Hints | none |
| Concepts | Constraints, Data Types, Denormalization, Entities, 1NF, Foreign Keys, One-to-Many, One-to-One, Primary Keys, 2NF, Surrogate Keys, 3NF |

## The design

```mermaid
erDiagram
    fact_loan_app {
        BIGINT application_id PK
        BIGINT customer_sk UK
        INT applied_date_id FK
        BOOLEAN status
        BOOLEAN is_approved
        BOOLEAN is_funded
        INT offer_id
        INT loan_id
        INT offered_amount
        INT funded_amount
    }
    dim_customer {
        BIGINT customer_sk PK
        unspecified credit_segment
    }
    dim_date {
        INT date_id PK
        DATE full_date
        INT month_name
        INT year
    }
    dim_customer only one optionally to zero or more fact_loan_app : "customer_sk"
    dim_date only one optionally to zero or more fact_loan_app : "applied_date_id = date_id"
```

The accepted design is in [`schema.sql`](./schema.sql) as DDL and in [`schema.json`](./schema.json) as JSON.
