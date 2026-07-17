# Week 7 — Async, MQTT & real-time ingestion

## Learning objectives

- Understand the asyncio event loop and how FastAPI uses it
- Subscribe to MQTT topics using `paho-mqtt` in an async context
- Ingest high-frequency sensor data with bulk PostgreSQL inserts
- Push real-time alerts to browser clients via WebSocket

## Prerequisites

Start the MQTT broker:

```bash
cd weeks/week-07
docker-compose up -d mosquitto
```

Test it with any MQTT client (e.g. MQTT Explorer) or the provided simulator:

```bash
python tests/mqtt_simulator.py
```

## MQTT topic schema (agreed for this course)

```
sensors/{device_id}/{metric}

Examples:
  sensors/esp32-01/temperature
  sensors/esp32-01/humidity
  sensors/rpi-02/motion
```

This schema is used in both the lab and the capstone. Do not change it.

## Key concepts

- `asyncio.create_task()` to run MQTT subscription alongside FastAPI
- `executemany()` for bulk inserts — 10x faster than row-by-row for high-frequency data
- WebSocket lifecycle: connect, receive, send, disconnect
- Back-pressure: what to do when inserts are slower than incoming messages
