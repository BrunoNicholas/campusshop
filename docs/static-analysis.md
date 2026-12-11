# Static analysis

I ran bandit on `src/` and ruff on `src/`. The bandit text is in `reports/security/bandit.txt`. The default ruff run is clean because `ruff.toml` ignores two starter findings I am not allowed to "fix" by editing pricing style. I also ran ruff with the bug, security and argument checks so I had more than the one bandit hit to triage.

I did not change starter code to silence a tool.

| # | Tool | Finding | Decision |
| --- | --- | --- | --- |
| 1 | bandit B608 and ruff S608, `coupons.py:14` | Coupon text is built into the SQL string | True positive. This is DEF-11. `has_used` already uses a `?` placeholder, so the fix is known. Bandit marks confidence low. The value comes from the request body, which the tool cannot see. |
| 2 | ruff ARG002, `service.py` `get_order` | `customer_id` is an unused parameter | True positive. The route passes the header in, and the method ignores it. That is DEF-10. |
| 3 | ruff SIM102, `pricing.py` | Nested `if` for BULK20 could be one condition | Won't fix. Ruff says the change is unsafe. That nested `if` is a branch I measured for the white-box task. It is not a defect by itself. The wrong boundary is DEF-03, which is a separate report. |
| 4 | ruff SIM108, `pricing.py` | Shipping `if/else` could be a ternary | Won't fix. It is style. The `if/else` is what coverage counts as the two shipping branches. |
| 5 | ruff E501, `coupons.py` lines 7, 9 and 10 | Lines longer than 88 characters | Won't fix. Formatting only. I am not reflowing starter code. The long lines are the coupon descriptions and the SQL string. |

Import order on `service.py` (ruff I001) is the same kind of won't-fix. It was already unsorted in the starter.
