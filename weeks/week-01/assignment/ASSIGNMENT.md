# Week 01 — Assignments

**Due:** Before the start of Week 2
**Submission:** Pull Request from `student/YOUR_USERNAME/week-01` → `main`

Week 01 has two tracks. They are graded separately, each out of 100.

| Track | What it teaches | Where you work |
|---|---|---|
| [**The Git ladder**](git-ladder/README.md) | How to work: version control, branches, collaboration, recovery | your `git-practice` repo, then your fork |
| [**The IoT Gateway**](gateway/README.md) | What to build: environment, HTTP, FastAPI, REST, reproducibility | your own `iot-gateway` repo |

Do the Git ladder first. The gateway assumes you can already branch, commit and open a
Pull Request without being told how.

---

## The story

> By the end of this week you will have built the backend of an IoT gateway —
> a service that sensors can talk to over the network.

Each gateway assignment adds one piece of it. Nothing is a throwaway exercise: the
project you start on day one is the project you submit on the last day, and it keeps
growing in the weeks after that.

---

## What you hand in

One Pull Request on this course repo containing:

- `weeks/week-01/lab/starter/git-ladder-submission.md` — filled in from
  [`git-ladder/SUBMISSION.md`](git-ladder/SUBMISSION.md)
- `weeks/week-01/lab/starter/gateway-submission.md` — your `iot-gateway` repository
  URL, your Pull Request URL, and your `check_gateway.py` output

Both tracks ship a self-check script. Run them before you submit:

```bash
python weeks/week-01/assignment/git-ladder/check.py --repo ~/git-practice
python weeks/week-01/assignment/gateway/check_gateway.py --repo ~/iot-gateway
```

They report what a grader would find. Nothing they flag improves by being ignored.

---

## Grading

- [Git ladder](git-ladder/README.md) — 100 points, plus up to 10 bonus
- [Gateway](RUBRIC.md) — 100 points

---

## Rules

- Commit messages use the course convention: `w01: short description`
- Never commit `.env`, secrets, or a virtualenv
- Do not modify `tests/`, `assignment/`, or `slides/` in this repo
- Your `iot-gateway` repository is public and is your own work

---

> **Note on the `/status` endpoint.** Earlier versions of this course set a standalone
> `/status` assignment. It now lives inside the gateway story as
> [assignment 8 — Make `/health` real](gateway/08-real-health.md), where you replace
> stubbed values with real `psutil` readings behind a Pydantic response model. Same
> requirements, better placed.
