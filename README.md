# Event-driven automation | Independent demo

Synthetic event validation and duplicate suppression inspired by an independent trading integration project. No proprietary strategy, account data, broker connection or live orders.

Run `python demo.py` (Python 3, standard library only).

Demonstrates validation, idempotency and simulated execution records, not profitability or production readiness.

## Local HTTP API
Run `python3 api.py`, then POST JSON such as `{"id":"demo-1","action":"START"}` to `http://127.0.0.1:8080/events`. SQLite enforces durable duplicate rejection. Run `python3 -m unittest -v` for tests. Local-only, unauthenticated simulation. [Architecture](architecture.md).
