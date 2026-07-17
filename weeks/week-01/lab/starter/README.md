# Lab 1 — Python setup & first FastAPI endpoint

## Goal

Build a `/status` endpoint that returns CPU and RAM usage as JSON.
This is the kind of health-check endpoint an IoT gateway needs.

## Step 1 — Activate your environment

```bash
cd weeks/week-01/lab/starter
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install fastapi uvicorn psutil
```

## Step 2 — Run the starter

```bash
uvicorn main:app --reload
```

Open `http://localhost:8000/docs` and explore the auto-generated docs.

## Step 3 — Your task

Open `main.py` and complete the `TODO` sections:

1. Add a `GET /status` endpoint that returns:
   - `cpu_percent` (float)
   - `ram_used_mb` (int)
   - `ram_total_mb` (int)
   - `uptime_seconds` (int)

2. Add proper type annotations to your function

3. Commit your changes:
   ```bash
   git add .
   git commit -m "w01: implement /status endpoint"
   ```

## Testing

```bash
curl http://localhost:8000/status
```

Expected shape:
```json
{
  "cpu_percent": 12.5,
  "ram_used_mb": 1024,
  "ram_total_mb": 8192,
  "uptime_seconds": 3600
}
```
