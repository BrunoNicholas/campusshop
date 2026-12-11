# DEF-10 Any customer can read any order

| | |
| --- | --- |
| Title | GET /orders/{id} ignores the customer id |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | High |
| Priority | High |
| Test | `test_owasp_a01_another_customer_cannot_read_the_order` |

## Steps

1. Create an order with header `X-Customer-Id: alice`.
2. `GET /orders/{id}` with header `X-Customer-Id: bob`.

## Expected

The README says only the owner may see the order. Bob should get 404, the same response as an unknown id, so the existence of the order is not leaked.

## Actual

HTTP 200 and the full order, including the total and the customer id. `OrderService.get_order` calls `_find` and never `_owned`. Pay and cancel do use `_owned`. I checked that Bob cannot pay Alice's order: that returns 404.

## Ratings

Another student can read the order. That is personal data on a campus shop, so severity and priority are both high. The fix is to call the method that already exists.
