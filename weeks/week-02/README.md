# Week 2 — REST API design with FastAPI

## Learning objectives

- Design resource-oriented REST endpoints following naming conventions
- Validate request bodies and path/query parameters with Pydantic v2
- Return appropriate HTTP status codes for success and error cases
- Read and understand auto-generated OpenAPI docs at `/docs`

## Materials

| File | Description |
|---|---|
| `slides/week-02-slides.md` | Lecture slides |
| `lab/starter/` | Device registry scaffold |
| `assignment/ASSIGNMENT.md` | Assignment spec and rubric |
| `tests/test_week02.py` | Auto-grading tests (run locally to check your work) |

## Lab goal

Build a **device registry API** — IoT devices can register themselves, send heartbeats, and be queried by the backend.

## Running tests locally

```bash
cd weeks/week-02
pytest tests/ -v
```

## Key concepts

- Resource naming: `/devices` (collection), `/devices/{id}` (item)
- Pydantic `BaseModel` for input validation
- `HTTPException` for returning errors with the right status code
- `response_model` to control what gets serialized back to the client
