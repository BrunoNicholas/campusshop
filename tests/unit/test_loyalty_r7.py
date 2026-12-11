"""R7, written before the implementation.

A STUDENT whose customer id ends with @stud.campus.edu, and whose order
contains 5 or more units, gets an extra 2 percent off. That 2 percent comes
after the 10 percent student discount and before any coupon.

I read "5 or more items" as total quantity. Rule R1 says "line items" when
it means rows, so a single row with quantity 5 should count.
"""

import pytest

from campusshop.loyalty import LoyaltyPricing, eligible

STUDENT = "ada@stud.campus.edu"


def test_guest_with_a_student_email_is_not_eligible():
    items = [{"sku": "NOTEBOOK", "quantity": 5}]
    assert eligible("ada@stud.campus.edu", "GUEST", items) is False


def test_student_without_the_campus_suffix_is_not_eligible():
    items = [{"sku": "NOTEBOOK", "quantity": 5}]
    assert eligible("ada", "STUDENT", items) is False


def test_four_units_are_not_enough():
    items = [{"sku": "NOTEBOOK", "quantity": 4}]
    assert eligible(STUDENT, "STUDENT", items) is False


def test_five_units_on_one_line_are_enough():
    items = [{"sku": "NOTEBOOK", "quantity": 5}]
    assert eligible(STUDENT, "STUDENT", items) is True


def test_five_units_across_lines_are_enough():
    items = [
        {"sku": "NOTEBOOK", "quantity": 2},
        {"sku": "MUG", "quantity": 3},
    ]
    assert eligible(STUDENT, "STUDENT", items) is True


def test_loyalty_is_two_percent_after_the_student_discount():
    # 5 x 4.00 = 20. Student discount 2.00. Loyalty 2 percent of 18.00 = 0.36.
    # 17.64 is under 100, so shipping is 7.50. Total 25.14.
    result = LoyaltyPricing().calculate([(4.0, 5)])
    assert result.subtotal == pytest.approx(20.00)
    assert result.customer_discount == pytest.approx(2.00)
    assert result.loyalty_discount == pytest.approx(0.36)
    assert result.coupon_discount == 0
    assert result.shipping == 7.50
    assert result.total == pytest.approx(25.14)


def test_welcome5_is_taken_after_the_loyalty_discount():
    result = LoyaltyPricing().calculate([(4.0, 5)], "WELCOME5")
    assert result.loyalty_discount == pytest.approx(0.36)
    assert result.coupon_discount == pytest.approx(5.00)
    assert result.total == pytest.approx(20.14)


def test_loyalty_clamps_the_total_when_welcome5_exceeds_it():
    result = LoyaltyPricing().calculate([(1.0, 1)], "WELCOME5")
    assert result.loyalty_discount == pytest.approx(0.02)
    assert result.total == pytest.approx(7.50)


def test_bulk20_is_taken_after_loyalty_when_the_subtotal_is_at_least_200():
    # 5 x 45.00 = 225. Student 22.50, loyalty 4.05, then 20 percent of 198.45.
    result = LoyaltyPricing().calculate([(45.0, 5)], "BULK20")
    assert result.customer_discount == pytest.approx(22.50)
    assert result.loyalty_discount == pytest.approx(4.05)
    assert result.coupon_discount == pytest.approx(39.69)
    assert result.shipping == 0
    assert result.total == pytest.approx(158.76)


def test_service_prices_an_eligible_student_order(client):
    response = client.post(
        "/orders",
        json={"customer_type": "STUDENT", "items": [{"sku": "NOTEBOOK", "quantity": 5}]},
        headers={"X-Customer-Id": STUDENT},
    )
    assert response.status_code == 201
    pricing = response.get_json()["pricing"]
    assert pricing["loyalty_discount"] == pytest.approx(0.36)
    assert pricing["total"] == pytest.approx(25.14)


def test_service_does_not_give_loyalty_to_a_plain_student_id(client):
    response = client.post(
        "/orders",
        json={"customer_type": "STUDENT", "items": [{"sku": "NOTEBOOK", "quantity": 5}]},
        headers={"X-Customer-Id": "ada"},
    )
    assert response.status_code == 201
    pricing = response.get_json()["pricing"]
    assert pricing.get("loyalty_discount", 0) == 0
    assert pricing["total"] == pytest.approx(25.50)
