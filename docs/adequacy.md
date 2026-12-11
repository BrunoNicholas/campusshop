# Adequacy and mutation testing

I ran mutmut 2.5.1 on `pricing.py` and `service.py`, with the white-box tests and the unit tests as the suite. The raw lists are in `reports/mutation/`.

## Score before I added the extra tests

| | Killed | Survived | Total | Score |
| --- | --- | --- | --- | --- |
| pricing.py | 45 | 9 | 54 | 83.3% |
| service.py | 57 | 37 | 94 | 60.6% |
| Both | 102 | 46 | 148 | 68.9% |

Branch coverage on `pricing.py` was already 100%. The mutation score was not. That is the point of this task.

## Five survivors

1. Mutant 8, `@dataclass(frozen=True)` changed to `frozen=False`. Equivalent for this suite. Nothing writes to a Pricing field after it is built. It would matter if a caller started assigning to `total`, and I do not have a test for that because it is not one of the business rules.

2. Mutant 37, `running < 0` changed to `running <= 0`. Equivalent. Both versions leave a zero running total as 0.0. The returned money does not change.

3. Mutant 50, `round(subtotal, 2)` changed to `round(subtotal, 3)`. Equivalent on the prices I use. They are already in hundredths, so rounding to 3 places does not move them. The same is true of the other `round(..., 2)` survivors (51, 52, 54).

4. Mutant 27, `subtotal > 200.00` changed to `subtotal > 201.0`. This one is a real gap. My boundary test used 200 and 300. 201 sits between them, so both the original and the mutant still passed. A customer at 201 would lose the bulk discount under the mutant and my old tests would not notice.

5. Mutant 89, `if coupon is not None` changed so the coupon is marked used in the wrong case. Also a real gap. The unit tests created orders without a coupon, so they never checked `mark_used`.

I also looked at mutant 38, `running < 0` changed to `running < 1`. A running total of 0.50 would be wiped to 0 and the tests I had did not use a total that small.

## What I added, and the new score

Three new tests, plus they happened to kill a few neighbours:

- `test_branch_bulk20_just_above_200` uses a subtotal of 201.
- `test_branch_small_positive_total_is_not_clamped_to_zero` uses 0.50.
- `test_creating_with_a_coupon_marks_it_used` checks that WELCOME5 is recorded for that customer.
- `test_branch_just_above_100_is_free_shipping` uses 101, which killed the mutant that moved the shipping cut from 100 to 101.

| | Killed | Survived | Total | Score |
| --- | --- | --- | --- | --- |
| After | 110 | 38 | 148 | 74.3% |

pricing.py went from 9 survivors to 6. The 6 that remain are the frozen-dataclass change and the `round(..., 3)` changes, which I am treating as equivalent for this code.

## Why branch coverage is not enough

`pricing.py` can be at 100% branch coverage and still miss mutant 27. The branch "subtotal > 200" was taken and not taken. The mutant moved the number to 201, which is the same branch with a different boundary. Coverage only asks whether the branch ran, not whether 201 is on the correct side of it. My first boundary values were 200 and 300, so 201 was never purchased. The suite was green, the branches were covered, and a wrong cut-off would have shipped.
