# Integration plan

## Order of integration

The graph in `docs/dependency-graph.md` has the leaves at the bottom: `pricing.py`, `coupons.py`, `errors.py`, `gateways.py`, and `models.py`. `service.py` calls those. `app.py` calls the service.

I integrated bottom-up. Big-bang would start the whole app and then leave me guessing whether a bad total came from the calculator, the route, or the stock check. Bottom-up lets me see the staff rate in `PricingCalculator` before I blame the HTTP layer.

| Step | What is under test | Stub or driver |
| --- | --- | --- |
| 1 | `PricingCalculator`, `CouponRepository`, `SimulatedPaymentGateway` | None. They do not call other modules, apart from errors. |
| 2 | `OrderService` | Stub inventory, stub coupons, mock gateway. The service is the driver of those doubles. |
| 3 | Flask routes with the real service, real inventory, real coupons | The test client is the driver. No stub, except the next row. |
| 4 | Pay when the gateway times out | Driver replaces `charge` so it raises `PaymentTimeout`. The rest of the service stays real. |

A top-down start would have needed a stub of the whole service on day one, which hides the pricing bugs I was trying to find. A sandwich would be reasonable later, once the UI tests are the top and the calculator tests are the bottom. I already had the calculator, so bottom-up matched the order I could actually run.

## API tests

`tests/integration/test_api.py` and `test_contract.py` cover the life cycle and the error codes. The ones I count for this task:

1. Create, pay, ship, deliver.
2. Missing `X-Customer-Id` returns 401.
3. Quantity 0 returns 400.
4. Unknown order returns 404 on GET and on pay.
5. Paying twice returns 409.
6. Shipping before pay returns 409.
7. A hoodie order over 500.00 returns 402.
8. Two caps, with stock 0, returns 409.
9. A gateway that raises `PaymentTimeout` returns 504.
10. Unknown coupon, unknown customer type, and unknown SKU return 400.
11. GET `/orders/{id}` matches the field list in `test_contract.py`.
12. The same check fails when `id` is renamed to `order_id`.

The contract is a schema check on the consumer side: the fields the UI already reads (`id`, `status`, `pricing.total`) plus the rest of the order body. It is not a Pact file. Renaming `id` fails the assertion, which is the demonstration that the contract notices a break.

Back-office ship with a different customer id returns 200. That matches the README. Ship with no header at all also returns 200, which does not match the rule that every request needs the header. That one is DEF-12.
