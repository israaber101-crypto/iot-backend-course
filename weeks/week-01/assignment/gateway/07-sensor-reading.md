# Assignment 7 — Receive a sensor reading

**Difficulty:** ⭐⭐⭐ **Where:** `iot-gateway/app/main.py`

## The idea

Your gateway finally does its job: a sensor sends data and the gateway accepts it.

This is also where you meet **Pydantic**. In assignment 4, "FastAPI turns JSON into
Python" was magic. It is not — it is a Pydantic model, and once you write one you own
the rules about what your API will and will not accept.

## Steps

1. Describe the data you expect, as a class:

   ```python
   from pydantic import BaseModel


   class SensorReading(BaseModel):
       device_id: str
       temperature: float
   ```

   That is a *contract*. Anything that does not fit is rejected before your function
   runs.

2. Use it as a parameter:

   ```python
   @app.post("/sensor-reading", status_code=201)
   def receive_reading(reading: SensorReading) -> dict[str, str]:
       print(f"received {reading.temperature}°C from {reading.device_id}")
       return {"message": "reading received"}
   ```

   FastAPI sees the annotation and knows the JSON body should become a
   `SensorReading`. That annotation is the entire wiring.

   No database this week. Print it and return a confirmation.

3. Send it a reading:

   ```bash
   curl -i -X POST http://127.0.0.1:8000/sensor-reading \
        -H "Content-Type: application/json" \
        -d '{"device_id": "ESP32-01", "temperature": 27.4}'
   ```

4. **Now attack your own endpoint.** Send each of these and record the status code:

   ```bash
   # a temperature that is not a number
   -d '{"device_id": "ESP32-01", "temperature": "very hot"}'

   # a missing field
   -d '{"device_id": "ESP32-01"}'

   # an extra field nobody asked for
   -d '{"device_id": "ESP32-01", "temperature": 27.4, "hacker": true}'

   # not JSON at all
   -d 'hello'
   ```

   You should get **422 Unprocessable Entity** for the bad ones, with a body naming
   exactly which field was wrong. You wrote none of that.

5. Look at `/docs` again. Your model is documented, with field types, automatically.

6. Commit.

## Reflection — add to `docs/api-design.md`

- What happened to the extra field, and is that the behaviour you want from a gateway
  that untrusted devices talk to?
- Why is 422 more useful to the sensor's author than a generic 400?
- Your design in assignment 6 chose a status code for creation. Does your
  implementation return it? If not, fix one of the two.

## Done when

- [ ] `POST /sensor-reading` accepts a valid reading and returns a confirmation
- [ ] It returns **201**, not 200 — and you can say why
- [ ] Invalid payloads are rejected with **422** and you did not write that code
- [ ] The endpoint uses a Pydantic model, not a raw `dict`
- [ ] Committed

## Check yourself

```bash
python check_gateway.py --repo . 7
```

## Common mistakes

- **Taking a `dict` instead of a model.** It works, and you lose validation, documentation, and editor support in one stroke — the three things you came for.
- **Forgetting `status_code=201`.** FastAPI defaults to 200; creation deserves better.
- **Missing `Content-Type: application/json`** in curl, then blaming the code.
- **"Fixing" the 422** by catching the error and returning 200. You have just made your API lie to sensors.
