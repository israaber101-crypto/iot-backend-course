# Assignment 6 — Design the sensor API

**Difficulty:** ⭐⭐⭐ **Where:** `iot-gateway/docs/api-design.md`

## The idea

**No code in this assignment.** You design first, then implement in assignment 7.

REST is not a library. It is a set of agreements about what the HTTP verbs mean, and
the agreements exist so that anyone can guess how your API works without reading it.

An API that ignores them still runs. It is just permanently confusing.

## Scenario

A temperature sensor in a greenhouse sends readings to your gateway:

```json
{
  "device_id": "ESP32-01",
  "temperature": 27.4,
  "humidity": 61.2,
  "timestamp": "2026-07-27T14:32:10Z"
}
```

Over the coming weeks the gateway must let people: send a new reading, list past
readings, look at one specific reading, correct a wrong one, and delete one.

## Your task

Design the endpoints. For each operation, decide the **verb** and the **path**, and
justify both.

| Operation | Verb | Path | Success status | Why |
|---|---|---|---|---|
| Send a new reading | | | | |
| List all readings | | | | |
| Get one reading | | | | |
| Correct a reading | | | | |
| Delete a reading | | | | |

Then answer, in your own words:

1. **Should `GET` ever create data?** No — but say *why* not. What breaks if it does?
   (Think about what a browser, a search engine crawler, or a retry after a timeout
   will do to your endpoint.)
2. **Should `POST` retrieve data?** It technically can. What do you lose by doing it?
3. Two of your paths are probably nouns and one is probably a verb. Find any verb in
   your paths and rewrite it as a noun. Why is `POST /sensor-readings` better than
   `POST /create-reading`?
4. Which status code should a **successful creation** return, and why is it not 200?
5. A sensor sends `"temperature": "very hot"`. What should happen, and with what status
   code? Which *class* of code — 4xx or 5xx — and what is the distinction?

## Deliverable

`docs/api-design.md` with the completed table and the five answers.

You will implement one row of this table in assignment 7, and you will be grateful you
already decided.

## Done when

- [ ] The table is complete: verb, path, status code, and justification for each row
- [ ] All five questions answered in your own words
- [ ] Your paths are consistent — plural or singular, but not both
- [ ] Committed

## Check yourself

```bash
python check_gateway.py --repo . 6
```

The checker can only confirm the document exists and covers the required points. Its
quality is judged by a human — this is a design document, and design is the part that
cannot be automated.

## Common mistakes

- **Designing `/getReading`, `/createReading`, `/deleteReading`.** That is not REST, it is function calls over HTTP. The verb is already in the request.
- **Returning 200 for everything.** Status codes are how a caller knows what happened without parsing your body.
- **Mixing `/sensor-reading` and `/sensor-readings`.** Pick one. Inconsistency costs more than either choice.
- **Copying a REST tutorial.** The justification column is the assignment; the table without it is worth nothing.
