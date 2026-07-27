# Assignment 10 — Make it reproducible

**Difficulty:** ⭐⭐ **Where:** your `iot-gateway` repository

## The idea

"It works on my machine" is not a defence. A project is only finished when **someone
else can run it** — a teammate, a grader, a deployment server, or you in six months on
a new laptop.

This assignment is deliberately destructive. You are going to delete your environment
and prove you can get it back from what is committed.

## Steps

1. Add one more dependency, so there is something real to lose:

   ```bash
   pip install requests
   ```

2. Re-pin:

   ```bash
   pip freeze > requirements.txt
   git add requirements.txt && git commit -m "w01: pin dependencies"
   ```

3. **Delete the virtual environment.** Yes, really:

   ```bash
   deactivate
   rm -rf .venv          # Windows: rmdir /s .venv
   ```

   Confirm the damage — `uvicorn app.main:app` should now fail. Everything you
   installed this week is gone.

   Nothing of value was lost, and that is the point: `.venv/` was never part of your
   project. It was a local artifact your project knows how to rebuild.

4. Rebuild from what is committed:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # Windows: .venv\Scripts\activate
   pip install -r requirements.txt
   ```

5. Run the app. It should work exactly as before.

   If it does not, something you installed was never recorded. Find it, fix
   `requirements.txt`, and commit — you just caught a real bug before your grader did.

6. Write the setup instructions into `README.md` — the exact commands, in order, that
   a stranger runs to get from `git clone` to a running server. Test them by reading
   your own README and following it literally.

## The real test

Ask a classmate to clone your repository and follow **only** your README. Do not help
them. Watch where they get stuck.

Every place they hesitate is a gap in your documentation, and you will never see those
gaps yourself, because you already know the answer.

## Done when

- [ ] `.venv/` was actually deleted and rebuilt from `requirements.txt`
- [ ] The app runs after the rebuild
- [ ] `README.md` documents clone → venv → install → run, with Windows and Unix activation
- [ ] Someone else has followed it successfully
- [ ] `.venv/` still appears nowhere in `git status`
- [ ] Committed

## Check yourself

```bash
python check_gateway.py --repo . 10
```

The checker builds a throwaway environment from your `requirements.txt` and imports
your app inside it — the same thing your classmate did, without the social awkwardness.

## Common mistakes

- **Deleting `.venv` while it is still activated.** Deactivate first, or your shell keeps pointing at files that no longer exist.
- **`requirements.txt` written by hand.** It drifts from reality within a day. Generate it.
- **A README that starts at "run uvicorn".** The reader has just cloned an empty-looking folder; start there.
- **Assuming everyone is on your OS.** Give both activation commands — a third of your class is on Windows.
