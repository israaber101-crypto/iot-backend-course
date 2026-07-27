# Assignment 11 — Recover from mistakes

**Difficulty:** ⭐⭐⭐⭐⭐ **Points:** 10 **Where:** your `git-practice` repo

## The idea

Almost nothing that is committed can be permanently lost. The reason Git feels
frightening is not that it is dangerous — it is that people do not know which tool
undoes which mistake.

There are three, and they are not interchangeable:

| Tool | Undoes | Touches history? | Safe on a shared branch? |
|---|---|---|---|
| `git restore` | uncommitted changes in your files | no | yes |
| `git reset` | commits, by moving the branch pointer | rewrites | **no** |
| `git revert` | a commit, by adding an opposite commit | adds to it | yes |

`revert` is the one you use on anything other people have pulled, because it *adds*
history instead of rewriting it. That is the entire distinction, and it matters.

## Steps

Break things on purpose, then fix each one. Do all four in your `git-practice` repo.

### 1. Undo an uncommitted mess

Edit a file badly and do not commit. Then:

```bash
git restore <file>
```

The file is back. Note what this destroyed: your uncommitted work, unrecoverably.
This is the one command in the ladder that can actually lose something.

### 2. Unstage something you added too early

```bash
git add .                    # oops, staged everything
git restore --staged <file>  # take it back out of the cart
```

The file stays modified; it is just no longer in the next snapshot.

### 3. Undo a bad commit that only you have

Commit something wrong, then:

```bash
git reset --soft HEAD~1      # commit undone, changes still staged
```

Compare with `git reset --hard HEAD~1`, which also throws away the changes. Try both
on throwaway commits and be sure you can state the difference.

### 4. Undo a commit that has been pushed

Make a commit, push it, then:

```bash
git revert <sha>
```

Git creates a **new** commit that undoes the old one. Both are in the log — you can
see the mistake and the correction. That is a feature: it is honest, and it does not
break anyone who already pulled.

### 5. Recover a deleted file

Delete a committed file, commit the deletion, then bring it back:

```bash
git restore --source=<sha-before-deletion> <file>
```

## Done when

- [ ] At least one **revert commit** exists in your history (`Revert "..."`)
- [ ] You have used `git restore` on a file and on `--staged`
- [ ] You have used `git reset` and can explain `--soft` vs `--hard`
- [ ] You recovered a deleted file from history
- [ ] Your submission answers: *why is `revert` safe on a shared branch when `reset` is not?*

## Check yourself

```bash
python check.py 11 --repo .
```

Only the revert leaves a trace the script can see. `restore` and `reset` are
self-reported — which is exactly why the written answer carries the marks here.

## Common mistakes

- **`git reset --hard` on a branch others have pulled.** The commits vanish for you and stay for them; the next merge is chaos. This is the mistake the table above exists to prevent.
- **Assuming `restore` and `reset` are the same command with different names.** One works on files, the other on commits.
- **Force-pushing to fix the result.** Never on a shared branch.
