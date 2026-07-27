# Assignment 7 — GitHub

**Difficulty:** ⭐⭐⭐ **Points:** 8 **Where:** your `git-practice` repo, then your fork

## The idea

GitHub is not Git. GitHub is **another repository, on a server**. `git push` copies
commits you already made up to it; it creates nothing. Everything you learned in
assignments 1–6 is still exactly true — there is just a fourth place now.

This assignment also teaches the one command you will run **every single week of this
course**: syncing new material down from the teacher's repo.

## Steps

### Part 1 — publish your practice repository

1. On GitHub, create an empty public repository named `git-practice`.
2. Connect your local folder to it and push:

   ```bash
   git remote add origin https://github.com/YOUR_USERNAME/git-practice.git
   git push -u origin main
   ```

3. Refresh the GitHub page. Your commits from assignments 1–6 are all there, with
   their messages. Nothing new was created — they were copied.

   > `-u` sets the upstream so that later you can just type `git push`.

### Part 2 — the course workflow

4. In your **fork** of the course repo, confirm both remotes exist:

   ```bash
   git remote -v
   # origin    https://github.com/YOUR_USERNAME/iot-backend-course.git   (yours)
   # upstream  https://github.com/Hacenbens/iot-backend-course.git       (course)
   ```

   If `upstream` is missing:

   ```bash
   git remote add upstream https://github.com/Hacenbens/iot-backend-course.git
   ```

5. **Sync new course material.** Do this at the start of every week:

   ```bash
   git fetch upstream
   git switch main
   git merge upstream/main
   ```

   `fetch` downloads and changes none of your files — it is always safe. `merge` is
   what updates them. `git pull` is those two in one step, which is why `pull` can
   surprise you and `fetch` never does.

6. Create your submission branch and push it:

   ```bash
   git switch -c student/YOUR_USERNAME/week-01
   git push -u origin student/YOUR_USERNAME/week-01
   ```

## Done when

- [ ] `git-practice` is on GitHub with your assignment 1–6 history visible
- [ ] Your fork has both `origin` and `upstream` remotes
- [ ] You have run `git fetch upstream` at least once
- [ ] A branch `student/YOUR_USERNAME/week-01` exists **and has been pushed**

## Check yourself

```bash
# run this one inside your fork of the course repo
python weeks/week-01/assignment/git-ladder/check.py 7
```

## Common mistakes

- **Cloning the teacher's repo instead of your fork.** Then you cannot push, and the error message will not obviously say why. `git remote -v` tells you immediately.
- **Working directly on `main`.** Every week's work goes on its own branch.
- **Committing locally and never pushing.** GitHub cannot show what it has not received; "but it's committed!" is not a submission.
