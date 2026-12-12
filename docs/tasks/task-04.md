# Task 4: Unit testing, doubles and TDD (12 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 5  
**Deliverable:** `tests/unit/, src/campusshop/loyalty.py, docs/tdd-and-doubles.md`

## Requirement made

Unit-test `OrderService.pay` with at least a stub, a mock, a spy and a fake. Implement R7 test-first. Commit history shows Red, Green and Refactor.

## Requirement being tested

R6 at payment with inventory and gateway replaced. R5 refund on paid cancel. R7 eligibility (suffix + ≥5 units) and the extra 2% after student discount and before coupons.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| R6 qty ≥ 2 out of stock | `test_stub_blocks_pay_when_two_units_are_out_of_stock` | Pass |
| R6 qty 1 out of stock | `test_stub_blocks_pay_when_one_unit_is_out_of_stock` | XFAIL DEF-07 |
| Charge once | `test_mock_charge_is_called_once_with_the_order_total` | Pass (24.50) |
| Spy / fake stock | `test_spy_records_the_stock_reduction_and_fake_updates_stock` | Pass |
| Created cancel no refund | `test_mock_does_not_refund_a_created_order` | Pass |
| Paid cancel refund | `test_mock_refund_is_called_when_a_paid_order_is_cancelled` | XFAIL DEF-09 |
| R7 eligibility matrix | five eligibility tests in `test_loyalty_r7.py` | Pass |
| R7 pricing 25.14 | `test_loyalty_is_two_percent_after_the_student_discount` + service tests | Pass |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# Doubles around pay / cancel
pytest tests/unit/test_pay_doubles.py -v

# Gateway and coupon helpers
pytest tests/unit/test_gateway_and_coupons.py -v

# R7 loyalty (eligibility + totals)
pytest tests/unit/test_loyalty_r7.py -v
```

Expected:

- qty 2 out of stock: Pass (no charge)
- qty 1 out of stock: XFAIL DEF-07
- paid cancel refund: XFAIL DEF-09
- R7 five notebooks with `@stud.campus.edu`: total 25.14
- plain student id: 25.50

TDD history (already committed):

```bash
git log --oneline | head -20
# RED da0e952 · GREEN b923abf · REFACTOR 30e74fd
```

Red log saved at `reports/tdd-red.txt`.

## Notes

- R7 worked example: 5 notebooks = 20.00 → student 2.00 → loyalty 0.36 → shipping 7.50 → total **25.14**.
- Same order without `@stud.campus.edu` totals **25.50** and `loyalty_discount` stays 0.
- Commits: RED `da0e952`, GREEN `b923abf`, REFACTOR `30e74fd`.
- Only allowed production change. Ineligible orders still use the old buggy calculator.

## Outcome

Doubles in place. R7 green. DEF-07 and DEF-09 remain open on purpose.

Next: [task-05.md](task-05.md)
