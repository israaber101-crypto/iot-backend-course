# Week 1 — Python & dev environment

> **This week you build the backend of an IoT gateway** — a service that sensors can
> talk to over the network. Every assignment adds a piece of it.

## Learning objectives

By the end of this week you will be able to:
- Set up a Python 3.11 virtual environment and manage dependencies with pip
- Use Git for version control and push code to GitHub
- Explain the HTTP request/response cycle and the role of status codes
- Run a basic FastAPI application locally
- Validate incoming data with Pydantic, and choose sensible REST verbs and status codes
- Say what a web framework is doing for you, having written a socket server without one

## Materials

| File | Description |
|---|---|
| `slides/week-01-lecture.html` | Python Backends for IoT — the main lecture, open in a browser |
| `slides/git-github-lecture.html` | Git & GitHub lecture — open in a browser |
| `assignment/git-ladder/` | **Track 1** — 12 Git assignments, with a self-check script |
| `assignment/gateway/` | **Track 2** — build the IoT gateway, with a self-check script |
| `assignment/ASSIGNMENT.md` | How the two tracks fit together and what to hand in |
| `assignment/RUBRIC.md` | How the gateway is marked |
| `lab/starter/` | Where your submission files go |

## How the week runs

1. Read the [Git & GitHub lecture](slides/git-github-lecture.html), then work through
   the [Git ladder](assignment/git-ladder/README.md). It teaches **how to work**.
2. Work through [`slides/week-01-lecture.html`](slides/week-01-lecture.html) to set up
   your environment and meet HTTP, FastAPI and REST.
3. Work through the [gateway assignments](assignment/gateway/README.md) in order. They
   teach **what to build**, and they build one project, not ten exercises.
4. Run both self-check scripts before you submit — they report what a grader would find.
5. Open a PR following the [student guide](../../docs/STUDENT_GUIDE.md).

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
