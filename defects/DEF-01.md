# DEF-01 Staff discount is 5 percent

| | |
| --- | --- |
| Title | Staff orders use a 5% discount instead of 15% |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | High |
| Priority | High |
| Test | `tests/blackbox/test_decision_table.py`, id `dt_staff_40_no_coupon` |

## Steps

1. Send `POST /orders` as a STAFF customer with 10 notebooks (subtotal 40.00) and no coupon.
2. Read `pricing.customer_discount` and `pricing.total`.

## Expected

Rule R2 gives staff 15% off. Discount 6.00, shipping 0 because the customer is staff, total 34.00.

## Actual

Discount 2.00, total 38.00. `DISCOUNT_RATES` in `pricing.py` has `"STAFF": 0.05`.

## Why the two ratings are both high

Every staff order is overcharged. That is money, and it happens on the normal path, not on a rare boundary. It should be fixed before any staff member uses the shop.
