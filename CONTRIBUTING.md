# Contributing guide — students

## Workflow

```
upstream (course repo) ──fork──► your GitHub ──clone──► local machine
                                                              │
                                              work on branch  │
                                    student/<username>/week-XX│
                                                              │
                                              push ──────────►│
                                              open PR to main ►│ auto-tests run
```

## Branch naming

Always use: `student/<your-github-username>/week-XX`

Example: `student/hacen-bensaad/week-03`

## PR checklist

Before opening your PR, make sure:
- [ ] Your code runs without errors locally
- [ ] You only modified files inside `weeks/week-XX/lab/starter/`
- [ ] You did not commit `.env` files or credentials
- [ ] Your PR title follows: `[W0X] Your Name — Assignment title`

## Getting updates from the course repo

```bash
git remote add upstream https://github.com/course-org/iot-backend-course
git fetch upstream
git merge upstream/main
```

## Questions

Open an issue using the **Question** template. Tag it with the week label (e.g. `week-03`).
