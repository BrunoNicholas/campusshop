# DEF-08 A shipped order can be cancelled

| | |
| --- | --- |
| Title | Cancel is allowed from SHIPPED |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | Medium |
| Priority | Medium |
| Test | `test_state_invalid_shipped_to_cancelled` |

## Steps

1. Create an order, pay it, and ship it.
2. `POST /orders/{id}/cancel` as the owner.

## Expected

Rule R5 allows cancellation only from CREATED and PAID. A SHIPPED order should get 409. I checked DELIVERED, and that cancel does return 409.

## Actual

HTTP 200 and status CANCELLED. The allowed set in `cancel` is CREATED, PAID, and SHIPPED. There is still no refund (DEF-09), so a shipped paid order can be marked cancelled without returning the money.

## Ratings

The parcel can be in transit while the order says cancelled. Medium severity, medium priority. I would fix it with the refund, because the two bugs meet on this path.
