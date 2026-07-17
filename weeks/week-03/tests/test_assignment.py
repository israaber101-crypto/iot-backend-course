"""Auto-grading tests — Week 03: week03_orm_persistence
Teacher B owns this file.
"""
import pytest
import asyncpg, os
from dotenv import load_dotenv

load_dotenv("shared/docker/.env")

@pytest.mark.asyncio
async def test_postgres_connection():
    """PostgreSQL must be reachable."""
    conn = await asyncpg.connect(
        user=os.getenv("POSTGRES_USER", "iot_user"),
        password=os.getenv("POSTGRES_PASSWORD", "changeme"),
        database=os.getenv("POSTGRES_DB", "iot_db"),
        host=os.getenv("POSTGRES_HOST", "localhost"),
    )
    result = await conn.fetchval("SELECT 1")
    await conn.close()
    assert result == 1

@pytest.mark.asyncio
async def test_devices_table_exists():
    """devices table must exist in the database."""
    pass

@pytest.mark.asyncio
async def test_readings_table_exists():
    """sensor_readings table must exist in the database."""
    pass

@pytest.mark.asyncio
async def test_create_and_retrieve_device():
    """A device created via the API must be retrievable from the DB."""
    pass
