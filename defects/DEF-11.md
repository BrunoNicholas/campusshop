# DEF-11 Coupon lookup builds SQL from the raw text

| | |
| --- | --- |
| Title | CouponRepository.exists inserts the coupon into the SQL string |
| Environment | CampusShop starter, local Flask test client only, Python 3.13, 11 Dec 2026. No other host was contacted. |
| Severity | High |
| Priority | Low |
| Test | `test_owasp_a03_coupon_quote_is_a_normal_400`. Bandit B608 on `coupons.py` line 14. |

## Steps

1. `POST /orders` with a normal mug and a coupon value that contains a single quote (`student'`).
2. Read the status code.

## Expected

An unknown coupon is a 400. The value should be a bound parameter, the same way `has_used` already uses `?`.

## Actual

The test expected 400 and failed, so the quote is not handled as a normal unknown coupon. `exists` uses an f-string: `WHERE code = '{code}'`. A quote breaks that statement and the request does not come back as a validation error. Bandit reports the same line as B608, medium severity, low confidence. I am marking it a true positive. The confidence is low only because the tool cannot see that the value comes from the request body. I can see that it does.

## Why severity is high and priority is low

Injection into a query is high severity in the OWASP sense: the coupon is not treated as data. Priority is low for this particular build because the database is in memory, it is recreated with the process, and it does not hold card numbers. I would not take this service off the laptop until the query is parameterised. I would not block a classroom demo on it ahead of the staff-price bug and the missing refund.
