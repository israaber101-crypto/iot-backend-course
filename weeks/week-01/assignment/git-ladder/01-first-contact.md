# Assignment 1 — First contact with Git

**Difficulty:** ⭐ **Points:** 5 **Where:** your `student-profile` folder

## The idea

Git does not save files. It saves **snapshots of a whole project, in order**. Each
snapshot is a commit, and each commit knows the one before it. That chain is your
history.

## Scenario

You are starting a new project: a small profile page about yourself.

## Steps

1. Create a folder called `student-profile`, outside this course folder, and enter it.
2. Turn it into a repository:

   ```bash
   git init
   ```

3. Create `README.md` containing your full name and your student ID. Commit it.
4. Create `about.txt` describing yourself in two or three lines. Commit it.
5. Go back to `README.md`, add a line about what you want to build this semester.
   Commit that change too.

Run `git status` before and after every `git add`. Read what it tells you — it is
the most useful command in Git and the one beginners ignore.

At the end, look at what you built:

```bash
git log --oneline
```

## Done when

- [ ] The repository has **at least 3 commits**
- [ ] `README.md` and `about.txt` are both tracked
- [ ] `README.md` appears in **at least 2 different commits** (created, then edited)
- [ ] Every commit message follows `w01: short description`

Expected shape:

```
w01: update README
w01: add about page
w01: initial project
```

## Check yourself

```bash
python check.py 1 --repo .
```

## Common mistakes

- **Committing everything at once.** Three separate steps means three commits.
- **`git add` then stopping.** `add` does not save anything — assignment 2 is entirely about this.
- **Editing README but never committing the edit.** The check looks for README in two commits.
