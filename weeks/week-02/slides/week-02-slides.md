# Week 2 — REST API design with FastAPI
## Backend for IoT & Embedded Systems

---

## Section 1 — REST constraints

REST is not just "using HTTP". Six constraints define it:

1. **Client-server** — device and backend are independent
2. **Stateless** — each request carries all needed context (no sessions on the server)
3. **Cacheable** — GET responses can be cached by intermediaries
4. **Uniform interface** — consistent resource naming and methods
5. **Layered system** — client doesn't care if it hits a gateway or direct server
6. **Code on demand** (optional)

**For IoT:** statelessness is critical — devices reconnect unpredictably.

---

## Section 2 — Resource naming

```
# Good — noun, plural, hierarchical
GET  /devices              list all devices
POST /devices              register a new device
GET  /devices/{id}         get one device
PUT  /devices/{id}         update device config
DELETE /devices/{id}       deregister device

GET  /devices/{id}/readings    readings for one device
POST /devices/{id}/readings    ingest new reading

# Bad
GET /getDevice
POST /createNewDevice
GET /deviceReadingsList
```

---

## Section 3 — Pydantic v2

```python
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class DeviceCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    device_type: str = Field(..., pattern="^(esp32|rpi|arduino)$")
    location: Optional[str] = None

class DeviceResponse(BaseModel):
    id: int
    name: str
    device_type: str
    registered_at: datetime

    model_config = {"from_attributes": True}  # v2 replaces orm_mode
```

**Never expose your ORM model directly** — always use a response schema.

---

## Section 4 — Full CRUD example

```python
from fastapi import FastAPI, HTTPException
from typing import dict

app = FastAPI()
db: dict[int, dict] = {}  # in-memory for now
next_id = 1

@app.post("/devices", response_model=DeviceResponse, status_code=201)
def register_device(device: DeviceCreate):
    global next_id
    record = {"id": next_id, **device.model_dump(), "registered_at": datetime.utcnow()}
    db[next_id] = record
    next_id += 1
    return record

@app.get("/devices/{device_id}", response_model=DeviceResponse)
def get_device(device_id: int):
    if device_id not in db:
        raise HTTPException(status_code=404, detail="Device not found")
    return db[device_id]
```

---

## Section 5 — OpenAPI docs

FastAPI generates `/docs` (Swagger UI) and `/redoc` automatically.

For IoT this matters: your embedded systems team uses these docs to build firmware.

```python
app = FastAPI(
    title="IoT Device Registry",
    description="Manages device registration and sensor readings",
    version="1.0.0",
)

@app.post("/devices", response_model=DeviceResponse,
          summary="Register a new IoT device",
          response_description="The created device record")
```

---

## Summary

- REST statelessness fits IoT perfectly — devices are unreliable clients
- Resource URLs are nouns, HTTP methods are the verbs
- Pydantic v2 validates input at the boundary — errors never reach your business logic
- `response_model` controls what gets sent back — never return internal state accidentally
