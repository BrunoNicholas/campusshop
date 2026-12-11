# DEF-02 Coupon is applied before the customer discount

| | |
| --- | --- |
| Title | WELCOME5 is taken off before the student or staff percentage |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | High |
| Priority | High |
| Test | `dt_student_40_welcome5` in `tests/blackbox/test_decision_table.py` |

## Steps

1. Send `POST /orders` as STUDENT with 10 notebooks (subtotal 40.00) and coupon WELCOME5.
2. Read the total.

## Expected

Rule R3 applies the coupon after the customer discount. 10% of 40 is 4, leaving 36. WELCOME5 leaves 31. Shipping is 7.50. Total 38.50.

## Actual

The code subtracts 5.00 first, then takes 10% of 35. Customer discount is 3.50 and the total is 39.00.

A percentage coupon hides this, because 10% then 20% is the same as 20% then 10%. The flat 5.00 coupon is the case that shows it. The student order of 204.00 with BULK20 matches the rule by accident (`dt_student_204_bulk20`).

## Why both ratings are high

Students with the welcome coupon pay more than the rule allows, on a coupon the shop advertises. It is a normal checkout path.
