# DEF-12 Ship and deliver do not require a customer header

| | |
| --- | --- |
| Title | POST /orders/{id}/ship succeeds with no X-Customer-Id |
| Environment | CampusShop starter, local Flask test client, Python 3.13, 11 Dec 2026 |
| Severity | High |
| Priority | Medium |
| Test | `test_owasp_a07_ship_without_a_header_is_rejected` |

## Steps

1. Create an order and pay it, with a normal customer header.
2. `POST /orders/{id}/ship` with no `X-Customer-Id` header.

## Expected

The API section of the README says every request needs that header, and a missing header is 401.

## Actual

HTTP 200 and status SHIPPED. `ship` and `deliver` never call `customer_id()`. The README also says these routes do not check ownership. I am not calling the missing ownership check a defect. I am calling the missing header a defect, because the header rule is written for every request.

## Ratings

Anyone who can reach the port can move a paid order to SHIPPED. Severity is high if the port is reachable. Priority is medium in this exercise because the server is bound to localhost and the intended user is a back office. I would still add the header check before the service is put on a shared machine.
