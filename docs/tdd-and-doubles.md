# Doubles and the R7 cycle

## Why each double

I tested `OrderService.pay` and `cancel` without the real gateway or the real catalogue. The tests are in `tests/unit/test_pay_doubles.py`.

Stub, `StubInventory`. It returns one stock number and does not change anything. I want that when I am forcing the out-of-stock branch. A real catalogue would make me set up SKUs I do not care about.

Mock, `unittest.mock.Mock` as the payment gateway. I do not care how a payment network works. I care that `charge` is called once with the order id and 24.50 for two mugs, and that `refund` is called when a paid order is cancelled. The refund assertion fails today. That is DEF-09, so the test is xfailed.

Fake, `FakeInventory`. A small dictionary of prices and stock that really decrements. I use it for the happy path, where I need the stock check to pass for a normal reason.

Spy, `SpyInventory`. It is the fake, plus a list of `reduce_stock` calls. After paying for two mugs I can see the call `("MUG", 2)` and that the stock went from 5 to 3. The spy tells me the call happened. The fake tells me the stock number changed. I want both, because a spy that only records could forget to update the stock.

## R7, test first

The new rule: a STUDENT whose id ends with `@stud.campus.edu`, with 5 or more units in the order, gets another 2% off. The 2% comes after the 10% student discount and before the coupon.

I read "5 or more items" as total quantity. R1 says "line items" when it means rows. A single notebook row with quantity 5 qualifies. So does 2 notebooks plus 3 mugs.

The red commit adds `tests/unit/test_loyalty_r7.py` only. The run fails because `campusshop.loyalty` does not exist yet. The output is in `reports/tdd-red.txt`.

The green commit adds `src/campusshop/loyalty.py`, calls it from `OrderService.create_order` only when `eligible` is true, and adds `loyalty_discount` on `Pricing` with a default of 0 so older orders stay the same shape plus a zero. Orders that are not eligible still go through `PricingCalculator`, so the old pricing defects stay in place.

Worked example I can defend: 5 notebooks at 4.00 is 20.00. Student discount is 2.00. Loyalty is 2% of 18.00, which is 0.36. The amount left is 17.64, so shipping is 7.50. Total is 25.14. The same order for a student id without the suffix stays on the old path and totals 25.50.

The refactor commit only splits the coupon and the shipping decision into `coupon_discount` and `shipping_for`. The totals do not change.
