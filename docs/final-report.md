# Final report

## Traceability

| Rule | What it says | Tests |
| --- | --- | --- |
| R1 | Quantity 1–50, lines 1–20 | `tests/blackbox/test_r1_partitions.py` |
| R2 | Guest 0%, student 10%, staff 15% | Decision-table rows `dt_guest_*`, `dt_student_*`, `dt_staff_*` |
| R3 | WELCOME5, BULK20, one coupon, after the customer discount, WELCOME5 once | Decision table, `test_r3_welcome5_is_once_per_customer` |
| R4 | Free shipping at 100 or for staff, else 7.50 | Decision table, white-box shipping branches |
| R5 | States and the refund on a paid cancel | `tests/blackbox/test_state_transitions.py`, refund mock |
| R6 | No pay when stock is short | Pay doubles, CAP tests |
| R7 | 2% loyalty for a student email and 5 or more units | `tests/unit/test_loyalty_r7.py` |

## Results

| | |
| --- | --- |
| Tests collected | 116 |
| Passed | 98 |
| Failed | 0 |
| Xfailed (known defects, still executed) | 18 |
| Branch coverage | 98% (`reports/coverage/coverage.txt`). `pricing.py` is 100%. |
| Mutation score | 68.9% before the extra tests, 74.3% after (110 killed, 38 survived, 148 mutants) |
| Quality gate | `coverage report --fail-under=80` passes locally |

## Defects by severity

| Severity | IDs |
| --- | --- |
| High | DEF-01 staff rate, DEF-02 coupon order, DEF-07 quantity-1 stock, DEF-09 no refund, DEF-10 any customer can read an order, DEF-11 SQL in the coupon lookup, DEF-12 ship has no header |
| Medium | DEF-03 BULK20 at 200, DEF-06 WELCOME5 reused, DEF-08 cancel after ship |
| Low | DEF-04 shipping at exactly 100, DEF-05 quantity 50 |

DEF-04 and DEF-05 are low severity and high priority. DEF-07 and DEF-11 are high severity and low priority for this build. The reasons are in those files.

## Release

Do not ship.

A staff order is priced at 5% instead of 15% (DEF-01). A paid cancel does not refund (DEF-09). Any customer who can guess an order id can read it (DEF-10). Those three are enough. The coupon lookup also builds SQL from the request (DEF-11), and quantity 1 ignores stock (DEF-07). R7 is implemented and tested. The rest of the old pricing bugs are still open on purpose.

I would ship only after DEF-01, DEF-02, DEF-09 and DEF-10 are fixed and the xfail marks on those tests are removed so a regression fails the build.

## Integrity statement

I used Grok, inside Cursor, to help me draft the test code and these notes from the exam paper and the starter. I ran the tests on this machine, I checked the totals against R1–R7, and I can walk through any test in the viva. The red loyalty run is saved in `reports/tdd-red.txt`. I did not copy another student's work. I did not scan any system except the local CampusShop process.
