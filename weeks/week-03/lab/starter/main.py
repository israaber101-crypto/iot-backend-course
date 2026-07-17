"""
Week 03 — starter scaffold.
Teacher B: populate this file with the appropriate starter code.
"""
from fastapi import FastAPI

app = FastAPI(title=f"IoT Backend — Week 03")

@app.get("/health")
def health():
    return {"status": "ok", "week": 03}
