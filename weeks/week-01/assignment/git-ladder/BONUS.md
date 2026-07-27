# Bonus challenges

**Up to +10 points.** Optional. Take these if the twelve came easily.

Each one is a real situation you will meet. None of them are in the lecture — the
point is that you can now work out an unfamiliar Git problem from the mental model
instead of a cheat sheet.

Answer in `BONUS.md` inside your `git-practice` repo: for each challenge you attempt,
show the command you used and one sentence on **why it worked**. The sentence matters
more than the command.

---

### 1. Bring back a deleted file (+2)

Delete a tracked file and commit that deletion. Now restore it — with its history
intact, not by retyping it.

> Which of the four places does the file still exist in?

### 2. Find the commit that introduced a bug (+2)

Write a small script that works. Commit. Break it in a later commit, then add three
more commits on top. Now find the exact commit that broke it.

Do it by hand with `git log` and `git show` first. Then read about `git bisect` and
explain in one sentence what it automates.

### 3. Compare two points in time (+1)

Show exactly what changed between your first and your latest commit — the whole
repository, not one file.

> `git diff <a> <b>` — and what does it show if you swap the two arguments?

### 4. Rename a branch (+1)

You named a branch `featur/typo`. Rename it locally **and** on GitHub, where it is
already pushed.

> The remote has no rename operation. What two operations does it actually take?

### 5. Delete a branch in both places (+1)

Remove a merged branch from your laptop and from GitHub.

> Why does `git branch -d` sometimes refuse, and what is it protecting you from?

### 6. Make `.gitignore` earn its place (+1)

Create a file, commit it, and *then* add it to `.gitignore`. Notice it stays tracked.
Fix that so Git forgets the file but your laptop keeps it.

> This is the single most useful `.gitignore` fact, and it surprises everyone.

### 7. Read the graph (+1)

Run:

```bash
git log --graph --oneline --all
```

Screenshot it and annotate: where did each branch start, and where did it rejoin?

### 8. Tag a release (+1)

Tag your finished work as `v1.0` and push the tag.

> A tag and a branch both point at a commit. What is the difference in intent?

---

## A note on how these are marked

Copying a command from Stack Overflow that produces the right output earns nothing.
The explanation is the deliverable. "It worked" is not an explanation; "the commit was
still reachable, so restoring it only needed a path back to it" is.
