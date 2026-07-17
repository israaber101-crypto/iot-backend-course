"""
Week 05 — starter scaffold.
Teacher B: populate this file with the appropriate starter code.
"""
from fastapi import FastAPI

app = FastAPI(title=f"IoT Backend — Week 05")

@app.get("/health")
def health():
    return {"status": "ok", "week": 05}
