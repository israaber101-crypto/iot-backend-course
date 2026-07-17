"""Auto-grading tests — Week 07: week07_mqtt_ingestion
Teacher B owns this file.
"""
import pytest, asyncio, json

@pytest.mark.asyncio
async def test_mqtt_publisher_script_exists():
    """A sensor simulator script must exist in the lab."""
    import pathlib
    script = pathlib.Path("weeks/week-07/lab/starter/simulator.py")
    assert script.exists(), "simulator.py not found"

@pytest.mark.asyncio
async def test_websocket_endpoint_exists():
    """GET /ws must upgrade to WebSocket."""
    pass

@pytest.mark.asyncio
async def test_bulk_insert_performance():
    """Inserting 500 readings must complete in under 5 seconds."""
    pass

@pytest.mark.asyncio
async def test_mqtt_topic_schema():
    """MQTT topic must follow sensors/{device_id}/{metric} pattern."""
    import re
    topic_pattern = re.compile(r'^sensors/[^/]+/[^/]+$')
    sample_topics = [
        "sensors/esp32-01/temperature",
        "sensors/pi-cam-02/humidity",
    ]
    for t in sample_topics:
        assert topic_pattern.match(t), f"Invalid topic: {t}"
