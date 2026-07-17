# Week 4 — Database migrations with Alembic

## Learning objectives

- Understand why schema migrations are essential for deployed services
- Initialize Alembic and configure it to work with SQLAlchemy async models
- Auto-generate, review, and apply migrations
- Safely roll back a migration without losing data

## Lab goal

Add an `alerts` table and a `sensor_type` column to the existing schema using two separate migration files.
Demonstrate a clean `downgrade` back to the previous version.

## Key commands

```bash
# Initialize (first time only)
alembic init alembic

# Generate a migration from model changes
alembic revision --autogenerate -m "add alerts table"

# Apply all pending migrations
alembic upgrade head

# Roll back one step
alembic downgrade -1

# Check current version
alembic current
```

## Key concepts

- Migration as a version graph — not a linear list
- `autogenerate` detects model changes but does not detect data migrations
- Always review auto-generated migration files before applying
- Never edit a migration that has already been applied to a shared database
