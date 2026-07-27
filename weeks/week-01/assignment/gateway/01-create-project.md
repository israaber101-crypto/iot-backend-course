# Assignment 1 — Create your backend project

**Difficulty:** ⭐ **Where:** your new `iot-gateway` repository

## The idea

Professional projects start with a **reproducible environment**. Before a single line
of logic exists, someone else must be able to clone your repository and get it running.

Everything in this assignment is what you do on day one of any Python project, for the
rest of your career.

## Steps

1. Create and enter the project:

   ```bash
   mkdir iot-gateway && cd iot-gateway
   git init
   ```

2. Create the virtual environment, and understand what you just made:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   ```

   Your prompt changes. That prefix is the only visible sign that `python` now means
   *this project's* Python and not the system one.

3. **Before installing anything**, write `.gitignore`:

   ```
   .venv/
   __pycache__/
   *.pyc
   .env
   ```

   Do this first and you will never have to undo it. A committed virtualenv is
   hundreds of megabytes of files that belong to your laptop, not your project.

4. Install the server:

   ```bash
   pip install fastapi uvicorn httpx
   ```

   `httpx` is not needed to run your app — it is what the self-check script uses to
   call your endpoints. Installing it now saves a confusing message later.

5. Record what you installed:

   ```bash
   pip freeze > requirements.txt
   ```

   Open the file. You asked for two packages and got a dozen — those are the
   dependencies of your dependencies. This file is what makes your project
   reproducible by someone who is not you.

6. Create the structure:

   ```
   iot-gateway/
   ├── README.md          # what this is, how to run it
   ├── requirements.txt
   ├── .gitignore
   └── app/
       └── main.py        # empty for now
   ```

7. Commit as you go — not once at the end:

   ```
   w01: initialize project
   w01: add gitignore and project structure
   w01: install FastAPI and pin dependencies
   ```

## Done when

- [ ] `git log --oneline` shows at least three meaningful commits
- [ ] `.venv/` exists on disk and appears **nowhere** in `git status`
- [ ] `requirements.txt` is committed and lists `fastapi` and `uvicorn`
- [ ] `README.md` says what the project is in at least two sentences

## Check yourself

```bash
python check_gateway.py --repo . 1
```

## Common mistakes

- **Creating the venv before `.gitignore`.** Then `git add .` swallows it, and removing it from history afterwards is genuinely annoying.
- **`pip freeze` before installing.** An empty `requirements.txt` proves nothing.
- **Installing without activating.** The packages land in your system Python; `pip freeze` then shows everything you have ever installed, on every project.
- **One commit called "setup".** You just learned better than that.
