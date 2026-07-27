# Week 01 — Build an IoT Gateway

> By the end of this week you will have built the backend of an **IoT gateway**:
> a service that sensors can talk to over the network.

This is not ten disconnected exercises. It is **one project that grows**, and every
assignment adds a piece of it. When you finish, you will have something that runs,
that you built from an empty folder, and that you can show someone.

The Git ladder taught you how to work. This teaches you what to build.

---

## The path

| | Assignment | Difficulty | What it adds to the gateway |
|---|---|---|---|
| 1 | [Create your backend project](01-create-project.md) | ⭐ | The skeleton: venv, requirements, structure |
| 2 | [Know your environment](02-know-your-environment.md) | ⭐ | Nothing — you learn where you are standing |
| 3 | [Speak TCP by hand](03-speak-tcp.md) | ⭐⭐⭐ | Nothing — you feel the problem HTTP solves |
| 4 | [Your first API](04-first-api.md) | ⭐⭐ | `GET /` and a stubbed `GET /health` |
| 5 | [Explore HTTP](05-explore-http.md) | ⭐⭐ | Nothing — you interrogate what you built |
| 6 | [Design the sensor API](06-design-the-api.md) | ⭐⭐⭐ | A design, on paper, before any code |
| 7 | [Receive a sensor reading](07-sensor-reading.md) | ⭐⭐⭐ | `POST /sensor-reading` with validation |
| 8 | [Make `/health` real](08-real-health.md) | ⭐⭐⭐⭐ | Actual CPU and RAM, properly typed |
| 9 | [Choose the right protocol](09-choose-protocol.md) | ⭐⭐⭐ | Nothing — you argue about architecture |
| 10 | [Make it reproducible](10-reproducible.md) | ⭐⭐ | Proof someone else can run it |
| — | [**IoT Gateway v1**](FINAL-CHALLENGE.md) | ⭐⭐⭐⭐⭐ | The whole thing, submitted |

Three of these produce no code at all. That is deliberate. Assignment 3 exists so that
assignment 4 feels like a relief; assignment 6 exists so that assignment 7 is typing
rather than thinking; assignment 9 exists because choosing the wrong protocol is a
mistake no amount of good code repairs.

---

## Where this lives

**Your own repository, not your fork of this course.**

The gateway is *yours*. It is the first thing in your portfolio, it will keep growing
in the weeks ahead, and its history should be your work from the first commit.

1. On GitHub, create a new **public** repository called `iot-gateway`.
   No README, no `.gitignore` — assignment 1 has you make those.
2. Clone it somewhere outside this course folder.
3. Work there all week.

You already know how to do this from the Git ladder. That was the point of it.

Structure you are aiming for:

```
iot-gateway/
├── README.md
├── requirements.txt
├── .gitignore
├── app/
│   └── main.py
└── docs/
    ├── environment.md      (assignment 2)
    ├── api-design.md       (assignment 6)
    └── protocols.md        (assignment 9)
```

---

## Commit convention

Same as everywhere in this course: `w01: short description`.

Your gateway's history is graded. Four meaningful commits minimum — and after the
Git ladder, "meaningful" should not need explaining.

---

## Check your own work

```bash
python check_gateway.py --repo ~/path/to/iot-gateway
```

It inspects your project the way a person would: is the structure there, does the
virtualenv stay out of Git, does `requirements.txt` pin what you actually import, do
the endpoints answer, are the status codes right, does the history tell a story.

It starts your app in a temporary process to test the endpoints, so make sure it runs
first. If it cannot start your app, that is the finding.

The endpoint checks need `httpx` in your virtualenv (assignment 1 installs it). Without
it those checks report `-` and skip rather than failing — your app is unaffected.

Run it before you submit. Everything it reports, your teacher would have found anyway.

---

## How this is graded

The ten assignments are the **path**; the [Final Challenge](FINAL-CHALLENGE.md) is
what carries the marks:

| Category | Points |
|---|---|
| Project structure | 10 |
| Virtual environment configured | 10 |
| `requirements.txt` works | 10 |
| FastAPI endpoints | 25 |
| HTTP status codes used correctly | 10 |
| Git history (≥4 meaningful commits) | 15 |
| Pull Request quality | 10 |
| README documentation | 10 |
| **Total** | **100** |

Notice that only 25 of 100 is the endpoints. The rest is everything around the
code — which is roughly the ratio in professional work, and it is the part
self-taught developers skip.

Graded separately from the [Git ladder](../git-ladder/README.md).

---

## Submitting

Your gateway is in your own repo, so you submit it there:

1. Do the final integration work on a branch, not on `main`
2. Open a Pull Request **in your own repository** — yours to write, yours to merge
3. Write the PR properly: what it does, how to run it, what you would do next
4. Put the repository URL and the PR URL in your Week 01 submission on the course repo

You are the maintainer this time. Review your own PR before you merge it, and be
harder on it than you want to be.
