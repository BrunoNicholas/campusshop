# DEF-04 Free shipping starts above 100, not at 100

| | |
| --- | --- |
| Title | An order of exactly 100.00 still pays 7.50 shipping |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | Low |
| Priority | High |
| Test | `dt_guest_100_no_coupon` |

## Steps

1. Order 25 notebooks as GUEST with no coupon. Subtotal is 100.00.
2. Read `pricing.shipping` and `pricing.total`.

## Expected

Rule R4: shipping is free when the discounted total is 100.00 or more. Total 100.00, shipping 0.

## Actual

The condition is `running > 100`. Shipping is 7.50 and the total is 107.50.

## Why priority is high and severity is low

This is the reverse of a "serious but rare" bug. The harm is 7.50 on one boundary, so the severity is low. The priority is high because the check is a single comparison, the rule is explicit, and round totals are easy for a customer to notice. I would fix it in the same small pricing patch as DEF-03.
