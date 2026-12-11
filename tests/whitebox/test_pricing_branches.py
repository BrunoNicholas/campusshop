"""Branch tests for PricingCalculator.calculate_total.

These tests follow the code as it is written. Where that disagrees with
rules R2-R4, the black-box tests record the defect. A white-box test that
copied the rule would miss the branch that is actually in the source.
"""

from campusshop.pricing import PricingCalculator


def price(lines, customer_type, coupon=None):
    return PricingCalculator().calculate_total(lines, customer_type, coupon)


def test_branch_empty_order_guest_pays_shipping():
    # Loop body skipped. No coupon. running is 0, so shipping is charged.
    result = price([], "GUEST")
    assert result.subtotal == 0
    assert result.coupon_discount == 0
    assert result.customer_discount == 0
    assert result.shipping == 7.50
    assert result.total == 7.50


def test_branch_welcome5_clamps_a_negative_running_total():
    result = price([(1.0, 1)], "GUEST", "WELCOME5")
    assert result.coupon_discount == 5.00
    assert result.shipping == 7.50
    assert result.total == 7.50


def test_branch_bulk20_above_200_frees_shipping():
    result = price([(100.0, 3)], "GUEST", "BULK20")
    assert result.subtotal == 300
    assert result.coupon_discount == 60
    assert result.shipping == 0
    assert result.total == 240


def test_branch_bulk20_below_200_and_staff_shipping():
    # Inner threshold is false. Staff still gets free shipping at a small total.
    # The rate in the code is 5 percent.
    result = price([(10.0, 1)], "STAFF", "BULK20")
    assert result.coupon_discount == 0
    assert result.customer_discount == 0.50
    assert result.shipping == 0
    assert result.total == 9.50


def test_branch_bulk20_at_exactly_200_does_not_discount():
    result = price([(200.0, 1)], "GUEST", "BULK20")
    assert result.coupon_discount == 0
    assert result.shipping == 0
    assert result.total == 200


def test_branch_exactly_100_still_pays_shipping():
    result = price([(100.0, 1)], "GUEST")
    assert result.shipping == 7.50
    assert result.total == 107.50


def test_branch_student_ten_percent_and_paid_shipping():
    result = price([(100.0, 1)], "STUDENT")
    assert result.customer_discount == 10
    assert result.shipping == 7.50
    assert result.total == 97.50


def test_branch_other_coupon_code_is_ignored():
    result = price([(10.0, 1)], "GUEST", "NOPE")
    assert result.coupon_discount == 0
    assert result.total == 17.50


def test_branch_bulk20_just_above_200():
    # 201 is above the cut. A mutant that moves the cut to 201 would miss it.
    result = price([(201.0, 1)], "GUEST", "BULK20")
    assert result.coupon_discount == 40.20
    assert result.shipping == 0
    assert result.total == 160.80


def test_branch_just_above_100_is_free_shipping():
    result = price([(101.0, 1)], "GUEST")
    assert result.shipping == 0
    assert result.total == 101


def test_branch_small_positive_total_is_not_clamped_to_zero():
    result = price([(0.50, 1)], "GUEST")
    assert result.subtotal == 0.50
    assert result.shipping == 7.50
    assert result.total == 8.00


def test_loop_zero_one_typical_and_maximum():
    assert price([], "GUEST").subtotal == 0
    assert price([(4.0, 1)], "GUEST").subtotal == 4
    typical = [(4.0, 1), (8.5, 2), (15.0, 1)]
    assert price(typical, "GUEST").subtotal == 36
    maximum = [(1.0, 1)] * 20
    assert price(maximum, "GUEST").subtotal == 20
