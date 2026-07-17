# Teacher guide

## Roles

| | Teacher A | Teacher B |
|---|---|---|
| Focus | Content lead — slides, specs, rubrics | Practical lead — labs, tests, Docker |
| Branch ownership | `prep/week-XX` slide & assignment files | `prep/week-XX` lab & test files |
| Merge to main | After joint review on Day 6 | After joint review on Day 6 |

---

## Branch workflow

### Preparing a new week

Both teachers work on the same prep branch:

```bash
git checkout main
git pull origin main
git checkout -b prep/week-03
```

Teacher A commits slides and assignment spec:

```bash
git add weeks/week-03/slides/ weeks/week-03/assignment/
git commit -m "w03: add slides and assignment spec"
git push origin prep/week-03
```

Teacher B commits lab starter and tests:

```bash
git add weeks/week-03/lab/starter/ weeks/week-03/tests/
git commit -m "w03: add lab starter and auto-tests"
git push origin prep/week-03
```

### Publishing solution code

Solution code goes to the `solutions` branch only — never to `main`:

```bash
git checkout solutions
git merge prep/week-03   # or cherry-pick only solution commits
# add solution files
git add weeks/week-03/lab/solution/
git commit -m "w03: add solution code"
git push origin solutions
```

### Releasing a week to students

When prep is complete and both teachers have reviewed:

```bash
git checkout main
git merge prep/week-03
git push origin main
git tag week-03-release
git push origin week-03-release
```

Then delete the prep branch:

```bash
git branch -d prep/week-03
git push origin --delete prep/week-03
```

---

## Release checklist (per week)

Run through this on Day 6 of prep before merging to main:

- [ ] Slides reviewed by both teachers
- [ ] Lab starter tested end-to-end on a clean machine
- [ ] Solution code committed to `solutions` branch
- [ ] Auto-tests pass against solution code (`cd weeks/week-XX && pytest tests/`)
- [ ] Assignment spec and rubric finalized
- [ ] Week README updated with learning objectives
- [ ] No secrets or `.env` files in commit
- [ ] `shared/requirements.txt` updated if new packages added
- [ ] docker-compose tested if this week uses Docker

---

## Reviewing student PRs

1. GitHub Actions auto-runs `tests/` against the PR — check the status badge
2. Leave inline code comments on the PR diff
3. Use labels: `needs-revision`, `approved`, `late-submission`
4. Merge with **Squash and merge** to keep main history clean
5. After merge, close the branch on the student's fork (GitHub does this automatically if configured)

---

## Protected branch settings (configure on GitHub)

| Branch | Protection rules |
|---|---|
| `main` | Require PR review (1 teacher), require status checks to pass, no force push |
| `solutions` | Restrict push to teachers only, no force push |

---

## Folder ownership convention

```
slides/      → Teacher A creates, Teacher B reviews
lab/starter/ → Teacher B creates, Teacher A reviews
lab/solution/→ Teacher B creates (solutions branch only)
assignment/  → Teacher A creates, Teacher B adds test spec
tests/       → Teacher B creates, Teacher A reviews rubric alignment
```
