# Assignment 5 — Explore HTTP

**Difficulty:** ⭐⭐ **Where:** `iot-gateway/docs/http-notes.md`

## The idea

HTTP is a **protocol**, not a way of writing URLs. It has verbs, status codes, and
headers, and your API is already speaking all of it — including parts you never wrote.

This assignment is investigative. Keep your server running and interrogate it.

## Steps

Use `curl -i` (the `-i` prints response headers, which is where the interesting part
is) or the Swagger UI at `/docs`.

### 1. Ask for something that is not there

```bash
curl -i http://127.0.0.1:8000/unknown
```

You get **404**. You never wrote that. Where did it come from, and what does the body
say?

### 2. Use the wrong verb

```bash
curl -i -X POST http://127.0.0.1:8000/
```

You get **405 Method Not Allowed**. Now read the response headers closely — there is
an `Allow` header.

> What does `Allow` list, and how did FastAPI know what to put in it?

This is the difference between 404 and 405 in one experiment: *the path does not
exist* versus *the path exists but not for that verb*.

### 3. Watch a successful request properly

```bash
curl -i http://127.0.0.1:8000/
```

Identify in the output: the status line, `content-type`, and the body. Why is
`content-type` `application/json` when you returned a Python dict?

### 4. The documentation you did not write

Open `http://127.0.0.1:8000/docs`, then `http://127.0.0.1:8000/openapi.json`.

The second one is the source of the first: a machine-readable description of your API,
generated from your function names, type annotations, and decorators.

> This is why the type annotations in assignment 4 were not decoration.

Try an endpoint using the **Try it out** button. Notice it is issuing real requests.

### 5. Predict, then check

Before running each, write down what status code you expect:

| Request | Your prediction | Actual |
|---|---|---|
| `GET /health` | | |
| `GET /Health` | | |
| `DELETE /` | | |
| `GET /docs` | | |

The third row is the interesting one. URLs are case-sensitive; the surprise is worth
having now rather than at 2am.

## Deliverable

`docs/http-notes.md` containing:

- The prediction table, completed, with a sentence on any prediction you got wrong
- What `Allow` contained and how FastAPI knew
- Why `content-type` is `application/json`
- In your own words: the difference between 404 and 405, and why it matters to whoever is calling your API

## Done when

- [ ] `docs/http-notes.md` is committed
- [ ] You have triggered 404, 405 and 200 yourself and seen the headers
- [ ] You have opened `/openapi.json` and can say what it is for
- [ ] You can explain 404 vs 405 without looking it up

## Check yourself

```bash
python check_gateway.py --repo . 5
```

## Common mistakes

- **`curl` without `-i`.** You see the body and miss the status code and headers, which is where the answers are.
- **Reading about status codes instead of causing them.** Cause them.
- **Assuming `/docs` is something you enabled.** You did not — and in a real deployment you would think hard about whether it should be public.
