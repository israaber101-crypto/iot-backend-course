# Student guide

## Getting started

### 1. Fork the repository

Go to the course repo on GitHub and click **Fork** (top right).
This creates a personal copy under your account: `github.com/YOUR_USERNAME/iot-backend-course`.

### 2. Clone your fork

```bash
git clone https://github.com/YOUR_USERNAME/iot-backend-course.git
cd iot-backend-course
```

### 3. Set up the upstream remote

```bash
git remote add upstream https://github.com/ORG/iot-backend-course.git
git remote -v
# origin   https://github.com/YOUR_USERNAME/iot-backend-course.git (your fork)
# upstream https://github.com/ORG/iot-backend-course.git           (course repo)
```

### 4. Python environment

```bash
python -m venv .venv
source .venv/bin/activate     # Windows: .venv\Scripts\activate
pip install -r shared/requirements.txt
```

---

## Weekly workflow

At the start of each week, sync new materials from upstream:

```bash
git fetch upstream
git merge upstream/main
```

Then create your submission branch:

```bash
git checkout -b student/YOUR_GITHUB_USERNAME/week-01
```

Work inside `weeks/week-01/lab/starter/`. Do not modify files outside that folder.

Commit as you go:

```bash
git add weeks/week-01/lab/starter/
git commit -m "w01: add /status endpoint"
git push origin student/YOUR_GITHUB_USERNAME/week-01
```

---

## Submitting a lab

1. Push your branch to your fork (see above)
2. Go to the **upstream** repo on GitHub
3. Click **New Pull Request** → compare across forks
4. Base: `upstream/main` ← Head: `YOUR_USERNAME/student/YOUR_USERNAME/week-01`
5. Title: `[W01] Firstname Lastname — Lab submission`
6. Fill in the PR template and submit

The auto-test workflow will run immediately and post results as a PR comment.

---

## PR rules

- One PR per week per student
- Only modify files inside `weeks/week-XX/lab/starter/`
- Do not commit `.env` files or secrets
- Do not modify `tests/`, `assignment/`, or `slides/`

---

## Keeping your fork up to date

```bash
git fetch upstream
git checkout main
git merge upstream/main
git push origin main
```

---

## Assignment submission

Assignments are separate from lab PRs. Each week's `assignment/ASSIGNMENT.md` describes the format.
Submit via the method described there (typically a PR or a separate form link).
