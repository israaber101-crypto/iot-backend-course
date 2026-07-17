"""
Week 06 — starter scaffold.
Teacher B: populate this file with the appropriate starter code.
"""
from fastapi import FastAPI

app = FastAPI(title=f"IoT Backend — Week 06")

@app.get("/health")
def health():
    return {"status": "ok", "week": 06}
