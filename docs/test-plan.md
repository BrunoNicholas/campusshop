# CampusShop test plan

## Quality and objectives

I am treating quality in two ways.

Product-based quality means the service matches the written rules R1 to R6, and R7 once that rule is added. The price, the stock check, and the order states should be the ones in the rule, not whatever the code happens to do today.

User-based quality means a student can place an order, pay, and see the right total. They should not pay shipping on a large order, they should not lose a refund, and another student should not be able to open their order.

The objective of this test effort is to show, with running tests, where CampusShop meets those rules and where it does not. I will report defects. I will not fix them, except for the new loyalty rule R7, which I add with tests first.

In scope: `POST /orders`, `GET /orders/{id}`, pay, ship, deliver, cancel, the pricing rules, and the small page at `/ui`. Out of scope: a real payment provider, a real warehouse, and any host that is not this machine.

## Levels and types

| Level | What I am aiming at | Type |
| --- | --- | --- |
| Unit | `PricingCalculator`, `OrderService.pay` and `cancel`, the gateway and the coupon table, with doubles | Functional |
| Integration | The Flask routes, status codes, and one case where the gateway times out | Functional |
| System | The `/ui` page, three short paths, through a page object | Functional |
| Acceptance | Rules R1 to R7, judged from the specification | Functional |

Non-functional checks come later in the same build: load and stress on `127.0.0.1` only, a security pass on the local app, and a short look at the page for usability and contrast.

Ship and deliver are back-office routes. The README says they do not check ownership. I still check the wider rule that every request needs `X-Customer-Id`.

## Risks

| Risk | Likelihood | Impact | Test that reduces it |
| --- | --- | --- | --- |
| Staff are charged 5% instead of 15% | High | High | Decision-table tests for STAFF |
| A paid cancel does not refund the card | Medium | High | Mock assertion on `PaymentGateway.refund` |
| One customer can read another customer's order | Medium | High | GET with a second `X-Customer-Id` |
| An out-of-stock item can still be paid | Medium | High | Pay with stock 0, including quantity 1 |
| Coupon text is copied into a SQL string | Low | High | Bandit, plus a local coupon value that contains a quote |
| Shipping is charged on a total of exactly 100.00 | Medium | Medium | Boundary order of 25 notebooks |

## Entry, exit, tools, life cycle

Entry: Python 3.13 virtual environment `.venv313` is installed, `pytest` runs, and the two starter smoke tests pass. I have the rules and the dependency graph.

Exit: every rule from R1 to R7 has at least one automated test, open defects are written up under `defects/`, pricing branch coverage is reported, and the pipeline fails when tests fail or line coverage drops under 80%. I will not recommend a release while a customer can be overcharged, skipped for a refund, or have their order read by someone else.

Tools: pytest, coverage.py, ruff, bandit, mutmut, Locust, Playwright, GitHub Actions. Environment: this laptop only. The app is not pointed at any other address.

Life cycle I am following: plan (this note), design (partitions, decision table, state machine, branches), implement the tests, execute them, and report. Defects stay open. R7 is the only production change, and it goes red, then green, then a small refactor.
