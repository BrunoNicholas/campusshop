# Task 6: Test automation and CI/CD (12 marks)

**Student:** Sserunkuma Bruno Nicholas · SEP15U01175 · bruno.nicholas55@gmail.com  
**Course:** CSE 3200 Software Quality Testing · Unit 7  
**Deliverable:** `.github/workflows/ci.yml, docs/automation.md, tests/e2e/`

## Requirement made

Page Object Model with at least three E2E scenarios. Report suite shape (pyramid). CI on every push: build, lint, unit, integration, E2E, publish reports, fail under 80% coverage.

## Requirement being tested

UI-1: guest create, pay and cancel on `/ui`. One notebook totals 11.50 and status CREATED.

## Tests and outcome

| Requirement / focus | Test(s) | Outcome |
| --- | --- | --- |
| Create | `test_e2e_guest_can_place_an_order` | Pass with Chromium · Skipped without browser |
| Pay | `test_e2e_guest_can_pay` | Pass / Skipped |
| Cancel | `test_e2e_guest_can_cancel` | Pass / Skipped |
| UI served | `test_ui_page_is_served` | Pass |
| Coverage gate | `coverage report --fail-under=80` | Pass locally |

## Steps to reproduce

```bash
cd campusshop
source .venv313/bin/activate

# Page-object E2E (needs Chromium once)
playwright install chromium
pytest tests/e2e/ -v

# Without browser these three are skipped
pytest tests/e2e/ -v

# Lint + local quality gate (CI shape)
ruff check src tests
pytest tests/unit tests/whitebox tests/blackbox tests/integration \
  --cov=campusshop --cov-branch --cov-report=term -q
python -m coverage report --fail-under=80
```

Manual UI check:

```bash
PYTHONPATH=src python -m campusshop
# open http://127.0.0.1:5000/ui
# Customer ID alice · GUEST · NOTEBOOK · qty 1 · Order
# Expect ORD-... · CREATED · Total 11.50
```

Pipeline file to show: `.github/workflows/ci.yml`.

## Notes

- Page object: `tests/e2e/shop_page.py`.
- Suite shape: 35 unit + white-box, 78 API, 3 end-to-end, 116 collected. Not a pyramid — the API layer carries the business rules.
- Evidence: guest alice, NOTEBOOK qty 1, ORD-1001, CREATED, Total 11.50.
- This morning: 95 passed, 3 skipped, 18 xfailed. With Chromium earlier: 98 passed, 18 xfailed.
- Do not claim GitHub Actions fail-then-pass runs that were not authenticated from this machine.

## Outcome

E2E and CI config present. Local quality gate passes.

Next: [task-07.md](task-07.md)
