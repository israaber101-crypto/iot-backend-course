# Capstone — Full IoT backend system

**Due:** Demo day (end of Week 8)  
**Format:** Live demo + code review via PR

---

## Objective

Build and deploy a complete IoT backend system that integrates all course components.
The system must be callable from a real embedded device or a provided simulator.

---

## System requirements

### Services (all running via docker-compose)

- [ ] FastAPI application on port 8000
- [ ] PostgreSQL database
- [ ] Mosquitto MQTT broker on port 1883

### API endpoints (minimum)

| Endpoint | Week source |
|---|---|
| `POST /devices` — register device | W2 |
| `GET /devices/{id}` — get device | W2 |
| `POST /devices/{id}/readings` — ingest reading | W3 |
| `POST /analyze` — image analysis | W5 |
| `POST /auth/token` — get JWT | W6 |
| `GET /health` — health check | W8 |
| `WS /ws/alerts` — real-time alerts | W7 |

### Data pipeline

- [ ] MQTT subscriber running for `sensors/#` topic
- [ ] Readings persisted to PostgreSQL via bulk insert
- [ ] Alerts pushed via WebSocket when a threshold is exceeded

### Security

- [ ] Device endpoints require valid API key
- [ ] Admin endpoints require valid JWT
- [ ] No secrets committed to the repository

### Operations

- [ ] `docker-compose up --build` starts everything with one command
- [ ] `GET /health` returns `{"status": "ok"}` when all services are up
- [ ] Alembic migrations run automatically on startup

---

## Grading

| Criterion | Weight |
|---|---|
| **Functionality** — all required endpoints work and return correct responses | 40% |
| **Code quality** — clean structure, naming, no dead code, no secrets in repo | 30% |
| **Live demo** — callable from simulator or real device during demo day | 30% |

### Demo format (10 minutes per student)

1. `docker-compose up --build` in front of the panel
2. Show `GET /health` returns `ok`
3. Register a device via `POST /devices`
4. Run the MQTT simulator — show readings appearing in the database
5. Trigger a WebSocket alert
6. Call `POST /analyze` with a sample image
7. Brief code walkthrough (2 minutes)
