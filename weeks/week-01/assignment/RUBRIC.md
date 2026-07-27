# Week 01 — Gateway rubric

**Title:** Build an IoT Gateway
**Due:** End of Week 01 (before next session)
**Submission:** Repository URL + Pull Request URL, reported in the Week 01 PR on this repo

The Git ladder has its own rubric — see [`git-ladder/README.md`](git-ladder/README.md).

---

## Grading

| Category | Points | What earns them |
|---|---|---|
| Project structure | 10 | `app/`, `docs/`, `experiments/` present and populated; files where they belong |
| Virtual environment configured | 10 | `.venv/` works and appears nowhere in Git history |
| `requirements.txt` works | 10 | A clean environment built from it runs the app; every import pinned |
| FastAPI endpoints | 25 | `/`, `/health`, `/sensor-reading` all correct; Pydantic on request **and** response |
| HTTP status codes | 10 | 201 on creation, 422 on invalid input, and the student can explain 404 vs 405 |
| Git history | 15 | ≥4 meaningful `w01:` commits that tell the story of the week |
| Pull Request quality | 10 | Reviewable PR: what, how to run, what is uncertain; evidence of self-review |
| README documentation | 10 | A stranger gets from `git clone` to a running server without asking |
| **Total** | **100** | |

Only 25 points are the code. The rest is what makes code usable by other people.

---

## Written work

Four of the ten assignments produce documents rather than code, and they are where
understanding actually shows. They are marked inside the categories above — a project
with working endpoints but empty `docs/` does not reach full marks on structure or
README.

| Document | From | Looking for |
|---|---|---|
| `docs/environment.md` | Assignment 2 | Explanation in their own words, not pasted output |
| `docs/tcp-notes.md` | Assignment 3 | Can name what FastAPI does on their behalf |
| `docs/http-notes.md` | Assignment 5 | Understands 404 vs 405, and where `content-type` came from |
| `docs/api-design.md` | Assignments 6–7 | Justifies verbs and status codes; nouns not verbs in paths |
| `docs/protocols.md` | Assignment 9 | Argues from initiation, failure, power, listeners — not slogans |

---

## Before marking by hand

```bash
python weeks/week-01/assignment/gateway/check_gateway.py --repo <their-clone> --full
```

`--full` rebuilds a clean virtualenv from their `requirements.txt` and imports their
app inside it, which settles the reproducibility categories without a manual attempt.

The script covers structure, environment hygiene, dependencies, endpoint behaviour,
status codes, and commit shape. What it cannot judge — reasoning quality, PR writing,
whether the documents show understanding — is exactly what to spend your time on.

---

## Feedback template

```
Structure        : X/10 —
Virtual env      : X/10 —
requirements.txt : X/10 —
Endpoints        : X/25 —
Status codes     : X/10 —
Git history      : X/15 —
Pull Request     : X/10 —
README           : X/10 —

Total: X/100

Strongest part:
One thing to change next week:
```
