# Task 8: Defect management and static analysis (7 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 10  
**Deliverable:** `defects/ (DEF-01.md … DEF-12.md), docs/static-analysis.md`

## Requirement made

Professional reports for at least six defects (ID, title, environment, steps, expected vs actual, evidence, severity, priority). Static-analysis triage. 5 Whys or fishbone on one defect.

## Requirement being tested

Every XFAIL from Tasks 2–6 maps to a defect id. Bandit / ruff findings triaged.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| DEF-01 | R2 staff 15% | expect 34.00 · actual 38.00 | H/H |
| DEF-02 | R3 coupon after discount | expect 38.50 · actual 39.00 | H/H |
| DEF-09 | R5 refund | refund never called | H/H |
| DEF-10 | Owner-only read | Bob reads Alice | H/H |
| DEF-07 | R6 qty 1 | one CAP pays | H/L |
| DEF-11 | Safe SQL | f-string / B608 | H/L |
| DEF-12 | Header on ship | ship without header → 200 | H/M |
| DEF-03,04,05,06,08 | boundaries / once / cancel | see defect files | M–L |

## Steps to reproduce

Defect reports (open any):

```bash
cd campusshop
ls defects/
sed -n '1,40p' defects/DEF-01.md
sed -n '1,50p' defects/DEF-09.md
```

Re-run the test named in a report:

```bash
source .venv313/bin/activate
pytest tests/blackbox/test_decision_table.py -k dt_staff_40_no_coupon -v
# XFAIL DEF-01
```

Static analysis:

```bash
bandit -r src/campusshop -f txt -o reports/security/bandit.txt
ruff check src/campusshop
```

Expected Bandit: B608 on coupon exists (DEF-11). Triage notes: `docs/static-analysis.md`.

## Notes

- Twelve defects filed (exam asked for six).
- Static triage: B608/S608 true positive (DEF-11). Unused `customer_id` on `get_order` true positive (DEF-10). SIM102 / SIM108 / E501 won't-fix (must not restyle starter).
- Five Whys on DEF-09: cancel only sets status → refund call never added → starter tests only create/fetch → no test named the side effect → missing call with no requiring test.

## Outcome

12 reports + triage + 5 Whys. Blocking defects named for release.

Next: [task-09.md](task-09.md)
