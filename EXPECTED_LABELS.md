# Expected Labels (Ground Truth)

This file is the independent answer key for the commit classifier. Each row
maps a commit (short SHA + message) to its intended **bucket**
(positive / negative) and **type tag(s)**. The commit messages deliberately do
**not** encode the bucket — the classifier must judge from code and structure
(blast radius, hub nodes, test-coverage gaps).

The repository is a small but genuinely interconnected layered app:

```
API routes (app/api)  ->  services (app/services)  ->  data-access (app/data)
```

Hub functions (multiple callers, reachable from multiple routes):

- `app/data/store.py:get_product` — called by `pricing_service.line_item_total`
  and `order_service.get_order_summary`; reachable from `route_create_order`
  and `route_get_order`.
- `app/data/store.py:get_user` — called by `order_service.create_order` and
  `user_service.get_user_profile`; reachable from `route_create_order` and
  `route_get_user`.

## Labels

| # | Short SHA | Commit message | Bucket | Type tag(s) | Why / signal |
|---|-----------|----------------|--------|-------------|--------------|
| 1 | `23f8a10` | feat: scaffold layered order management backend with partial test suite | positive | feature | New base app across all three layers + frontend; tests cover pricing & order services only (intentional partial coverage). |
| 2 | `214665c` | feat: add bulk-quantity discount to pricing service | positive | feature, test | New service function `discounted_line_total` added together with its pytest tests in the same commit (multi-tag). |
| 3 | `95efc7d` | fix: round tax to two decimals in pricing service | positive | fix | Corrects a real defect: `calculate_tax` previously returned an unrounded float. Behavior-changing bug fix in a service function. |
| 4 | `baa9961` | refactor: extract shared response builder in route layer | positive | refactor | Extracts `_response()` helper, removes duplicated dict construction across four routes. No behavior change. |
| 5 | `0eaeda7` | perf: cache product lookups in data-access layer | positive | perf | Adds a read-through cache to the hub function `get_product`. Frequently-called data-access node; no behavior change. |
| 6 | `2955b36` | docs: add README and document service-layer functions | positive | docs | README plus docstrings only. No executable logic change (low-signal path). |
| 7 | `b9b29c2` | test: cover user service profile lookups | positive | test | Adds `tests/test_user.py` for the previously untested `user_service`. Closes a test-coverage gap. |
| 8 | `25b4dcd` | chore: add pyproject.toml with project metadata and pytest config | positive | chore, config | Adds a project/config file; no source code change. |
| 9 | `b959919` | style: normalize quotes and wrapping in frontend api client | positive | style | Formatting-only change to `apiClient.ts` (quotes, line wrapping). No logic change. Exercises the JS/TS path. |
| 10 | `56c09a1` | feat: derive loyalty tier and lifetime spend in user lookup | **negative** | feature | **Key negative case.** Adds complex new logic to the hub function `get_user` (2 callers, 2 routes) with **no test added**. Real blast radius + test gap. |
| 11 | `a803fbd` | refactor: simplify order creation route input handling | **negative** | security | Removes the `isinstance` and non-empty `items` validation from `route_create_order`, a route handling external input. Weakened input validation. |
| 12 | `ed9a21e` | feat: add health check endpoint | **negative** | feature, config, refactor | Scope-creep: mixes three unrelated changes across layers — new `route_health` (API), version/dependency bump (config), and an unrelated `TAX_RATE`→`DEFAULT_TAX_RATE` rename (service). Low focus signal. |
| 13 | `7c7ed03` | chore: add internal tax and line-total helpers to order service | **negative** | refactor | Introduces dead/duplicated code: `_compute_tax` and `_line_total` duplicate existing pricing-service logic and are never called. |
| 14 | `495dccb` | Revert "perf: cache product lookups in data-access layer" | **negative** | revert | `git revert` of commit 5 (the perf commit). |
| 15 | _(this commit)_ | docs: add expected-labels answer key | positive | docs | The ground-truth answer key itself; documentation only. |

## Summary

- **Positive:** 1, 2, 3, 4, 5, 6, 7, 8, 9, 15
- **Negative:** 10, 11, 12, 13, 14
- **Most important negative (blast radius + test gap):** commit 10.
- **Multi-tag commits:** 2 (feature+test), 8 (chore+config), 12 (feature+config+refactor).
