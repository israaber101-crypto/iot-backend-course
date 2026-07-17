"""Auto-grading tests — Week 05: week05_opencv_vision
Teacher B owns this file.
"""
import pytest, base64, pathlib
from httpx import AsyncClient, ASGITransport

SAMPLE_IMAGE = pathlib.Path("weeks/week-05/tests/sample.jpg")

@pytest.mark.asyncio
async def test_analyze_endpoint_accepts_image():
    """POST /analyze must return 200 with detections list."""
    pass

@pytest.mark.asyncio
async def test_analyze_returns_bounding_boxes():
    """Response must contain a 'detections' key with a list."""
    pass

@pytest.mark.asyncio
async def test_analyze_rejects_non_image():
    """POST /analyze with a text file must return 422."""
    pass

@pytest.mark.asyncio
async def test_stream_endpoint_exists():
    """GET /stream must return 200 with content-type multipart/x-mixed-replace."""
    pass
