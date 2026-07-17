"""
Auto-grading tests for Week 2 — Device registry API.
Run locally: pytest weeks/week-02/tests/ -v
"""
import pytest
import sys, os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lab", "starter"))

from fastapi.testclient import TestClient


@pytest.fixture
def client():
    from main import app
    return TestClient(app)


@pytest.fixture
def registered_device(client):
    """Create a device and return its record."""
    resp = client.post("/devices", json={
        "name": "sensor-01",
        "device_type": "esp32",
        "location": "Lab A"
    })
    assert resp.status_code == 201
    return resp.json()


# ── POST /devices ────────────────────────────────────────────────────────────

def test_register_device_returns_201(client):
    resp = client.post("/devices", json={"name": "test-device", "device_type": "esp32"})
    assert resp.status_code == 201

def test_register_device_returns_id(client):
    resp = client.post("/devices", json={"name": "test-device", "device_type": "rpi"})
    assert "id" in resp.json()

def test_register_device_invalid_type_returns_422(client):
    resp = client.post("/devices", json={"name": "test", "device_type": "unknown"})
    assert resp.status_code == 422

def test_register_device_name_too_short_returns_422(client):
    resp = client.post("/devices", json={"name": "x", "device_type": "esp32"})
    assert resp.status_code == 422


# ── GET /devices ─────────────────────────────────────────────────────────────

def test_list_devices_returns_list(client):
    resp = client.get("/devices")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)

def test_list_devices_type_filter(client, registered_device):
    resp = client.get("/devices?type=esp32")
    assert resp.status_code == 200
    for device in resp.json():
        assert device["device_type"] == "esp32"


# ── GET /devices/{id} ────────────────────────────────────────────────────────

def test_get_device_returns_correct_record(client, registered_device):
    did = registered_device["id"]
    resp = client.get(f"/devices/{did}")
    assert resp.status_code == 200
    assert resp.json()["id"] == did

def test_get_device_not_found_returns_404(client):
    resp = client.get("/devices/99999")
    assert resp.status_code == 404


# ── PUT /devices/{id} ────────────────────────────────────────────────────────

def test_update_device(client, registered_device):
    did = registered_device["id"]
    resp = client.put(f"/devices/{did}", json={"name": "updated-name", "device_type": "esp32"})
    assert resp.status_code == 200
    assert resp.json()["name"] == "updated-name"


# ── DELETE /devices/{id} ─────────────────────────────────────────────────────

def test_delete_device(client, registered_device):
    did = registered_device["id"]
    resp = client.delete(f"/devices/{did}")
    assert resp.status_code in (200, 204)
    # Confirm it's gone
    assert client.get(f"/devices/{did}").status_code == 404


# ── Readings ─────────────────────────────────────────────────────────────────

def test_post_reading(client, registered_device):
    did = registered_device["id"]
    resp = client.post(f"/devices/{did}/readings", json={
        "metric": "temperature",
        "value": 23.5
    })
    assert resp.status_code == 201

def test_post_reading_invalid_metric_returns_422(client, registered_device):
    did = registered_device["id"]
    resp = client.post(f"/devices/{did}/readings", json={
        "metric": "invalid_metric",
        "value": 10.0
    })
    assert resp.status_code == 422

def test_get_readings(client, registered_device):
    did = registered_device["id"]
    client.post(f"/devices/{did}/readings", json={"metric": "humidity", "value": 60.0})
    resp = client.get(f"/devices/{did}/readings")
    assert resp.status_code == 200
    assert isinstance(resp.json(), list)
    assert len(resp.json()) >= 1
