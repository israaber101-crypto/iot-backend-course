# Assignment 3 — Commit like a professional

**Difficulty:** ⭐⭐ **Points:** 8 **Where:** your `student-profile` folder

## The idea

History is written once and read many times — by your teammates, by your future self
at 2am, by whoever has to find which change broke the build. A commit message is a
message **to those people**.

`update` tells them nothing. `w01: fix division by zero in divide()` tells them
everything. The cost is identical.

## Scenario

Build a small calculator, in steps, the way you would actually work.

## Steps

Create `calculator.py` and grow it into a working program with **at least five
commits**. One logical change per commit. For example:

```
w01: create calculator skeleton
w01: implement addition
w01: implement subtraction
w01: handle division by zero
w01: add usage notes to README
```

The rule to internalise: **commit when one thing works**, not when the day ends.

A good message:

- starts with the course prefix `w01: `
- says what changed, in the imperative — "add", "fix", "implement", not "added" or "changes"
- fits in 72 characters
- would still make sense to you in six months

## Done when

- [ ] At least **5 commits**
- [ ] Every message matches `w01: description` and is under 72 characters
- [ ] No message is a bare `update`, `fix`, `changes`, `final`, `test`, or `wip`
- [ ] No single commit touches more than 10 files
- [ ] Reading `git log --oneline` top to bottom explains how the program was built

## Check yourself

```bash
python check.py 3 --repo .
```

## Common mistakes

- **Writing all the code, then splitting it into five commits at the end.** It shows, and it defeats the purpose.
- **"w01: changes"** — passes the prefix rule, fails the point of it. The checker rejects these explicitly.
- **One giant commit plus four typo fixes.** Five commits, five real steps.
