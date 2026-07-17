"""Auto-grading tests — Week 08: week08_docker_capstone
Teacher B owns this file.
"""
import pytest, subprocess, time, requests

def test_dockerfile_exists():
    """A Dockerfile must exist in the starter."""
    import pathlib
    assert pathlib.Path("weeks/week-08/lab/starter/Dockerfile").exists()

def test_docker_compose_exists():
    """A docker-compose.yml must exist."""
    import pathlib
    assert pathlib.Path("weeks/week-08/lab/starter/docker-compose.yml").exists()

def test_health_endpoint_in_code():
    """Source code must define a /health endpoint."""
    import pathlib, re
    starter = pathlib.Path("weeks/week-08/lab/starter")
    health_found = False
    for f in starter.rglob("*.py"):
        if "/health" in f.read_text():
            health_found = True
            break
    assert health_found, "/health endpoint not found in source code"

def test_env_example_present():
    """A .env.example must be present so no secrets are hardcoded."""
    import pathlib
    assert pathlib.Path("weeks/week-08/lab/starter/.env.example").exists() or            pathlib.Path("shared/docker/.env.example").exists()
