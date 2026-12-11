# Black-box design

Expected results come from the rules. Where the service disagrees, the test is marked `xfail` and points at a defect id. The test still runs. If someone fixes the code, pytest reports an XPASS and the mark should come off.

## R1 partitions and boundaries

Quantity, valid partition: integers 1 to 50 inclusive.
Invalid partitions: below 1, above 50, and values that are not integers (a decimal, and `True`, because `bool` is a subclass of `int`).

Line count, valid partition: 1 to 20 lines.
Invalid partitions: 0 lines and 21 or more.

| Boundary | Quantity | Lines | Expected |
| --- | --- | --- | --- |
| Just outside, low | 0 and -1 | 0 | 400 |
| On the boundary, low | 1 | 1 | 201 |
| Just inside | 2 | 2 | 201 |
| Typical valid | 25 | — | 201 |
| Just inside, high | 49 | 19 | 201 |
| On the boundary, high | 50 | 20 | 201 |
| Just outside, high | 51 | 21 | 400 |

Quantity 50 is rejected with "quantity must be between 1 and 50". The comparison in the code is `qty < 50`, so 50 is treated as invalid. That is DEF-05. The other boundaries above behave as the table says. Tests are in `tests/blackbox/test_r1_partitions.py`. There are more than 12 cases once the parametrized values are expanded.

## Decision table for R2, R3 and R4

I dropped two combinations. A customer cannot be STUDENT and STAFF at the same time. An order cannot carry WELCOME5 and BULK20 together, because only one coupon is allowed.

I merged BULK20 with a subtotal under 200 into the matching "no coupon" row. The coupon condition is false, so the total is the same. I still run one bulk-below-200 case per guest and student so the merge stays checked (`dt_guest_40_bulk20_no_effect`, `dt_student_40_bulk20_no_effect`).

Sample orders: 10 notebooks = 40.00, 25 notebooks = 100.00, 4 hoodies + 5 notebooks = 200.00, 4 hoodies + 6 notebooks = 204.00.

Discount is applied to the subtotal first (10% student, 15% staff, 0% guest). The coupon is applied to what remains. WELCOME5 is a flat 5.00. BULK20 is 20% of the post-discount amount, and only when the subtotal is at least 200. Shipping is 0 when that discounted amount is at least 100, or when the customer is STAFF. Otherwise shipping is 7.50.

| Rule | Customer | Coupon | Subtotal | Expected total | Result |
| --- | --- | --- | --- | --- | --- |
| G1 | GUEST | none | 40 | 47.50 | pass |
| G2 | GUEST | WELCOME5 | 40 | 42.50 | pass |
| G3 | GUEST | none | 100 | 100.00 | DEF-04, xfail |
| G4 | GUEST | WELCOME5 | 100 | 102.50 | pass |
| G5 | GUEST | none | 200 | 200.00 | pass |
| G6 | GUEST | WELCOME5 | 200 | 195.00 | pass |
| G7 | GUEST | BULK20 | 200 | 160.00 | DEF-03, xfail |
| G8 | GUEST | BULK20 | 204 | 163.20 | pass |
| S1 | STUDENT | none | 40 | 43.50 | pass |
| S2 | STUDENT | WELCOME5 | 40 | 38.50 | DEF-02, xfail |
| S3 | STUDENT | none | 200 | 180.00 | pass |
| S4 | STUDENT | WELCOME5 | 200 | 175.00 | DEF-02, xfail |
| S5 | STUDENT | BULK20 | 200 | 144.00 | DEF-03, xfail |
| S6 | STUDENT | BULK20 | 204 | 146.88 | pass |
| F1 | STAFF | none | 40 | 34.00 | DEF-01, xfail |
| F2 | STAFF | WELCOME5 | 40 | 29.00 | DEF-01, xfail |
| F3 | STAFF | BULK20 | 200 | 136.00 | DEF-01, xfail |
| F4 | STAFF | none | 204 | 173.40 | DEF-01, xfail |

S6 passes even though the code applies the coupon before the student discount. Both discounts are percentages, so the order does not change the total. The flat WELCOME5 coupon is what shows DEF-02. Staff rows fail because the code uses 5%, not 15%.

WELCOME5 is also supposed to be once per customer. The second order with the same customer id is accepted. That is DEF-06.

## State machine for R5

```mermaid
stateDiagram-v2
    [*] --> CREATED: create
    CREATED --> PAID: pay, if stock is available
    CREATED --> CANCELLED: cancel
    PAID --> SHIPPED: ship
    PAID --> CANCELLED: cancel and refund
    SHIPPED --> DELIVERED: deliver
```

Valid transitions I test: create to CREATED, CREATED to PAID, CREATED to CANCELLED, PAID to SHIPPED, PAID to CANCELLED, SHIPPED to DELIVERED.

Invalid transitions I test:

| From | Event | Expected | Result |
| --- | --- | --- | --- |
| CREATED | ship | 409 | pass |
| CREATED | deliver | 409 | pass |
| PAID | deliver | 409 | pass |
| DELIVERED | cancel | 409 | pass |
| CANCELLED | pay | 409 | pass |
| SHIPPED | cancel | 409 | DEF-08, the code cancels it |

The PAID to CANCELLED transition does change the status. It does not call `refund`. That side effect is DEF-09, checked with a mock in the unit tests.
