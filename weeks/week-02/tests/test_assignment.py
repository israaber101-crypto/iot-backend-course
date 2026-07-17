"""Auto-grading tests — Week 02: week02_device_registry
Teacher B owns this file.
"""
import pytest
from httpx import AsyncClient, ASGITransport

@pytest.mark.asyncio
async def test_create_device():
    """POST /devices must return 201 with device id."""
    pass

@pytest.mark.asyncio
async def test_get_device_not_found():
    """GET /devices/999 must return 404."""
    pass

@pytest.mark.asyncio
async def test_create_device_missing_field():
    """POST /devices without required field must return 422."""
    pass

@pytest.mark.asyncio
async def test_list_devices():
    """GET /devices must return a list."""
    pass

@pytest.mark.asyncio
async def test_delete_device():
    """DELETE /devices/{id} must return 204."""
    pass
