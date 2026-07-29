from fastapi import FastAPI
import psutil
import time

app = FastAPI(
    title="IoT Backend — Week 1",
    description="System health endpoints",
    version="0.1.0",
)
START_TIME = time.time()


@app.get("/")
def root():
    return {"message": "Week 1 starter is running"}


@app.get("/health")
def health():
    """Basic liveness check. Required by all IoT-facing services."""
    return {"status": "ok"}


# TODO: import psutil and time at the top of the file


@app.get("/status")
def status():
    """
    Return current system resource usage.

    This endpoint lets an IoT management dashboard check
    the health of the backend server at a glance.

    TODO: implement this endpoint.
    It should return cpu_percent, ram_used_mb, ram_total_mb, uptime_seconds.
    """
    raise NotImplementedError("Complete this endpoint in the lab")
