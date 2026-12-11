# DEF-09 A paid cancel does not refund

| | |
| --- | --- |
| Title | Cancelling a PAID order never calls PaymentGateway.refund |
| Environment | CampusShop starter, unit test with a mock gateway, Python 3.13, 11 Dec 2026 |
| Severity | High |
| Priority | High |
| Test | `test_mock_refund_is_called_when_a_paid_order_is_cancelled` |

## Steps

1. Create an order and pay it. The mock `charge` returns `pay_24` and records the call.
2. Cancel the order as the same customer.
3. Inspect `refund` on the mock, and the status.

## Expected

Rule R5: cancellation is allowed from PAID, and a refund is issued through the gateway for the amount charged.

## Actual

The status becomes CANCELLED. `refund` is not called. `cancel` checks the status and then sets CANCELLED. There is no branch that uses `payment_ref`.

A cancel from CREATED correctly does not refund. I checked that separately, and that test passes.

## Ratings

The customer has paid and the record says the order is cancelled. That is a high-severity money defect, and it is on the path the UI already offers with the Cancel button, so the priority is high.

## Five whys

1. Why was the customer not refunded? Because `cancel` never calls the gateway.
2. Why does `cancel` not call the gateway? Because it only updates `status`.
3. Why was the payment left out of that method? Because the status change was written on its own, and the refund step was not added for the PAID case.
4. Why did the starter tests not catch it? Because they only create an order and fetch it.
5. Why was that enough to ship the starter? Because the refund was specified in the rule and not in a test. The root cause is a missing side effect in `cancel`, with no test that named it.
