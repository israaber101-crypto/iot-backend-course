# Assignment 10 — Open source simulation

**Difficulty:** ⭐⭐⭐⭐⭐ **Points:** 9 **Where:** your fork of this course repo

## The idea

In professional work, **writing the code is not the end**. You propose a change, someone
reviews it, they ask for something to be different, and you revise. A Pull Request is
that conversation, and it is the normal way changes enter a shared codebase.

Your teacher acts as the maintainer here. Expect to be asked for changes — that is the
assignment working, not you failing.

## Steps

1. In your fork, make sure you are on your week-01 branch and it is up to date with
   upstream (assignment 7, step 5).

2. Do real work in `weeks/week-01/lab/starter/` — this is the same starter used by the
   Week 01 FastAPI assignment. Produce **at least 3 meaningful commits**, following
   assignment 3's standard.

3. Push and open a Pull Request:

   - Base: `Hacenbens/iot-backend-course` `main`
   - Head: your fork, `student/YOUR_USERNAME/week-01`
   - Title: `[W01] Firstname Lastname — Git ladder`
   - Fill in the PR template properly. "Fixed stuff" is not a description.

4. The auto-tests run on your PR. If they fail, read the log, fix it locally, commit,
   and push to the **same branch** — the PR updates itself. You do not open a new one.

5. **The maintainer will request changes.** Read the review comments, make the changes
   as new commits on the same branch, push, and reply to the comments saying what you did.

6. Repeat until approved.

## Done when

- [ ] A PR is open from your fork to the course repo
- [ ] It contains at least 3 meaningful commits
- [ ] CI is green
- [ ] You received review feedback and **pushed at least one commit in response to it**
- [ ] You replied to the reviewer

## Check yourself

`check.py` marks this one `~` — it is judged from the PR itself, which local history
cannot show. What it *can* confirm is the branch and push state from assignment 7.

## Common mistakes

- **Opening a new PR after each fix.** Push to the same branch instead; that is what a PR tracks.
- **Taking review personally.** Requested changes are the standard outcome of a first PR, including for professionals.
- **Silent fixes.** Push the change *and* reply. Reviewers are not watching your commits in real time.
- **Editing files outside `lab/starter/`.** The PR rules forbid it and CI will not run.
