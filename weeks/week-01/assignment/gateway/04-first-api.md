# Assignment 4 — Your first API

**Difficulty:** ⭐⭐ **Where:** `iot-gateway/app/main.py`

## The idea

Yesterday you hand-built a server that could barely say hello. Today a Python function
becomes an HTTP endpoint in one line.

Everything you did by hand in assignment 3 — accepting connections, reading bytes,
framing messages, forming a reply the other side understands — still happens. FastAPI
does it for you.

## Steps

1. Write `app/main.py`:

   ```python
   from fastapi import FastAPI

   app = FastAPI(title="IoT Gateway", version="0.1.0")


   @app.get("/")
   def root() -> dict[str, str]:
       return {"status": "ok"}
   ```

2. Run it:

   ```bash
   uvicorn app.main:app --reload
   ```

   Read that argument: `app.main` is the module, `app` after the colon is the object
   inside it. This trips up everyone once.

3. Visit `http://127.0.0.1:8000`. You returned a Python dict; you received JSON.
   Nobody converted it by hand.

4. Add a health endpoint — **stubbed on purpose**:

   ```python
   @app.get("/health")
   def health() -> dict[str, str]:
       return {
           "cpu": "unknown",
           "ram": "unknown",
           "service": "running",
       }
   ```

   Real monitoring comes in assignment 8. Right now the shape of the response matters
   more than its content: anything calling your gateway can already be written against
   it.

5. Commit. `w01: add root and health endpoints`.

## Reflection

You wrote no code to open a socket, no code to parse a request, no code to build a
response. Look back at `echo_server.py` and be specific about what is now handled for
you.

## Done when

- [ ] `uvicorn app.main:app --reload` starts with no errors
- [ ] `GET /` returns `{"status": "ok"}`
- [ ] `GET /health` returns the three stub fields
- [ ] Both functions have type annotations
- [ ] Committed

## Check yourself

```bash
python check_gateway.py --repo . 4
```

The checker starts your app itself, so if it reports that the app will not boot, fix
that before anything else.

## Common mistakes

- **`uvicorn main:app`** when the file is `app/main.py`. The module path is `app.main`.
- **Calling the file `fastapi.py`.** Python then imports *your* file instead of the library, and the error message will not tell you that.
- **Returning a JSON string yourself.** Return the dict; converting it is FastAPI's job. `return '{"status": "ok"}'` sends a *string that looks like* JSON, which is not the same thing.
- **Forgetting `--reload`** and wondering why edits change nothing.
