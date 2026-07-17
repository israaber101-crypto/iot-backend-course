#!/usr/bin/env python3
"""
Run this script to verify your local environment is set up correctly.
Usage: python shared/scripts/check_env.py
"""
import sys
import importlib

REQUIRED = [
    ("fastapi", "FastAPI"),
    ("uvicorn", "Uvicorn"),
    ("sqlalchemy", "SQLAlchemy"),
    ("alembic", "Alembic"),
    ("asyncpg", "asyncpg"),
    ("pydantic", "Pydantic"),
]

OPTIONAL = [
    ("cv2", "OpenCV (needed from week 5)"),
    ("paho.mqtt.client", "paho-mqtt (needed from week 7)"),
]

ok = True
print("Checking required packages...")
for mod, name in REQUIRED:
    try:
        m = importlib.import_module(mod)
        ver = getattr(m, "__version__", "?")
        print(f"  ✓  {name} ({ver})")
    except ImportError:
        print(f"  ✗  {name} — NOT FOUND. Run: pip install -r shared/requirements.txt")
        ok = False

print("\nChecking optional packages...")
for mod, name in OPTIONAL:
    try:
        importlib.import_module(mod)
        print(f"  ✓  {name}")
    except ImportError:
        print(f"  -  {name} — not installed yet (install when needed)")

print()
if ok:
    print("Environment is ready.")
else:
    print("Some packages are missing. Fix errors above then re-run this script.")
    sys.exit(1)
