# Week 1 — Python & dev environment
## Backend for IoT & Embedded Systems

---

## Section 1 — Why Python for IoT backends?

- Readable syntax → fast iteration during hardware debugging
- Massive ecosystem: FastAPI, SQLAlchemy, OpenCV, paho-mqtt — all in one language
- Async-first: handles many concurrent device connections without threads
- Runs on the server (not the device) — no memory constraints

---

## Section 2 — Python environment setup

```bash
# Install Python 3.11 (Ubuntu)
sudo apt update && sudo apt install python3.11 python3.11-venv

# Create isolated environment
python3.11 -m venv .venv
source .venv/bin/activate

# Confirm
python --version   # Python 3.11.x
```

**Rule:** one `.venv` per project. Never install packages globally.

---

## Section 3 — HTTP fundamentals

Every IoT device communicates over HTTP. Know these:

| Method | Meaning | Example |
|---|---|---|
| GET | Read data | Fetch device status |
| POST | Create / send data | Send sensor reading |
| PUT | Replace a resource | Update device config |
| DELETE | Remove a resource | Deregister device |

**Status codes to memorize:**
- `200 OK`, `201 Created`, `204 No Content`
- `400 Bad Request`, `401 Unauthorized`, `404 Not Found`
- `422 Unprocessable Entity` (Pydantic validation failure)
- `500 Internal Server Error`

---

## Section 4 — Your first FastAPI app

```python
# main.py
from fastapi import FastAPI
import psutil, platform

app = FastAPI(title="IoT Backend", version="0.1.0")

@app.get("/")
def root():
    return {"message": "IoT backend is running"}

@app.get("/health")
def health():
    return {
        "status": "ok",
        "cpu_percent": psutil.cpu_percent(),
        "ram_percent": psutil.virtual_memory().percent,
        "platform": platform.system(),
    }
```

Run: `uvicorn main:app --reload`
Open: `http://localhost:8000/docs`

---

## Section 5 — Git workflow for this course

```bash
git init
git add .
git commit -m "w01: initial project setup"

# Branch per feature
git checkout -b feature/add-health-endpoint
# ... work ...
git commit -m "w01: add /health endpoint with system info"
git push origin feature/add-health-endpoint
```

**Commit message convention:**
`w01: short description of change`

---

## Summary

- Python venv isolates dependencies — always activate before working
- HTTP methods map to CRUD operations on resources
- FastAPI gives you type-safe endpoints + auto-docs for free
- Git commits early and often — your history tells the story of your work
