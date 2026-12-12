# Task 12: Final report, traceability and professional practice (3 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · all units  
**Deliverable:** `docs/final-report.md` (summary), hand-in `CampusShop-submission.pdf` / `.docx`

## Requirement made

A summary report (maximum 2 pages in the exam brief) containing:

- a traceability matrix linking rules R1 to R7 to the tests that cover them
- a summary table of results (tests run, passed, failed, coverage, mutation score)
- the list of defects by severity
- a release recommendation (ship / do not ship) with justification
- the Integrity Statement

Marks are also for clarity, accuracy, repository organisation and consistent commit history.

## Requirement being tested

All of R1–R7 and the API/UI rules from Tasks 1–11. This task does not add a new executable test. It checks that every rule has a test, that results are honest, and that open defects support the release decision.

## Tests and outcome

| Requirement / focus | Test(s) / evidence | Outcome |
| --- | --- | --- |
| R1 | `tests/blackbox/test_r1_partitions.py` | Covered · qty 50 XFAIL DEF-05 |
| R2 | Decision-table `dt_guest_*`, `dt_student_*`, `dt_staff_*` | Guest/student Pass · staff XFAIL DEF-01 |
| R3 | Decision table + `test_r3_welcome5_is_once_per_customer` | Amount cases Pass · order/once/200 XFAIL DEF-02/03/06 |
| R4 | Decision table + white-box shipping branches | ≥101 / staff Pass · exactly 100 XFAIL DEF-04 |
| R5 | `test_state_*` + refund mocks | Valid/invalid Pass · SHIPPED cancel DEF-08 · refund DEF-09 |
| R6 | Pay doubles + CAP tests | qty ≥2 Pass · qty 1 XFAIL DEF-07 |
| R7 | `tests/unit/test_loyalty_r7.py` | Pass · total 25.14 |
| Suite summary | pytest + coverage + mutmut | 98 passed / 18 xfailed / 0 failed · 98% branch · mutation 74.3% |
| Release | DEF-01, DEF-02, DEF-09, DEF-10 | **Do not ship** |

## Steps to reproduce

Task 12 aggregates evidence. Reproduce the summary claims:

```bash
cd campusshop
source .venv313/bin/activate

# Full suite + coverage
pytest --cov=campusshop --cov-branch --cov-report=term -q
python -m coverage report --fail-under=80

# Traceability quick check: every rule file exists
ls tests/blackbox/test_r1_partitions.py \
   tests/blackbox/test_decision_table.py \
   tests/blackbox/test_state_transitions.py \
   tests/unit/test_pay_doubles.py \
   tests/unit/test_loyalty_r7.py

ls defects/DEF-01.md defects/DEF-02.md defects/DEF-09.md defects/DEF-10.md
```

Open `docs/final-report.md` or `CampusShop-submission.pdf`.

Release claim to defend: Do not ship because DEF-01, DEF-02, DEF-09 and DEF-10 remain open. Integrity statement is in the final report and on the submission PDF.

## Results summary

| | |
| --- | --- |
| Tests collected | 116 |
| Passed | 98 (with Chromium) · 95 this morning when E2E skipped |
| Failed | 0 |
| Xfailed | 18 (known defects, still executed) |
| Branch coverage | 98% · `pricing.py` 100% |
| Mutation | 68.9% before → 74.3% after (110 killed / 38 survived / 148) |
| Quality gate | `coverage report --fail-under=80` passes locally |

## Defects by severity

| Severity | IDs |
| --- | --- |
| High | DEF-01 staff rate, DEF-02 coupon order, DEF-07 qty-1 stock, DEF-09 no refund, DEF-10 cross-customer read, DEF-11 SQL coupon lookup, DEF-12 ship without header |
| Medium | DEF-03 BULK20 at 200, DEF-06 WELCOME5 reused, DEF-08 cancel after ship |
| Low | DEF-04 shipping at exactly 100, DEF-05 quantity 50 |

## Release

**Do not ship.**

A staff order is priced at 5% instead of 15% (DEF-01). A flat coupon is applied before the customer discount (DEF-02). A paid cancel does not refund (DEF-09). Any customer who can guess an order id can read it (DEF-10). Those four are enough to hold the release.

Ship only after DEF-01, DEF-02, DEF-09 and DEF-10 are fixed and the xfail marks on those tests are removed so a regression fails the build.

## Integrity statement

I used Grok, inside Cursor, to help me draft the test code and these notes from the exam paper and the starter. I ran the tests on this machine, I checked the totals against R1–R7, and I can walk through any test in the viva. The red loyalty run is saved in `reports/tdd-red.txt`. I did not copy another student's work. I did not scan any system except the local CampusShop process.

## Outcome

Traceability complete. Results and defects summarised. Release decision: **do not ship**.

Previous: [task-11.md](task-11.md) · Full write-up: [../final-report.md](../final-report.md)
