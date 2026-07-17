# Git repository setup guide (for teachers)

## First-time setup on GitHub

1. Create the repository on GitHub:
   - Name: `iot-backend-course`
   - Visibility: Public (students can fork) or Private (invite students)
   - Initialize with a README: No (we have our own)

2. Clone locally and push:

```bash
git clone https://github.com/ORG/iot-backend-course.git
cd iot-backend-course
# copy all files from this scaffold into the folder
git add .
git commit -m "chore: initial course scaffold"
git push origin main
```

3. Create the `solutions` branch:

```bash
git checkout -b solutions
git push origin solutions
```

4. Configure branch protection on GitHub (Settings → Branches):

**For `main`:**
- Require a pull request before merging: ✓
- Required approvals: 1
- Require status checks to pass: ✓ (select the `Auto-test` workflow)
- Restrict who can push: teachers only

**For `solutions`:**
- Restrict who can push: teachers only
- Do not require PRs (teachers commit directly)

5. Set up GitHub Actions:
   - The workflow file is already in `.github/workflows/autotest.yml`
   - It triggers automatically on every PR that touches `weeks/*/lab/starter/**`

---

## Weekly release commands

```bash
# At the start of prep
git checkout main && git pull
git checkout -b prep/week-03

# During the week — both teachers commit here
git add weeks/week-03/
git commit -m "w03: add slides and lab starter"
git push origin prep/week-03

# Release to students (Day 7)
git checkout main
git merge prep/week-03 --no-ff -m "release: week 03"
git push origin main
git tag week-03-release && git push origin week-03-release
git branch -d prep/week-03
git push origin --delete prep/week-03

# Push solution code (solutions branch only)
git checkout solutions
git add weeks/week-03/lab/solution/
git commit -m "w03: add solution code"
git push origin solutions
```
