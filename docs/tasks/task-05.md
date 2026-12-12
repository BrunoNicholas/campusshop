# Task 5: Integration and system testing (10 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 6  
**Deliverable:** `docs/integration-plan.md, tests/integration/`

## Requirement made

Integration strategy against the dependency graph (vs big-bang). At least 10 REST API tests covering lifecycle and 400/404/409. One contract test that fails when a field is renamed.

## Requirement being tested

API header required, owner-only pay, status codes, decline over 500, timeout → 504, GET `/orders/{id}` field list, back-office ship behaviour.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Lifecycle | `test_lifecycle_create_pay_ship_deliver` | Pass |
| Missing header | `test_missing_customer_header_is_401` | Pass |
| Bad input / unknown / illegal state | 400 / 404 / 409 API tests | Pass |
| Decline > 500 | `test_payment_declined_over_500_is_402` | Pass |
| Timeout | `test_payment_timeout_is_504` | Pass |
| Contract fields | `test_contract_get_order_has_the_agreed_fields` | Pass |
| Rename id → order_id | `test_contract_fails_when_id_is_renamed` | Pass (AssertionError) |
| Other customer pay | `test_other_customer_cannot_pay` | Pass (404) |
| Other customer read | `test_owasp_a01_...` (also Task 10) | XFAIL DEF-10 |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# API lifecycle and error codes
pytest tests/integration/test_api.py -v

# Contract (fails when id is renamed)
pytest tests/integration/test_contract.py -v

# Ownership / security API overlap used here
pytest tests/integration/test_security_api.py -k a01 -v
```

Expected: lifecycle Pass; 400/401/402/404/409/504 cases Pass where coded; contract Pass; rename check raises AssertionError inside that test (Pass); A01 read is XFAIL DEF-10.

Strategy write-up: `docs/integration-plan.md` and `docs/dependency-graph.md`.

## Notes

- Strategy: bottom-up. Leaves first, then service, then HTTP app. Big-bang would hide which seam failed.
- Ship by a different customer WITH a header is specified back-office behaviour, not a defect.

## Outcome

≥10 API tests green where the code matches. Contract fails on rename as required.

Next: [task-06.md](task-06.md)
