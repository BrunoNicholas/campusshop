# DEF-03 BULK20 starts above 200, not at 200

| | |
| --- | --- |
| Title | A subtotal of exactly 200.00 does not receive BULK20 |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | Medium |
| Priority | Medium |
| Test | `dt_guest_200_bulk20` |

## Steps

1. Order 4 hoodies and 5 notebooks. Subtotal is 200.00. Coupon BULK20. Customer GUEST.
2. Read the coupon discount and the total.

## Expected

Rule R3 says "at least 200.00". 20% off leaves 160.00, and shipping is free. Total 160.00.

## Actual

The condition is `subtotal > 200`. The coupon discount is 0 and the total is 200.00. The same coupon on a 204.00 order does apply.

## Ratings

The customer is overcharged, but only on one exact total. Medium severity, medium priority: it is a one-character fix, and it is not every order.
