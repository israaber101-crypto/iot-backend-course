# Final Challenge — IoT Gateway v1

**Difficulty:** ⭐⭐⭐⭐⭐ **This is what carries your Week 01 marks.**

Ten assignments built the pieces. This is where you assemble them, review your own
work honestly, and ship it.

---

## What you deliver

A public repository, `iot-gateway`, containing:

```
iot-gateway/
├── README.md               what it is, how to run it, what it does
├── requirements.txt        generated, current, complete
├── .gitignore              venv and secrets excluded
├── app/
│   └── main.py             the service
├── docs/
│   ├── environment.md      assignment 2
│   ├── tcp-notes.md        assignment 3
│   ├── http-notes.md       assignment 5
│   ├── api-design.md       assignments 6 and 7
│   └── protocols.md        assignment 9
└── experiments/
    ├── echo_server.py      assignment 3
    └── echo_client.py
```

### The service must expose

| Endpoint | Returns | Status |
|---|---|---|
| `GET /` | `{"status": "ok"}` | 200 |
| `GET /health` | Real CPU, RAM, uptime, Python version | 200 |
| `POST /sensor-reading` | Confirmation of a validated reading | 201 |
| Anything invalid to `/sensor-reading` | Validation detail | 422 |
| An unknown path | | 404 |
| A wrong verb on a known path | | 405 |

The last three you do not implement. You must be able to explain who does.

---

## Ship it like an engineer

1. **Do the final work on a branch**, not on `main`:

   ```bash
   git switch -c feature/gateway-v1
   ```

2. **Open a Pull Request in your own repository.** You are the maintainer this week.

3. **Write the PR properly.** It is worth 10 points, and this is what a PR is for:

   - What this delivers, in two or three sentences
   - How to run and verify it
   - One thing you would do differently with more time
   - One thing you are unsure about, where you want feedback

4. **Review your own PR before merging.** Read the diff file by file, as a stranger.
   You will find something. Fix it in a new commit — that commit is evidence of
   review, not a sign of failure.

5. Merge it.

6. Put the **repository URL** and the **PR URL** into your Week 01 submission on the
   course repo.

---

## Before you submit

```bash
python check_gateway.py --repo ~/path/to/iot-gateway
```

Green is necessary, not sufficient. The checker cannot read your reasoning, and half
the marks live in documents it can only confirm exist.

---

## How this is marked

| Category | Points | What earns them |
|---|---|---|
| Project structure | 10 | Files where they belong; `app/`, `docs/`, `experiments/` populated |
| Virtual environment configured | 10 | `.venv/` works and is absent from Git history |
| `requirements.txt` works | 10 | A clean environment built from it runs your app |
| FastAPI endpoints | 25 | All three work, correct shapes, Pydantic on both directions |
| HTTP status codes | 10 | 201 on creation, 422 on invalid, and you can explain 404 vs 405 |
| Git history | 15 | ≥4 meaningful `w01:` commits telling the story of the week |
| Pull Request quality | 10 | A PR someone could actually review, with evidence of self-review |
| README documentation | 10 | A stranger gets from clone to running server without asking you |
| **Total** | **100** | |

Only a quarter of this is the code. The rest is what makes code usable by other
people — which is most of the job.

---

## What "meaningful commits" means here

Your history should let someone reconstruct your week without asking. Something like:

```
w01: initialize project
w01: add gitignore and project structure
w01: install FastAPI and pin dependencies
w01: add echo server experiment
w01: add root and health endpoints
w01: document HTTP investigation
w01: design sensor API
w01: receive and validate sensor readings
w01: report real system health
w01: pin dependencies and document setup
```

Ten commits, each one a step you actually took, each message true. That is not
performance for the grader — it is the history you would want if you came back to this
project in March.
