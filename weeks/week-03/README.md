# Week 3 — PostgreSQL & SQLAlchemy ORM

## Learning objectives

- Connect a FastAPI application to a PostgreSQL database
- Define SQLAlchemy 2.0 ORM models and map them to database tables
- Perform async CRUD operations using `AsyncSession`
- Design a relational schema suitable for IoT device and sensor data

## Prerequisites

Docker must be installed. Start the database:

```bash
cd weeks/week-03
docker-compose up -d
```

Copy the environment file:

```bash
cp ../../shared/.env.example lab/starter/.env
```

## Lab goal

Extend the Week 2 device registry to persist data in PostgreSQL.
Add a `SensorReading` model and store incoming readings via the API.

## Key concepts

- `AsyncSession` vs `Session` — use async to avoid blocking the event loop
- `relationship()` for ORM joins between `Device` and `SensorReading`
- Index on `timestamp` column — critical for time-series IoT queries
- Connection pooling — why it matters when hundreds of devices connect simultaneously
