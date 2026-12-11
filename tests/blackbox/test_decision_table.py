"""Decision table for pricing rules R2, R3 and R4.

Expected totals follow the written rules, not the code:
student 10 percent, staff 15 percent, coupon after that discount,
BULK20 only when the subtotal is at least 200, shipping free at 100 or more
or for any staff order.

Cases that the service gets wrong are xfailed and linked to a defect id.
"""

import pytest

LOW = [{"sku": "NOTEBOOK", "quantity": 10}]  # 40.00
AT_100 = [{"sku": "NOTEBOOK", "quantity": 25}]  # 100.00
AT_200 = [{"sku": "HOODIE", "quantity": 4}, {"sku": "NOTEBOOK", "quantity": 5}]  # 200.00
OVER_200 = [{"sku": "HOODIE", "quantity": 4}, {"sku": "NOTEBOOK", "quantity": 6}]  # 204.00

# BULK20 below 200 is the same money as no coupon, so those rows are merged
# in the write-up. One bulk-below-200 case is still executed so the merge
# stays honest.

CASES = [
    pytest.param("GUEST", LOW, None, 47.50, id="dt_guest_40_no_coupon"),
    pytest.param("GUEST", LOW, "WELCOME5", 42.50, id="dt_guest_40_welcome5"),
    pytest.param("GUEST", LOW, "BULK20", 47.50, id="dt_guest_40_bulk20_no_effect"),
    pytest.param(
        "GUEST",
        AT_100,
        None,
        100.00,
        marks=pytest.mark.xfail(reason="DEF-04 free shipping starts above 100, not at 100"),
        id="dt_guest_100_no_coupon",
    ),
    pytest.param("GUEST", AT_100, "WELCOME5", 102.50, id="dt_guest_100_welcome5"),
    pytest.param("GUEST", AT_200, None, 200.00, id="dt_guest_200_no_coupon"),
    pytest.param("GUEST", AT_200, "WELCOME5", 195.00, id="dt_guest_200_welcome5"),
    pytest.param(
        "GUEST",
        AT_200,
        "BULK20",
        160.00,
        marks=pytest.mark.xfail(reason="DEF-03 BULK20 requires subtotal > 200, not >= 200"),
        id="dt_guest_200_bulk20",
    ),
    pytest.param("GUEST", OVER_200, "BULK20", 163.20, id="dt_guest_204_bulk20"),
    pytest.param("STUDENT", LOW, None, 43.50, id="dt_student_40_no_coupon"),
    pytest.param(
        "STUDENT",
        LOW,
        "WELCOME5",
        38.50,
        marks=pytest.mark.xfail(reason="DEF-02 coupon is applied before the customer discount"),
        id="dt_student_40_welcome5",
    ),
    pytest.param("STUDENT", LOW, "BULK20", 43.50, id="dt_student_40_bulk20_no_effect"),
    pytest.param("STUDENT", AT_200, None, 180.00, id="dt_student_200_no_coupon"),
    pytest.param(
        "STUDENT",
        AT_200,
        "WELCOME5",
        175.00,
        marks=pytest.mark.xfail(reason="DEF-02 coupon is applied before the customer discount"),
        id="dt_student_200_welcome5",
    ),
    pytest.param(
        "STUDENT",
        AT_200,
        "BULK20",
        144.00,
        marks=pytest.mark.xfail(reason="DEF-03 BULK20 requires subtotal > 200, not >= 200"),
        id="dt_student_200_bulk20",
    ),
    # Percent then percent is the same either way round, so this one matches.
    pytest.param("STUDENT", OVER_200, "BULK20", 146.88, id="dt_student_204_bulk20"),
    pytest.param(
        "STAFF",
        LOW,
        None,
        34.00,
        marks=pytest.mark.xfail(reason="DEF-01 staff discount is 5 percent, not 15"),
        id="dt_staff_40_no_coupon",
    ),
    pytest.param(
        "STAFF",
        LOW,
        "WELCOME5",
        29.00,
        marks=pytest.mark.xfail(reason="DEF-01 staff discount is 5 percent, not 15"),
        id="dt_staff_40_welcome5",
    ),
    pytest.param(
        "STAFF",
        AT_200,
        "BULK20",
        136.00,
        marks=pytest.mark.xfail(reason="DEF-01 staff discount is 5 percent, not 15"),
        id="dt_staff_200_bulk20",
    ),
    pytest.param(
        "STAFF",
        OVER_200,
        None,
        173.40,
        marks=pytest.mark.xfail(reason="DEF-01 staff discount is 5 percent, not 15"),
        id="dt_staff_204_no_coupon",
    ),
]


@pytest.mark.parametrize("customer_type, items, coupon, expected_total", CASES)
def test_decision_table_pricing(client, customer_type, items, coupon, expected_total):
    headers = {"X-Customer-Id": f"dt-{customer_type}-{coupon}-{expected_total}"}
    body = {"customer_type": customer_type, "items": items}
    if coupon:
        body["coupon"] = coupon
    response = client.post("/orders", json=body, headers=headers)
    assert response.status_code == 201, response.get_json()
    assert response.get_json()["pricing"]["total"] == pytest.approx(expected_total)


@pytest.mark.xfail(reason="DEF-06 WELCOME5 can be used more than once by the same customer")
def test_r3_welcome5_is_once_per_customer(client):
    headers = {"X-Customer-Id": "welcome-once"}
    body = {
        "customer_type": "GUEST",
        "items": [{"sku": "MUG", "quantity": 1}],
        "coupon": "WELCOME5",
    }
    first = client.post("/orders", json=body, headers=headers)
    assert first.status_code == 201
    second = client.post("/orders", json=body, headers=headers)
    assert second.status_code == 400
