# White-box notes for calculate_total

The method is `PricingCalculator.calculate_total` in `src/campusshop/pricing.py`. These tests follow the code. The black-box tests follow the rules. They are allowed to disagree, and that disagreement is how DEF-01, DEF-03 and DEF-04 show up.

## Control flow and cyclomatic complexity

Nodes, in order:

1. Set subtotal to 0.
2. Decision: another line in the list?
3. Add price times quantity, then go back to 2.
4. Set running total and coupon discount to 0.
5. Decision: coupon is WELCOME5?
6. Coupon discount becomes 5.00.
7. Decision: coupon is BULK20?
8. Decision: subtotal > 200?
9. Coupon discount becomes 20% of the running total.
10. Subtract the coupon.
11. Customer discount is the running total times the rate in `DISCOUNT_RATES`.
12. Subtract the customer discount.
13. Decision: running total < 0?
14. Set running total to 0.
15. Decision: running total > 100? If not, decision: customer is STAFF?
16. Shipping is 0.
17. Shipping is 7.50.
18. Return the Pricing value.

I count seven predicates: the loop, WELCOME5, BULK20, subtotal > 200, running < 0, running > 100, and the STAFF half of the `or`. Cyclomatic complexity is predicates + 1, so V(G) = 8. A basis set is eight independent paths. Branch coverage can be reached with fewer tests when paths share edges, which is what the set below does.

## Tests and the branches they cover

| Test | Branches hit |
| --- | --- |
| `test_branch_empty_order_guest_pays_shipping` | Loop body skipped, no coupon, running stays non-negative, shipping charged |
| `test_branch_welcome5_clamps_a_negative_running_total` | Loop body once, WELCOME5 taken, running < 0 taken, shipping charged |
| `test_branch_bulk20_above_200_frees_shipping` | BULK20 taken, subtotal > 200 taken, shipping free because the amount is over 100 |
| `test_branch_bulk20_below_200_and_staff_shipping` | BULK20 taken, subtotal > 200 not taken, shipping free because the customer is STAFF |
| `test_branch_bulk20_at_exactly_200_does_not_discount` | The strict `>` at 200 stays false |
| `test_branch_exactly_100_still_pays_shipping` | The strict `>` at 100 stays false |
| `test_branch_student_ten_percent_and_paid_shipping` | STUDENT rate, shipping charged |
| `test_branch_other_coupon_code_is_ignored` | Neither WELCOME5 nor BULK20 |
| `test_loop_zero_one_typical_and_maximum` | 0, 1, 3 and 20 iterations |

coverage.py reports `pricing.py` at 100% statement coverage and 100% branch coverage. See `reports/coverage/coverage.txt`. I did not find a branch in this method that cannot be reached. The empty list is reachable only if I call the calculator myself. `OrderService` rejects an empty item list before it gets there, so a system test cannot cover that edge.

## The loop

The loop is the `for` over lines.

| Case | Input | Subtotal I checked |
| --- | --- | --- |
| Zero iterations | `[]` | 0 |
| One iteration | one line of 4.00 | 4 |
| Typical | three lines, 4 + 17 + 15 | 36 |
| Maximum | 20 lines of 1.00 | 20 |

Twenty is the maximum the service will accept. The calculator itself does not enforce that limit, so I passed 20 lines straight in.
