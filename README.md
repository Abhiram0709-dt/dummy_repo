# Order Management Backend

A compact, layered example application used to exercise commit-classification
and code-knowledge-graph tooling.

## Architecture

The backend is split into three layers, wired so that calls flow strictly
downward:

```
API routes  ->  services  ->  data-access
(app/api)       (app/services)  (app/data)
```

- **Data-access layer** (`app/data/store.py`) — in-memory functions that
  simulate database reads/writes against module-level dictionaries.
- **Service layer** (`app/services/`) — business logic. `pricing_service`,
  `order_service`, and `user_service` call into the data-access layer.
- **API route layer** (`app/api/routes.py`) — validates external input and
  delegates to the service layer.

`store.get_product` and `store.get_user` are hub functions: each is called by
more than one service, and each is reachable from more than one route.

## Frontend

`frontend/apiClient.ts` is a minimal TypeScript client that calls the order
routes and formats responses for display.

## Tests

`tests/` contains pytest suites. Coverage is intentionally partial.

```
python -m pytest -q
```
