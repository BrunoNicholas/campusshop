# DEF-07 Quantity 1 skips the stock check

| | |
| --- | --- |
| Title | Paying for one unit does not look at stock |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026. CAP has stock 0 in the starter catalogue. |
| Severity | High |
| Priority | Low |
| Test | `test_stub_blocks_pay_when_one_unit_is_out_of_stock` and `test_owasp_a04_cannot_pay_for_the_last_missing_cap` |

## Steps

1. Create an order for one CAP.
2. `POST /orders/{id}/pay`.
3. Repeat with quantity 2.

## Expected

Rule R6: an order cannot be paid if any item is out of stock at payment time. Both pays should be rejected.

## Actual

Quantity 2 returns 409, "CAP is out of stock". Quantity 1 returns 200 and the order becomes PAID. The check is `quantity > 1 and stock < quantity`, so one unit never looks at stock. Stock can then go negative in `reduce_stock`.

## Why severity is high and priority is low

Selling a unit that is not in stock is a real stock and money problem, so the severity is high. The priority is low for this build because the hole is only quantity 1, quantity 2 and above is already blocked, and the only zero-stock SKU in the starter catalogue is CAP. I would still fix it before a real catalogue, but I would fix the staff price and the missing refund first.
