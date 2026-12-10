# Integration architecture — synthetic reference

```mermaid
flowchart LR
 A[Event producer] --> B[API validation]
 B --> C[Idempotency store]
 C --> D[Simulated adapter]
 D --> E[Audit record]
```
This is an independent reference design, not a production trading system. The original project involved Pine, FastAPI, MT5 and SQLite. No strategy, credentials, broker endpoint or live execution is included.

Failure scenarios: invalid payload, duplicate event, adapter failure, restart, concurrent delivery. Production integration requires durable idempotency, authenticated requests and reconciliation.
