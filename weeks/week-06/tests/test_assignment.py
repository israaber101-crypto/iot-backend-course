"""Auto-grading tests — Week 06: week06_security
Teacher B owns this file.
"""
import pytest
from httpx import AsyncClient, ASGITransport

@pytest.mark.asyncio
async def test_protected_endpoint_without_key_returns_401():
    """Any protected endpoint called without auth must return 401."""
    pass

@pytest.mark.asyncio
async def test_login_returns_jwt():
    """POST /auth/token with valid credentials must return access_token."""
    pass

@pytest.mark.asyncio
async def test_invalid_token_returns_401():
    """A tampered JWT must be rejected with 401."""
    pass

@pytest.mark.asyncio
async def test_rate_limit_returns_429():
    """Exceeding rate limit must return 429."""
    pass

@pytest.mark.asyncio
async def test_no_secrets_in_code():
    """Source files must not contain hardcoded secrets."""
    import pathlib, re
    secret_pattern = re.compile(r'(password|secret|api_key)\s*=\s*["'][^"']{6,}["']', re.IGNORECASE)
    starter = pathlib.Path("weeks/week-06/lab/starter")
    violations = []
    for f in starter.rglob("*.py"):
        content = f.read_text()
        if secret_pattern.search(content):
            violations.append(str(f))
    assert not violations, f"Hardcoded secrets found in: {violations}"
