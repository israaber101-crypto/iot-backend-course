# Assignment 6 — Merge

**Difficulty:** ⭐⭐⭐ **Points:** 6 **Where:** your `student-profile` folder

## The idea

Branches diverge so that work can happen in parallel — and then they **rejoin**. A
merge commit is the only kind of commit with two parents, which is exactly how the
history records "these two lines of work became one".

## Scenario

The about-page rewrite from assignment 5 turned out well. Ship it.

## Steps

1. Go to the branch that should **receive** the work:

   ```bash
   git switch main
   ```

   Merging is always "bring *that* branch into the one I am standing on". Getting this
   backwards is a rite of passage.

2. Merge:

   ```bash
   git merge --no-ff feature/about -m "w01: merge about section into main"
   ```

   `--no-ff` forces a real merge commit even when Git could have just slid `main`
   forward. Use it here so the join is visible in the graph.

3. Look at what you made:

   ```bash
   git log --oneline --graph
   ```

   You should see the two lines split apart and come back together.

4. Confirm `README.md` on `main` now contains the work from the branch.

5. Clean up the branch that has served its purpose:

   ```bash
   git branch -d feature/about
   ```

   Git only allows `-d` if the work is safely merged — it is protecting you. (`-D`
   forces deletion; do not reach for it until you know why `-d` refused.)

## Done when

- [ ] `main` contains at least one **merge commit** (a commit with two parents)
- [ ] The work from `feature/about` is present on `main`
- [ ] You can point at the split-and-rejoin in `git log --graph`

## Check yourself

```bash
python check.py 6 --repo .
```

## Common mistakes

- **Merging from the wrong side.** Standing on `feature/about` and running `git merge main` brings main *into your branch* — the opposite of what you wanted.
- **Deleting the branch before merging.** Then `-d` refuses, and forcing it strands your commits.
- **Expecting a merge commit after a fast-forward.** Without `--no-ff`, Git often just moves the pointer and no merge commit exists to find.
