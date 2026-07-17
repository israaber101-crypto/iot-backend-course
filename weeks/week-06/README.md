# Week 6 — Authentication, security & IoT tokens

## Learning objectives

- Implement API key authentication for device clients
- Issue and validate JWT tokens for human user sessions
- Protect FastAPI endpoints using dependency injection
- Apply rate limiting to prevent sensor data floods

## Lab goal

Secure the entire project:
- IoT devices authenticate with a pre-shared API key stored in the database
- Human users (admin) authenticate with username/password and receive a JWT
- All sensor ingestion endpoints are rate-limited to 100 requests/minute per device

## Security rules for this lab

- Never hardcode secrets in Python files
- All secrets go in `.env` (which is in `.gitignore`)
- Rotate API keys by updating the database, not the code
- Test that unauthenticated requests get `401 Unauthorized`

## Key concepts

- API key auth: simple, stateless, ideal for embedded devices with limited memory
- JWT: self-contained token, ideal for short-lived human sessions
- `Depends()` in FastAPI — the clean way to inject auth logic into routes
- `slowapi` rate limiter wraps your route with minimal code change
