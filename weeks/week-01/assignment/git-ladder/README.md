# Week 01 — The Git Ladder

Twelve assignments that take you from `git init` to working like a professional team.
They are not about memorising commands. Each one teaches **one idea**; the commands are
the tools you reach for to solve it.

> Read the lecture first: [`../../slides/git-github-lecture.html`](../../slides/git-github-lecture.html) — open it in a browser.

---

## The progression

| | Stage | Assignments | Where you work |
|---|---|---|---|
| 1 | **Understand** | 1–2 | your own `git-practice` repo |
| 2 | **Practice individually** | 3–6 | your own `git-practice` repo |
| 3 | **Simulate collaboration** | 7–10 | this course repo (your fork) |
| 4 | **Solve real problems** | 11–12 | fork + a team repo |

By the end you should be able to do everyday Git without a cheat sheet.

---

## The twelve

| # | Assignment | Difficulty | Concept | Points |
|---|---|---|---|---|
| 1 | [First contact with Git](01-first-contact.md) | ⭐ | History is a chain of commits | 5 |
| 2 | [The staging area](02-staging-area.md) | ⭐⭐ | You choose what enters a snapshot | 8 |
| 3 | [Commit like a professional](03-professional-commits.md) | ⭐⭐ | History should tell a story | 8 |
| 4 | [Time travel](04-time-travel.md) | ⭐⭐⭐ | Every version is still there | 6 |
| 5 | [Branches](05-branches.md) | ⭐⭐⭐ | Branches are independent histories | 7 |
| 6 | [Merge](06-merge.md) | ⭐⭐⭐ | Branches eventually rejoin | 6 |
| | | | **Part A subtotal** | **40** |
| 7 | [GitHub](07-github.md) | ⭐⭐⭐ | Remote is just another repository | 8 |
| 8 | [Collaboration](08-collaboration.md) | ⭐⭐⭐⭐ | Parallel work without collisions | 8 |
| 9 | [Merge conflict](09-merge-conflict.md) | ⭐⭐⭐⭐⭐ | Git cannot read minds | 10 |
| 10 | [Open source simulation](10-open-source.md) | ⭐⭐⭐⭐⭐ | Review is part of the work | 9 |
| | | | **Part B subtotal** | **35** |
| 11 | [Recover from mistakes](11-recovery.md) | ⭐⭐⭐⭐⭐ | Git is hard to break permanently | 10 |
| 12 | [Mini team project](12-team-project.md) | ⭐⭐⭐⭐⭐ | An authentic team workflow | 15 |
| | | | **Part C subtotal** | **25** |
| | | | **Total** | **100** |

Plus [optional bonus challenges](BONUS.md) — up to **+10**.

This is graded separately from the Week 01 FastAPI assignment
([`../ASSIGNMENT.md`](../ASSIGNMENT.md)). Both are out of 100.

---

## Setup — do this once

### Part A (assignments 1–6): your own practice repository

Assignments 1–6 need a repository you create from nothing — that is the point of
assignment 1. It cannot live inside this course repo.

1. On GitHub, create a **new empty public repository** called `git-practice`
   (no README, no .gitignore — you will make those yourself).
2. On your laptop, somewhere **outside** this course folder:

```bash
mkdir student-profile && cd student-profile
git init
```

You will connect it to GitHub in assignment 7. Work through 1–6 locally first.

### Parts B and C (assignments 7–12): your fork of this repo

You already did this in the student guide — fork, clone, add `upstream`.
See [`docs/STUDENT_GUIDE.md`](../../../../docs/STUDENT_GUIDE.md) if you have not.

---

## Check your own work before submitting

`check.py` reads your real Git history and tells you what is done. It only reads —
it never modifies or uploads anything.

```bash
# inside your git-practice repo
python /path/to/course/weeks/week-01/assignment/git-ladder/check.py

# or point it anywhere
python check.py --repo ~/student-profile

# just one assignment
python check.py 3
```

Output looks like this:

```
  [PASS]  1. First contact with Git
        3 commits, README edited across 2 of them
  [FAIL]  2. The staging area
        no commit contains main.py alone
        → Stage only main.py (git add main.py) while README.md and
          notes.txt stay modified but unstaged, then commit.
```

Run it until Part A is green, then move to Part B. Assignments 10 and 12 are marked
`~` because they are judged from your Pull Request and your team repo, not from local
history — the script cannot see those.

**The script is a mirror, not a grader.** Passing it means your history has the right
shape; your marks also depend on whether the work behind that history is real.

---

## How to submit

One Pull Request, as always: branch `student/YOUR_USERNAME/week-01` on your fork.

Copy [`SUBMISSION.md`](SUBMISSION.md) to
`weeks/week-01/lab/starter/git-ladder-submission.md`, fill it in, and commit it.
It asks for:

- the URL of your `git-practice` repository (Part A)
- the URL of your team repository (assignment 12)
- your `check.py` output, pasted
- short answers to the reflection questions

The reflection answers are what separate "I ran the commands" from "I understood the
idea", and they carry real weight in Part C.

---

## Rules

- Every commit message uses the course convention: `w01: short description`
- Never commit `.env`, secrets, or a virtualenv folder — assignment 2 sets you up to avoid this
- Do not force-push a branch someone else is using
- Getting stuck is normal; getting stuck silently is not. Ask.
