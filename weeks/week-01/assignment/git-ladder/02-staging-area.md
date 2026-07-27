# Assignment 2 — The staging area

**Difficulty:** ⭐⭐ **Points:** 8 **Where:** your `student-profile` folder

## The idea

`git add` does **not** save your work. It answers a different question:
*what goes into the next snapshot?*

That is why the staging area exists. You are often halfway through two things at once;
staging lets you commit the finished one and leave the other for later. A commit
should be one complete thought, not "everything that happened to be on disk".

The mirror image of that question is `.gitignore`: *what may never enter a snapshot
at all?* Secrets and virtualenvs belong there. This is not hypothetical — committing
a `.env` file is how real credentials leak.

## Scenario

You are mid-session. Three files are open and all three are modified, but only one
piece of work is actually finished.

## Steps

1. In the same repository, make sure you have three files: `README.md`, `main.py`
   and `notes.txt`. Create the missing ones.
2. Modify **all three**.
3. Stage and commit **only** `main.py`:

   ```bash
   git add main.py
   git status          # read this carefully before committing
   git commit -m "w01: implement main entry point"
   ```

   At this moment `README.md` and `notes.txt` are still modified and still unstaged.
   `git status` shows them under "Changes not staged for commit". That is the whole
   lesson — look at it before you continue.

4. Now commit the other two, in their own commit.
5. Create a `.gitignore` and commit it. At minimum it must cover:

   ```
   .env
   .venv/
   venv/
   ```

## Done when

- [ ] One commit contains `main.py` **and neither of the other two files**
- [ ] A later commit brings in `README.md` and `notes.txt`
- [ ] `.gitignore` is committed and covers both `.env` and a virtualenv folder
- [ ] No `.env` file and no virtualenv folder is tracked

## Check yourself

```bash
python check.py 2 --repo .
```

## Common mistakes

- **`git add .`** — the one command that makes this assignment impossible. Name the file.
- **Adding `.gitignore` after the fact.** If a file is already tracked, ignoring it later does nothing; you must `git rm --cached` it first.
- **Thinking staged means saved.** Until you commit, a staged change is still only a plan.
