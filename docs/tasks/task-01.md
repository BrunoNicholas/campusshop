# Task 1: Quality analysis and test plan (6 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Units 1 and 2  
**Deliverable:** `docs/test-plan.md`

## Requirement made

A test plan of at most 3 pages covering quality (at least two views), test levels and types, a risk table of at least five risks, entry and exit criteria, tools, environment, and the test life cycle.

## Requirement being tested

None yet. This task decides which of R1–R7 and which API rules later tasks will test. Quality here means the price and the lifecycle match the written rules, and a customer cannot see or pay someone else's order.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| — | No executable tests in Task 1 | Plan only |

## Steps to reproduce

Task 1 has no executable tests. Reproduce the plan deliverable:

1. Open `docs/test-plan.md`.
2. Confirm it covers quality (product + user views), levels/types, at least five risks, entry/exit, tools and life cycle.
3. Confirm the risks named there are the ones later tasks actually test (staff discount, refund, ownership, stock, SQL coupon, shipping at 100).

Optional smoke check that the environment is ready for later tasks:

```bash
cd campusshop
source .venv313/bin/activate
pytest tests/test_smoke.py -q
```

Expected: both smoke tests pass.

## Notes

- Product-based quality: the service matches rules R1 to R7.
- User-based quality: a student can place an order, pay the right total, and keep that order private.
- In scope: create, fetch, pay, ship, deliver, cancel, and `/ui`. Out of scope: a real bank, and any host that is not this machine.
- Risks carried into the suite: wrong staff discount, missing refund, one customer reading another's order, out-of-stock pay, coupon text in SQL, shipping charged at exactly 100.
- Entry: the two smoke tests pass. Exit: every rule has a test, defects are filed, pipeline fails under 80% coverage or on a real failure.
- Exit is unmet while DEF-01, DEF-02, DEF-09 and DEF-10 are open.

## Outcome

Plan written. Full detail in docs/test-plan.md.

Next: [task-02.md](task-02.md)
