# Assignment 12 — Mini team project

**Difficulty:** ⭐⭐⭐⭐⭐ **Points:** 15 **Where:** a team repository

## The idea

Everything so far, at once, with four people — the way software is actually built.
Nothing new is introduced here. If assignments 1–11 landed, this is just Tuesday.

## Setup — teams of four

One member creates a public repo named `git-team-<something>` and adds the other three
as collaborators (Settings → Collaborators → Add people). Everyone clones it.

Agree on what you are building before writing anything. A small device-registry CLI is
plenty — this is a Git assignment, not a software engineering marathon.

Seed `main` with a skeleton and a README listing who owns what.

## Roles

| Developer | Owns | Works in |
|---|---|---|
| A | Authentication | `auth.py` |
| B | Database / storage | `storage.py` |
| C | Documentation | `README.md`, `docs/` |
| D | Tests | `tests/` |

Separate files by design — so that conflicts happen only where they are meaningful.

## The workflow, for every single feature

```
branch  →  commit  →  push  →  Pull Request  →  review  →  merge
```

No exceptions, including for one-line changes.

1. `git switch main && git pull` — always start from current `main`
2. `git switch -c feature/<short-name>`
3. Work. Commit in small steps with `w01: ` messages.
4. `git push -u origin feature/<short-name>`
5. Open a PR **inside your team repo**
6. **A different team member reviews it.** At least one comment that is not "lgtm" —
   a question, a suggestion, something noticed.
7. The author addresses the feedback with a new commit.
8. Merge the PR on GitHub. Delete the branch.

Rotate reviewers so everyone reviews at least twice.

## Requirements

- **At least 4 feature branches**, one per member, each merged through its own PR
- **Every PR reviewed by someone else** before merging — nobody merges their own unreviewed work
- At least one PR where **review feedback led to a change**
- At least one **real merge conflict**, resolved together, described in your submission
- `main` is working at the end — anyone can clone it and run it

## Done when

- [ ] The repo shows 4+ merged PRs, each with review conversation
- [ ] Commit history is readable and follows the message convention
- [ ] No secrets, no virtualenv, no conflict markers committed
- [ ] Your submission names the conflict you hit and how you decided the resolution

## Check yourself

```bash
python check.py --repo /path/to/team-repo
```

Assignment 12 itself is marked `~` — it is graded from the team repo's PR history,
which local history cannot show. But run the full check anyway: assignments 3, 6, 8
and 9 all apply to a healthy team repo, and the hygiene warnings are worth seeing
before your teacher does.

## Common mistakes

- **Pushing straight to `main` "just this once".** It defeats the entire exercise and it is visible in the history.
- **Rubber-stamp reviews.** A review with no observation is not a review; the marks are for the conversation.
- **One person doing everything.** The commit history names who did what, so this is not hideable.
- **Leaving the conflict to the last hour.** Merge often; a week of divergence is a bad first conflict.
