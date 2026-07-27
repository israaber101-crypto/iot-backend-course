# Assignment 2 — Know your environment

**Difficulty:** ⭐ **Where:** `iot-gateway/docs/environment.md`

## The idea

Most environment bugs — "it works on my machine", "module not found", "wrong Python
version" — are not hard problems. They are people not knowing **which** Python they
are running.

This assignment produces no code. You investigate your own machine and write down what
you find.

## Steps

Answer each question by running a command, then explain the answer in your own words.

### 1. Which Python am I running?

```bash
python --version
python3 --version
```

Are they the same? If not, why not?

### 2. Where is that Python, physically?

```bash
which python          # macOS / Linux
where python          # Windows cmd
Get-Command python    # Windows PowerShell
```

Run it **with your venv activated**, then again after `deactivate`. The path changes.
That difference is the entire mechanism of virtual environments — there is no magic
beyond it.

### 3. What is installed here?

```bash
pip list
```

Compare with `pip list` outside the venv. Different worlds.

### 4. Where does pip install to?

```bash
pip --version
```

It prints the path it manages. Confirm it is inside `.venv/`.

### 5. What is actually in `.venv/`?

Look inside. Find the `python` binary and the `site-packages` folder. Nothing in there
is mysterious — it is a folder with a Python and some libraries.

## Deliverable

Write `docs/environment.md` in your repository. For each of the five questions: the
command, the output, and **one sentence in your own words** explaining what it tells
you.

Pasted terminal output with no explanation earns nothing. The explanation is the
assignment.

Finish with a short answer to this:

> A classmate says "I installed FastAPI but Python says it is not installed."
> Based on what you now know, what are the two most likely causes?

## Done when

- [ ] `docs/environment.md` exists and is committed
- [ ] All five questions answered with command, output, and explanation
- [ ] The troubleshooting question is answered
- [ ] You can explain the activated-vs-deactivated path difference out loud

## Check yourself

```bash
python check_gateway.py --repo . 2
```

## Common mistakes

- **Copying commands from a classmate on a different OS.** `which` does not exist on Windows; `Get-Command` does not exist on Linux. Use the one for your machine and say which it was.
- **Pasting output without reading it.** The output is evidence, not the answer.
- **Running everything with the venv deactivated** and concluding virtual environments do nothing.
