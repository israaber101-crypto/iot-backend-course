"""
Auto-grading tests for Week 1.
Run locally: pytest weeks/week-01/tests/ -v
These same tests run in GitHub Actions on every PR.
"""
import pytest
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "lab", "starter"))

from fastapi.testclient import TestClient


@pytest.fixture
def client():
    from main import app
    return TestClient(app)


def test_health_endpoint_exists(client):
    """GET /health must return 200."""
    response = client.get("/health")
    assert response.status_code == 200


def test_health_returns_ok(client):
    """GET /health must return {"status": "ok"}."""
    response = client.get("/health")
    data = response.json()
    assert data.get("status") == "ok"


def test_status_endpoint_exists(client):
    """GET /status must not return 404 or 500."""
    response = client.get("/status")
    assert response.status_code == 200, (
        f"Expected 200, got {response.status_code}. "
        "Make sure you implemented GET /status."
    )


def test_status_has_cpu_percent(client):
    """GET /status must include cpu_percent as a float."""
    data = client.get("/status").json()
    assert "cpu_percent" in data, "Missing field: cpu_percent"
    assert isinstance(data["cpu_percent"], (int, float))


def test_status_has_ram_fields(client):
    """GET /status must include ram_used_mb and ram_total_mb as integers."""
    data = client.get("/status").json()
    assert "ram_used_mb" in data, "Missing field: ram_used_mb"
    assert "ram_total_mb" in data, "Missing field: ram_total_mb"
    assert isinstance(data["ram_used_mb"], int)
    assert isinstance(data["ram_total_mb"], int)
    assert data["ram_total_mb"] > 0
    assert data["ram_used_mb"] <= data["ram_total_mb"]


def test_status_has_uptime(client):
    """GET /status must include uptime_seconds as an integer >= 0."""
    data = client.get("/status").json()
    assert "uptime_seconds" in data, "Missing field: uptime_seconds"
    assert isinstance(data["uptime_seconds"], int)
    assert data["uptime_seconds"] >= 0


def test_status_has_python_version(client):
    """GET /status must include python_version as a string."""
    data = client.get("/status").json()
    assert "python_version" in data, "Missing field: python_version"
    assert isinstance(data["python_version"], str)
    assert data["python_version"].startswith("3.")
