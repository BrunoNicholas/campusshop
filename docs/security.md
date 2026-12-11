# Security checks

All of this was against the local app. I did not point a scanner at any other host. The starter does not ship OWASP ZAP. The security tool in `requirements-dev.txt` is bandit, so that is the scan I ran, and I added request checks on the test client for the categories below.

## Five OWASP categories

| Category | Test | Result |
| --- | --- | --- |
| A01 Broken Access Control | Bob reads Alice's order (`test_owasp_a01_another_customer_cannot_read_the_order`) | Fails the rule. HTTP 200. DEF-10. |
| A03 Injection | Coupon value `student'` should be a normal unknown-coupon 400 (`test_owasp_a03_coupon_quote_is_a_normal_400`) | Fails the rule. The test does not get 400. The value is interpolated into SQL. DEF-11. A lowercase `welcome5` does return 400, so a normal unknown code is handled. |
| A04 Insecure Design | Pay for one CAP when stock is 0 | Fails R6. HTTP 200. DEF-07. Quantity 2 is rejected, so the design missed one case rather than skipping stock entirely. |
| A07 Identification and Authentication Failures | Create with no header | Passes. HTTP 401. The header is only a name, not a login, so this is a weak check, but the missing-header rule holds on create. |
| A07 again, on the back office | Ship with no header (`test_owasp_a07_ship_without_a_header_is_rejected`) | Fails. HTTP 200. DEF-12. Pay by the wrong customer does return 404, so ownership is checked on pay and not on read or ship. |

## Bandit triage

Bandit reported one issue. See `docs/static-analysis.md` for the five-item triage. The one bandit issue is B608 on `coupons.py:14`, medium severity, low confidence. I am calling it a true positive, not a false positive: the coupon comes from the JSON body and is placed in the query with an f-string. There is no second bandit alert to mark as a false positive. The long-line and ternary findings from ruff are the ones I would not fix.

I would not treat the in-memory database as a reason to ignore B608. It is a reason to give DEF-11 a low priority for this classroom build, which is what I wrote in the defect report.
