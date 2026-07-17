#!/usr/bin/env bash
# Run once after cloning to set up your Python environment.
set -e

echo "==> Creating virtual environment..."
python3 -m venv .venv

echo "==> Activating..."
source .venv/bin/activate

echo "==> Installing base dependencies..."
pip install --upgrade pip
pip install fastapi uvicorn[standard] sqlalchemy[asyncio] asyncpg \
            alembic pydantic python-dotenv httpx pytest pytest-asyncio

echo ""
echo "Done. Activate your environment with:"
echo "  source .venv/bin/activate"
