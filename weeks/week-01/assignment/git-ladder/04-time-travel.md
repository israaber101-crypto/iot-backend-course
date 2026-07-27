# Assignment 4 — Time travel

**Difficulty:** ⭐⭐⭐ **Points:** 6 **Where:** your `student-profile` folder

## The idea

Once something is committed, it is still there. Every version of every file, forever,
unless you go out of your way to destroy it. Beginners fear Git because they think
they can lose work; in reality committed work is remarkably hard to lose.

This assignment is where that stops being a claim and becomes something you have seen.

## Scenario

A file with three versions, and you need the middle one back.

## Steps

1. Create `notes.txt` containing exactly:

   ```
   Hello
   ```

   Commit it.

2. Change it to exactly `Hello World`. Commit.
3. Change it to exactly `Hello World!!!`. Commit.

   > The three contents must be exact — the checker looks for them.

4. Now explore. Read the output of each of these, do not just run them:

   ```bash
   git log --oneline -- notes.txt     # every commit that touched this file
   git show <sha>:notes.txt           # the file as it was, at that commit
   git diff <old-sha> <new-sha> -- notes.txt
   ```

5. Bring back the **middle** version without deleting any history:

   ```bash
   git restore --source=<sha-of-Hello-World> notes.txt
   ```

   Look at `notes.txt` — it says `Hello World` again. Look at `git log` — nothing was
   lost. You now have the old content in your working directory as an uncommitted change.

6. Decide what to do with it: commit it as a new version, or throw it away with
   `git restore notes.txt`. Either is fine — say which you chose in your submission.

> The older spelling of step 5 is `git checkout <sha> -- notes.txt`. You will see it
> everywhere online. `git restore` is the modern, clearer form and it is what this
> course uses.

## Done when

- [ ] `notes.txt` has been changed in **at least 3 commits**
- [ ] All three versions — `Hello`, `Hello World`, `Hello World!!!` — exist in history
- [ ] You have actually run `git show` and `git restore --source=` and read the output

## Check yourself

```bash
python check.py 4 --repo .
```

## Common mistakes

- **Editing three times, committing once.** Then there is only one version and nothing to travel to.
- **Trailing whitespace or extra lines.** `Hello World!!!` means exactly that.
- **Confusing `git restore <file>` with `git restore --source=<sha> <file>`.** The first throws away your uncommitted changes; the second reaches into history. Know which is which before assignment 11.
