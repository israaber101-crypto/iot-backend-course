# Assignment 8 — Make `/health` real

**Difficulty:** ⭐⭐⭐⭐ **Where:** `iot-gateway/app/main.py`

## The idea

In assignment 4 you stubbed `/health` with `"cpu": "unknown"`. Anything calling your
gateway could already be built against that shape — which was the point.

Now you make it true, without changing the contract. This is the most common kind of
work in backend engineering: the interface was agreed first, the implementation
arrives later.

An IoT dashboard will poll this endpoint to decide whether the gateway is healthy, so
the numbers have to be real and the types have to be reliable.

## Steps

1. Install the tool and re-pin your dependencies:

   ```bash
   pip install psutil
   pip freeze > requirements.txt
   ```

   Every new dependency updates `requirements.txt`. Every time.

2. Describe the response as a model, exactly as you described the request in
   assignment 7:

   ```python
   class HealthStatus(BaseModel):
       cpu_percent: float
       ram_used_mb: int
       ram_total_mb: int
       uptime_seconds: int
       python_version: str
   ```

3. Declare it as the response model:

   ```python
   @app.get("/health", response_model=HealthStatus)
   def health() -> HealthStatus:
       ...
   ```

   Now the model works in the other direction: it is a promise about what you send.
   If your function returns something that does not fit, that is your bug and FastAPI
   will surface it rather than shipping a malformed response.

4. Fill in the values:

   - `cpu_percent` — `psutil.cpu_percent()`
   - `ram_used_mb`, `ram_total_mb` — from `psutil.virtual_memory()`, converted from
     bytes to megabytes as **integers**
   - `uptime_seconds` — seconds since **your process started**, not since the machine
     booted. Record a start time at import and subtract.
   - `python_version` — `platform.python_version()`

5. Check `/docs`. The response schema is now documented with types, because you
   declared it.

6. Commit: `w01: report real system health`.

## Watch out

`psutil.cpu_percent()` with no arguments returns the load since the *last* call — so
the first call often returns `0.0`. Read its docstring and decide how you want to
handle that. Whatever you choose, say why in a comment.

This is a real measurement problem, not a trick. The honest answers are all defensible;
not noticing is what costs marks.

## Done when

- [ ] `GET /health` returns all five fields with real values
- [ ] The response is declared with `response_model=`
- [ ] `ram_used_mb` and `ram_total_mb` are integers in megabytes, not raw bytes
- [ ] `uptime_seconds` measures your process, not the host
- [ ] `psutil` is in `requirements.txt`
- [ ] The first-call CPU behaviour is handled and commented
- [ ] Committed

## Check yourself

```bash
python check_gateway.py --repo . 8
```

## Common mistakes

- **Reporting bytes as megabytes.** 16 GB of RAM reported as `17179869184` is not a unit anyone reading a dashboard wants.
- **Host uptime instead of process uptime.** The endpoint is about *your service*. A gateway that has crashed and restarted five times still sits on a machine with days of uptime.
- **Dropping the stub fields silently.** You changed the contract. If `service: running` was useful, keep it in the model; if it was not, say so in your commit message.
- **Installing psutil and not re-freezing.** Your project now fails on a clean machine — which assignment 10 will catch.
