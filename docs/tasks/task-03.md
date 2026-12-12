# Task 3: White-box analysis and coverage (8 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 4  
**Deliverable:** `docs/whitebox.md, tests/whitebox/, reports/coverage/`

## Requirement made

Control-flow graph of `PricingCalculator.calculate`, cyclomatic complexity with working, minimal tests for 100% branch coverage, coverage report, loop cases zero / one / typical / maximum.

## Requirement being tested

The seven predicates in `pricing.py`: item loop, WELCOME5, BULK20, `subtotal > 200`, `running < 0`, `running > 100`, and the STAFF half of the shipping `or`. Complexity 8.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Branches in pricing.py | `tests/whitebox/test_pricing_branches.py` (12 tests) | Pass (code as written) |
| Exactly 100 shipping | `test_branch_exactly_100_still_pays_shipping` | Pass on code (total 107.50) |
| Loop 0/1/3/20 | `test_loop_zero_one_typical_and_maximum` | Pass |
| Coverage gate | `coverage report --fail-under=80` | Pass · project 98% |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# White-box branch and loop tests
pytest tests/whitebox/test_pricing_branches.py -v

# Coverage for the calculator and service (branch)
pytest tests/whitebox/ tests/unit/ tests/blackbox/ \
  --cov=campusshop --cov-branch --cov-report=term-missing -q

# Gate used in CI
python -m coverage report --fail-under=80
```

Expected: white-box tests pass (they assert the code as written). pricing.py at 100% branch. Project around 98%. Gate exits 0.

Design evidence: open `docs/whitebox.md` for CFG and complexity 8.

## Notes

- `pricing.py`, `service.py` and `loyalty.py` are at 100% branch coverage.
- Project total is 98%. Misses are `__main__.py` and one abstract method in `gateways.py`.
- White box follows the code. Black box follows the rules. The gap is the defect (for example DEF-04).

## Outcome

100% branch coverage on the calculator. Report in reports/coverage/.

Next: [task-04.md](task-04.md)
