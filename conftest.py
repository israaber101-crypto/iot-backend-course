"""
Root pytest configuration.
Marks all tests as asyncio by default and loads shared .env.
"""
import pytest
from dotenv import load_dotenv

load_dotenv("shared/docker/.env")

def pytest_configure(config):
    config.addinivalue_line("markers", "asyncio: mark test as async")
