# Task 2: Black-box test design (12 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 3  
**Deliverable:** `docs/blackbox-design.md, tests/blackbox/`

## Requirement made

Equivalence partitioning and BVA for R1 (≥12 cases). Decision table for R2, R3 and R4. State machine for R5 with every valid transition and at least four invalid ones. All executable against the service.

## Requirement being tested

R1 quantity and line count. R2 guest, student and staff discounts. R3 coupon value, the 200 threshold, once-per-customer, coupon after customer discount. R4 free shipping at 100 and for staff. R5 the five states.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| R1 qty 1–49 / lines 1–20 | `test_ep_*`, `test_bva_line_count_21_is_rejected` | Pass |
| R1 quantity 50 | `test_bva_quantity_50_is_accepted` | XFAIL DEF-05 |
| R2 guest / student | `dt_guest_*`, `dt_student_*` matching rows | Pass |
| R2 staff 15% | `dt_staff_40_no_coupon` (expect 34.00) + 3 staff rows | XFAIL DEF-01 |
| R3 amounts / BULK20 > 200 | guest/student WELCOME5 and 204 BULK20 | Pass |
| R3 coupon after discount | `dt_student_40_welcome5` (expect 38.50) | XFAIL DEF-02 |
| R3 BULK20 at exactly 200 | `dt_guest_200_bulk20`, `dt_student_200_bulk20` | XFAIL DEF-03 |
| R3 WELCOME5 once | `test_r3_welcome5_is_once_per_customer` | XFAIL DEF-06 |
| R4 free at 101 / staff | related decision and white-box cases | Pass |
| R4 exactly 100 | `dt_guest_100_no_coupon` (expect 100.00) | XFAIL DEF-04 |
| R5 valid / invalid | `test_state_*` suite | Pass (invalid → 409) |
| R5 cancel from SHIPPED | `test_state_invalid_shipped_to_cancelled` | XFAIL DEF-08 |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# All black-box tests for this task
pytest tests/blackbox/ -v

# R1 partitions / BVA only
pytest tests/blackbox/test_r1_partitions.py -v

# Decision table (R2-R4), including the staff walk case
pytest tests/blackbox/test_decision_table.py -v
pytest tests/blackbox/test_decision_table.py -k dt_staff_40_no_coupon -v

# State transitions (R5)
pytest tests/blackbox/test_state_transitions.py -v
```

Expected: green suite with XFAIL on DEF-01 (staff 34 vs 38), DEF-02, DEF-03, DEF-04, DEF-05, DEF-06, DEF-08. No unexpected failures.

Manual walk for DEF-01 (optional):

```bash
PYTHONPATH=src python - <<'PY'
from campusshop.app import create_app
c = create_app().test_client()
r = c.post(
    "/orders",
    json={"customer_type": "STAFF", "items": [{"sku": "NOTEBOOK", "quantity": 10}]},
    headers={"X-Customer-Id": "staff-demo"},
)
print(r.status_code, r.get_json()["pricing"])
PY
```

Expected actual: total 38.0 (rule expects 34.0).

## Notes

- Walk case: 10 notebooks for STAFF. Rule total 34.00. Service returns 38.00 because `DISCOUNT_RATES['STAFF']` is 0.05. Filed as DEF-01.
- Sample orders used everywhere: 10 notebooks = 40, 25 notebooks = 100, 4 hoodies + 5 notebooks = 200, 4 hoodies + 6 notebooks = 204.

## Outcome

Black-box suite executable. Known rule breaks marked xfail and filed.

Next: [task-03.md](task-03.md)
