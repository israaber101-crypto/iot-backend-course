# Week 8 — Docker deployment & capstone

## Learning objectives

- Write a `Dockerfile` for a FastAPI application
- Orchestrate multiple services with `docker-compose`
- Implement a `/health` endpoint and structured logging
- Deploy a complete IoT backend system callable from embedded hardware

## Capstone

The capstone integrates all previous weeks into one running system:

| Component | Week origin |
|---|---|
| Device registry REST API | W2 |
| PostgreSQL persistence | W3 |
| Schema migrations | W4 |
| Vision endpoint | W5 |
| JWT + API key auth | W6 |
| MQTT ingestion + WebSocket alerts | W7 |
| Docker deployment | W8 |

## Starting the full system

```bash
docker-compose up --build
```

Services:
- `http://localhost:8000/docs` — FastAPI OpenAPI docs
- `http://localhost:8000/health` — health check
- PostgreSQL on port 5432
- Mosquitto MQTT broker on port 1883

## Capstone grading

| Criterion | Weight |
|---|---|
| Functionality (all endpoints work) | 40% |
| Code quality (structure, naming, no secrets) | 30% |
| Live demo (callable from device or simulator) | 30% |

See `assignment/CAPSTONE.md` for full rubric.
