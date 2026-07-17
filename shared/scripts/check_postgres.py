"""Quick connectivity check — run before starting any week that uses PostgreSQL."""
import os, sys
import asyncpg, asyncio
from dotenv import load_dotenv

load_dotenv("shared/docker/.env")

async def check():
    try:
        conn = await asyncpg.connect(
            user=os.getenv("POSTGRES_USER", "iot_user"),
            password=os.getenv("POSTGRES_PASSWORD", "changeme"),
            database=os.getenv("POSTGRES_DB", "iot_db"),
            host=os.getenv("POSTGRES_HOST", "localhost"),
            port=int(os.getenv("POSTGRES_PORT", 5432)),
        )
        version = await conn.fetchval("SELECT version()")
        await conn.close()
        print(f"✓ PostgreSQL connected: {version[:40]}")
    except Exception as e:
        print(f"✗ Cannot connect to PostgreSQL: {e}")
        sys.exit(1)

asyncio.run(check())
