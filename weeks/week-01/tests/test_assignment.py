"""Auto-grading tests — Week 01: week01_status_endpoint
Teacher B owns this file.
"""
import pytest
from httpx import AsyncClient, ASGITransport

# Students: import your FastAPI app here
# from main import app

@pytest.mark.asyncio
async def test_status_endpoint_exists():
    """GET /status must return 200."""
    # Uncomment after placing your app in lab/starter/main.py
    # async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
    #     response = await client.get("/status")
    # assert response.status_code == 200
    pass

@pytest.mark.asyncio
async def test_status_returns_json_fields():
    """Response must contain cpu, memory, uptime keys."""
    # required_keys = {"cpu", "memory", "uptime"}
    # async with AsyncClient(transport=ASGITransport(app=app), base_url="http://test") as client:
    #     response = await client.get("/status")
    # data = response.json()
    # assert required_keys.issubset(data.keys()), f"Missing keys: {required_keys - data.keys()}"
    pass
