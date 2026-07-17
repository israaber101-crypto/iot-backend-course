from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

app = FastAPI(
    title="IoT Device Registry",
    description="Register and manage IoT devices",
    version="1.0.0",
)

# In-memory store — replaced by PostgreSQL in week 3
_devices: dict[int, dict] = {}
_next_id: int = 1


# ---------------------------------------------------------------------------
# Schemas — TODO: add field validation (min_length, pattern, etc.)
# ---------------------------------------------------------------------------

class DeviceCreate(BaseModel):
    name: str
    device_type: str       # TODO: restrict to "esp32" | "rpi" | "arduino"
    location: Optional[str] = None


class DeviceResponse(BaseModel):
    id: int
    name: str
    device_type: str
    location: Optional[str]
    registered_at: datetime


# ---------------------------------------------------------------------------
# Routes — TODO: implement PUT and DELETE
# ---------------------------------------------------------------------------

@app.post("/devices", response_model=DeviceResponse, status_code=201,
          summary="Register a new IoT device")
def register_device(device: DeviceCreate):
    global _next_id
    record = {
        "id": _next_id,
        **device.model_dump(),
        "registered_at": datetime.utcnow(),
    }
    _devices[_next_id] = record
    _next_id += 1
    return record


@app.get("/devices", response_model=list[DeviceResponse],
         summary="List all registered devices")
def list_devices():
    return list(_devices.values())


@app.get("/devices/{device_id}", response_model=DeviceResponse,
         summary="Get a single device by ID")
def get_device(device_id: int):
    if device_id not in _devices:
        raise HTTPException(status_code=404, detail="Device not found")
    return _devices[device_id]


# TODO: implement PUT /devices/{device_id}
# TODO: implement DELETE /devices/{device_id}
# TODO: implement GET /devices/{device_id}/readings (with query param ?limit=10)
