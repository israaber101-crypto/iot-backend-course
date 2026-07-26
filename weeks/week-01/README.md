# Week 1 — Python & dev environment

## Learning objectives

By the end of this week you will be able to:
- Set up a Python 3.11 virtual environment and manage dependencies with pip
- Use Git for version control and push code to GitHub
- Explain the HTTP request/response cycle and the role of status codes
- Run a basic FastAPI application locally

## Materials

| File | Description |
|---|---|
| `slides/git-github-lecture.html` | Git & GitHub lecture — open in a browser |
| `slides/week-01-slides.md` | Lecture slides |
| `lab/starter/` | Your starting point — work here |
| `assignment/ASSIGNMENT.md` | This week's assignment spec and rubric |

## Lab instructions

1. Follow `slides/week-01-slides.md` sections 1–3 to set up your environment
2. Open `lab/starter/` and follow the instructions in its `README.md`
3. When your lab is complete, open a PR following the [student guide](../../docs/STUDENT_GUIDE.md)

## Key concepts

- `venv` — isolates your project's Python packages
- `uvicorn` — the ASGI server that runs FastAPI
- `GET /` vs `GET /health` — the difference between a homepage and a health check
- JSON as the wire format for IoT sensor data

## Common issues

| Problem | Fix |
|---|---|
| `python: command not found` | Use `python3` or install Python 3.11 |
| `uvicorn: command not found` | Activate your venv first: `source .venv/bin/activate` |
| Port 8000 already in use | `uvicorn main:app --port 8001` |
