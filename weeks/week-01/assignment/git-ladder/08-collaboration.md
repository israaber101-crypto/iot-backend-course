# Assignment 8 — Collaboration

**Difficulty:** ⭐⭐⭐⭐ **Points:** 8 **Where:** a shared repo with your partner

## The idea

Two people, one project, at the same time, without stepping on each other. This works
because each person's work happens on its own branch and only meets the other's at
merge time.

Here the two features touch **different files**, so both merges are clean. Assignment 9
is what happens when they do not.

## Setup — pairs

Work in pairs. One of you creates a public repo called `git-pair-<name1>-<name2>`,
then adds the other as a collaborator:

> GitHub → your repo → **Settings** → **Collaborators** → **Add people**

Both partners clone it. Seed it with a `main.py` containing a `main()` that prints a
menu, and commit that to `main` before you split up.

> **Working alone?** You can do this solo: create both branches yourself and merge
> them one after the other. You lose the experience of someone else's commits
> arriving, but the concept and the check are identical. Say so in your submission.

## Steps

1. **Partner A** creates `feature/login`, adds a `login()` function in a **new file**
   `login.py`, commits, pushes.
2. **Partner B** creates `feature/menu`, adds a `menu()` function in a **new file**
   `menu.py`, commits, pushes.

   ```bash
   git switch -c feature/login
   # ... work, commit ...
   git push -u origin feature/login
   ```

3. Merge A's branch into `main` first:

   ```bash
   git switch main
   git pull                       # get whatever is already on the server
   git merge --no-ff feature/login -m "w01: merge login feature"
   git push
   ```

4. Now the **other partner** merges theirs. Before merging, they must `git pull` to
   pick up the login work that just landed. Then merge `feature/menu` the same way.

5. Both partners run `git pull` and confirm they each have both features.

Notice what step 4 required: the second person had to take the first person's work
into account before adding their own. That habit — pull before you merge — is what
keeps teams out of trouble.

## Done when

- [ ] `main` contains **two merge commits**, one per feature branch
- [ ] Both features are present on `main` and it still runs
- [ ] Both partners' names appear in `git log` (if working in a pair)
- [ ] No conflict occurred — the features lived in separate files

## Check yourself

```bash
python check.py 8 --repo /path/to/pair-repo
```

## Common mistakes

- **Both editing `main.py`.** That is assignment 9, one assignment early. Keep features in separate files here.
- **Merging without pulling first.** The second merge then rejects your push, and the fix is more confusing than just pulling.
- **Pushing to `main` directly instead of merging a branch.** No merge commits, nothing learned.
