"""Rule R7. Students with a campus email and 5 or more units get 2 percent off.

The extra discount sits after the 10 percent student discount and before coupons.
Orders that are not eligible stay on PricingCalculator, so the older pricing
defects are left alone.
"""

from .pricing import Pricing

STUDENT_SUFFIX = "@stud.campus.edu"
STUDENT_RATE = 0.10
LOYALTY_RATE = 0.02
MIN_UNITS = 5


def eligible(customer_id, customer_type, items) -> bool:
    if customer_type != "STUDENT":
        return False
    if not isinstance(customer_id, str) or not customer_id.endswith(STUDENT_SUFFIX):
        return False
    units = sum(item["quantity"] for item in items)
    return units >= MIN_UNITS


def coupon_discount(subtotal, after_loyalty, coupon):
    """WELCOME5 is a flat 5.00. BULK20 is 20 percent after loyalty, from 200 up."""
    if coupon == "WELCOME5":
        return 5.00
    if coupon == "BULK20" and subtotal >= 200:
        return after_loyalty * 0.20
    return 0.0


def shipping_for(amount):
    """Free at 100 or more. Staff orders never reach this calculator."""
    if amount >= 100:
        return 0.0
    return 7.50


class LoyaltyPricing:
    def calculate(self, lines, coupon=None) -> Pricing:
        subtotal = 0.0
        for unit_price, quantity in lines:
            subtotal += unit_price * quantity

        customer_discount = subtotal * STUDENT_RATE
        after_student = subtotal - customer_discount
        loyalty_discount = after_student * LOYALTY_RATE
        after_loyalty = after_student - loyalty_discount
        taken = coupon_discount(subtotal, after_loyalty, coupon)
        running = after_loyalty - taken
        if running < 0:
            running = 0.0

        shipping = shipping_for(running)
        return Pricing(
            subtotal=round(subtotal, 2),
            customer_discount=round(customer_discount, 2),
            coupon_discount=round(taken, 2),
            shipping=shipping,
            total=round(running + shipping, 2),
            loyalty_discount=round(loyalty_discount, 2),
        )
