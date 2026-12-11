# DEF-05 Quantity 50 is rejected

| | |
| --- | --- |
| Title | The maximum line quantity 50 is treated as invalid |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | Low |
| Priority | High |
| Test | `test_bva_quantity_50_is_accepted` |

## Steps

1. `POST /orders` as GUEST with one line, SKU NOTEBOOK, quantity 50.
2. Read the status code.

## Expected

Rule R1 includes 50. The order is created (201). Quantity 49 is accepted and quantity 51 is rejected, which I checked.

## Actual

HTTP 400, "quantity must be between 1 and 50". The check is `1 <= qty < 50`.

## Ratings

Low severity: only the single value 50 is wrong, and 51 is already rejected. High priority: it is the published maximum, and the fix is the comparison. Same pattern as DEF-04, a small boundary with a clear rule.
