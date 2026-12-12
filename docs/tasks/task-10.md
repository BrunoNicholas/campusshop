# Task 10: Security and usability testing (8 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 12  
**Deliverable:** `docs/security.md, docs/usability.md, reports/security/`

## Requirement made

Five OWASP Top 10 categories with a test each. Local automated scan triage. Mini heuristic evaluation (≥5 Nielsen heuristics) plus a short accessibility note.

## Requirement being tested

Broken access control, injection in coupon, insecure design on stock qty 1, authn header on create and ship, and the `/ui` page (errors, contrast, labels).

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| A01 Broken access | `test_owasp_a01_another_customer_cannot_read_the_order` | XFAIL DEF-10 |
| A03 Injection | `test_owasp_a03_coupon_quote_is_a_normal_400` | XFAIL DEF-11 |
| A04 Insecure design | `test_owasp_a04_cannot_pay_for_the_last_missing_cap` | XFAIL DEF-07 |
| A07 Create no header | `test_owasp_a07_missing_header_is_rejected` | Pass (401) |
| A07 Ship no header | `test_owasp_a07_ship_without_a_header_is_rejected` | XFAIL DEF-12 |
| Bandit scan | `reports/security/bandit.txt` | 1× B608 true positive |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# OWASP-oriented API checks
pytest tests/integration/test_security_api.py -v

# Bandit (local scan used instead of ZAP)
bandit -r src/campusshop -f txt | tee reports/security/bandit.txt
```

Expected:

- A01 read → XFAIL DEF-10
- A03 coupon quote → XFAIL DEF-11
- A04 one CAP → XFAIL DEF-07
- A07 create no header → Pass 401
- A07 ship no header → XFAIL DEF-12

Usability (manual on /ui):

```bash
PYTHONPATH=src python -m campusshop
# open http://127.0.0.1:5000/ui
# trigger a bad order → message is only "Error ..."
# check body text colour #888 on white (about 3.5:1)
```

Notes: `docs/security.md`, `docs/usability.md`.

## Notes

- ZAP was not in the starter run claimed. Bandit is the scanner used.
- Usability: errors only say `Error N` (sev 3). Body `#888` on white ~3.5:1 fails WCAG AA 4.5:1 (sev 3). SKUs not names, no confirm, no ship/deliver on page (sev 2). `#message` has no `role=alert`. Labels and `lang=en` are fine.

## Outcome

OWASP checklist executed locally. Four fails, one pass on create-without-header.

Next: [task-11.md](task-11.md)
