# Assignment 9 — Merge conflict

**Difficulty:** ⭐⭐⭐⭐⭐ **Points:** 10 **Where:** the same shared repo

## The idea

When two branches change **the same lines of the same file**, Git stops and asks you.
It is not broken and you did nothing wrong — Git simply cannot know which version is
correct. Only a human knows that.

Conflicts feel like a disaster the first time and like a Tuesday after the fifth. The
goal of this assignment is to get you to the fifth.

## Scenario

Both of you edit the same greeting.

## Steps

1. On `main`, `app.py` contains:

   ```python
   print("Hello")
   ```

   Commit and push it.

2. **Partner A** on `feature/english` changes that line to `print("Hello World")`, commits.
3. **Partner B** on `feature/french` changes the **same line** to `print("Bonjour")`, commits.

   > Solo version: make both branches yourself from the same starting commit.

4. Merge the first branch into `main`. It works.
5. Merge the second. Git refuses:

   ```
   CONFLICT (content): Merge conflict in app.py
   Automatic merge failed; fix conflicts and then commit the result.
   ```

6. Open `app.py`. Git has written **both** versions into the file, marked up like this:

   ```python
   <<<<<<< HEAD
   print("Hello World")
   =======
   print("Bonjour")
   >>>>>>> feature/french
   ```

   Read it as: *above the `=======` is what was already on the branch you are standing
   on; below it is what you tried to merge in.* Git is showing you the two candidates
   and waiting.

7. **Resolve it.** Edit the file until it says what you want it to say — keep one
   version, or combine them, e.g. `print("Hello World / Bonjour")`. Then delete all
   three marker lines. The file must be valid Python again.

8. Finish the merge:

   ```bash
   git add app.py
   git commit -m "w01: merge french greeting, keep both languages"
   git push
   ```

`git status` talks you through every step of this. Read it instead of guessing.

If you panic at any point: `git merge --abort` puts everything back exactly as it was.
Nothing is at stake.

## Done when

- [ ] A merge commit exists where **both sides changed the same file**
- [ ] **No conflict markers remain** in any committed file
- [ ] `app.py` is valid Python and expresses a real decision
- [ ] You can explain in one sentence why Git could not resolve it automatically

## Check yourself

```bash
python check.py 9 --repo /path/to/pair-repo
```

The checker verifies a *genuine* conflict — it compares both parents of the merge
against their common ancestor and requires an overlapping file. A clean merge does
not count.

## Common mistakes

- **Committing the markers.** The most common failure. Your code will not even parse. The checker rejects it and so will CI.
- **Deleting the whole file to "fix" it.** That resolves nothing and loses both people's work.
- **`git checkout --theirs` without reading.** Fine when you mean it; a silent loss of your partner's work when you do not.
- **Panicking.** `git merge --abort`. Then try again.
