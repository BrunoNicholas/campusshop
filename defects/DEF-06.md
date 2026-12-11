# DEF-06 WELCOME5 can be used twice

| | |
| --- | --- |
| Title | The once-per-customer rule is never checked |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | Medium |
| Priority | Medium |
| Test | `test_r3_welcome5_is_once_per_customer` |

## Steps

1. As one customer id, create an order with coupon WELCOME5.
2. Create a second order with the same customer id and the same coupon.

## Expected

Rule R3: WELCOME5 can be used once per customer. The second create is a 400.

## Actual

Both creates return 201 and both totals include the 5.00 discount. `mark_used` runs, and `has_used` works if I call it myself (the unit test on `CouponRepository` passes). `create_order` never calls `has_used`.

## Ratings

A customer can take the welcome discount on every order. Medium severity and medium priority: it is real money, and it is limited to one coupon code.
