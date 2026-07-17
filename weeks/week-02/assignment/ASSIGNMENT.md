# Assignment 2 — Device registry API

**Due:** Before start of Week 3  
**Submission:** Pull Request from `student/YOUR_USERNAME/week-02` → `main`

---

## Objective

Extend the Week 2 lab to build a complete device registry REST API.
An embedded device (ESP32) should be able to register itself, send readings, and be queried.

---

## Requirements

### Device endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/devices` | Register a new device |
| GET | `/devices` | List all devices (with optional `?type=esp32` filter) |
| GET | `/devices/{id}` | Get a single device |
| PUT | `/devices/{id}` | Update device name or location |
| DELETE | `/devices/{id}` | Deregister a device |

### Reading endpoints

| Method | Path | Description |
|---|---|---|
| POST | `/devices/{id}/readings` | Submit a sensor reading |
| GET | `/devices/{id}/readings` | List readings (optional `?limit=20&metric=temperature`) |

### Validation rules

- `device_type` must be one of: `esp32`, `rpi`, `arduino`
- `name` must be 2–100 characters
- Reading `value` must be a float
- Reading `metric` must be one of: `temperature`, `humidity`, `motion`, `light`

---

## Rubric

| Criterion | Points |
|---|---|
| All 7 endpoints implemented and return correct status codes | 35 |
| Pydantic validation enforced (invalid input returns 422) | 25 |
| `?type=` filter works on GET /devices | 10 |
| `?limit=` and `?metric=` filters work on GET readings | 10 |
| Proper 404 when device not found | 10 |
| At least 5 meaningful Git commits | 5 |
| No unused code | 5 |
| **Total** | **100** |
