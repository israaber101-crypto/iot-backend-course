# Assignment 1 — System status endpoint

**Due:** Before start of Week 2  
**Submission:** Pull Request from `student/YOUR_USERNAME/week-01` → `main`

---

## Objective

Build a FastAPI application that exposes system resource information over HTTP.
An IoT management dashboard will call this endpoint to monitor server health.

---

## Requirements

### Endpoint: `GET /status`

Must return a JSON object with the following fields:

| Field | Type | Description |
|---|---|---|
| `cpu_percent` | float | Current CPU usage (0.0–100.0) |
| `ram_used_mb` | int | RAM currently in use (megabytes) |
| `ram_total_mb` | int | Total installed RAM (megabytes) |
| `uptime_seconds` | int | Seconds since the process started |
| `python_version` | string | e.g. `"3.11.9"` |

### Endpoint: `GET /health`

Must return `{"status": "ok"}` with status code `200`.

### Code requirements

- Use type annotations on all function parameters and return types
- Use a Pydantic `BaseModel` as the response model for `/status`
- The application must start without errors: `uvicorn main:app --reload`

---

## Rubric

| Criterion | Points |
|---|---|
| `/status` returns all 5 required fields with correct types | 40 |
| Pydantic response model used correctly | 20 |
| Type annotations present | 15 |
| `/health` returns `{"status": "ok"}` | 10 |
| At least 3 meaningful Git commits | 10 |
| No unused imports or dead code | 5 |
| **Total** | **100** |

---

## Submission checklist

- [ ] Branch named `student/YOUR_USERNAME/week-01`
- [ ] PR title: `[W01] Firstname Lastname — Lab submission`
- [ ] PR description template filled in
- [ ] Auto-tests pass (check the GitHub Actions status on your PR)
- [ ] No `.env` file committed
