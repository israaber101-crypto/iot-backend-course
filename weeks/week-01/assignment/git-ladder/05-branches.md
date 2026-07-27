# Assignment 5 — Branches

**Difficulty:** ⭐⭐⭐ **Points:** 7 **Where:** your `student-profile` folder

## The idea

A branch is an **independent line of history**. Work on it cannot affect `main` until
you decide to bring it over. That is what makes experimenting safe: if the idea fails,
you delete the branch and nothing was ever at risk.

The moment this clicks is when you switch branches and watch a file's contents change
in your editor, without you touching it.

## Scenario

You want to rewrite your profile page, but you are not sure the new version is better.

## Steps

1. Make sure you are on `main` and everything is committed:

   ```bash
   git status          # should say "nothing to commit, working tree clean"
   git branch          # shows which branch you are on
   ```

2. Create and switch to a branch:

   ```bash
   git switch -c feature/about
   ```

   (Older form: `git checkout -b feature/about`.)

3. On this branch, make **two commits** that change `README.md` — for example add an
   "About me" section in one commit and expand it in the second.

4. Switch back:

   ```bash
   git switch main
   ```

5. **Open `README.md` now.** Your two commits are gone from the file. They are not
   lost — they are on the other branch. Switch back and forth a couple of times and
   watch the file change. This is the assignment.

6. Compare the two lines of history:

   ```bash
   git log --oneline --graph --all
   ```

## Done when

- [ ] A branch named exactly `feature/about` exists
- [ ] It has **2 commits of its own** that are not on `main`
- [ ] `README.md` differs between the branch and where the branch started
- [ ] You have seen the file change when switching branches

## Check yourself

```bash
python check.py 5 --repo .
```

## Common mistakes

- **Committing to `main` by accident.** Run `git branch` before you commit — the `*` shows where you are. This is the single most common Git mistake in this course.
- **Creating the branch but never switching to it.** `git branch x` creates; `git switch x` moves you.
- **Uncommitted changes when switching.** Commit them first, or Git will carry them across and confuse you.
