# Automation and the pipeline

## Page objects

The UI tests use one page object, `tests/e2e/shop_page.py`. The selectors for customer, quantity, the order button, pay, cancel, and the status text live there. The tests in `tests/e2e/test_shop_ui.py` only say what the user does.

Three scenarios, all run against a local server on a free port:

1. A guest places an order and sees CREATED and a total of 11.50 (one notebook).
2. A guest places an order and pays. Status becomes PAID.
3. A guest places an order and cancels. Status becomes CANCELLED.

I kept it to these three because the page only has those buttons. Ship and deliver are not on the page, so a browser test for them would be clicking things the user cannot click.

## The shape of the suite

Collected tests: 116.

| Layer | Count | Where |
| --- | --- | --- |
| Unit, including the white-box pricing tests | 35 | `tests/unit` 23, `tests/whitebox` 12 |
| API and integration | 78 | `tests/blackbox` 49, `tests/integration` 27, smoke 2 |
| End to end | 3 | `tests/e2e` |

This is not a pyramid. The wide part is the API, because the black-box task asked for a case per boundary and a case per pricing rule, and those are easiest to assert through the route. The UI is deliberately the small top.

If I were reshaping it, I would keep the browser tests at three. I would call `PricingCalculator` directly for the decision-table rows that do not need HTTP, and leave the route tests for status codes, ownership, and the gateway timeout. The unit layer would then be the wide one. I am not doing that rewrite tonight, because the API tests are the ones that expose DEF-01 to DEF-06 and I do not want two copies of every total.

## Pipeline

`.github/workflows/ci.yml` runs, in this order, on every push: install, ruff, unit and white-box and black-box tests with coverage, integration tests with coverage appended, Playwright chromium, the end-to-end tests, then `coverage report --fail-under=80`. Reports are uploaded as an artifact even when the job fails.

Locally the same gate passes: `reports/coverage/coverage.txt` shows 98% with branch coverage on, and `coverage report --fail-under=80` exits 0. Eighteen tests are xfailed on purpose. They still run. They do not fail the build. That is how I keep the known defects visible without blocking every push.

Locally the gate is the command above, and it passes on this commit. I could not push from this terminal: GitHub rejected the HTTPS login and the SSH key. The Actions runs will be created when `develop` is pushed. The demonstration the marker asked for is then two pushes: one commit that adds a failing test, and the next commit that removes it. Until those exist, the evidence that the gate works is the local `coverage report --fail-under=80` on this tree, plus the workflow file.
