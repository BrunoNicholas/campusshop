"""Local checks for access control and the coupon lookup.

These run only against the Flask test client. Nothing here leaves the machine.
"""

import pytest

ALICE = {"X-Customer-Id": "alice"}
BOB = {"X-Customer-Id": "bob"}


@pytest.mark.xfail(reason="DEF-10 get_order does not check the customer id")
def test_owasp_a01_another_customer_cannot_read_the_order(client):
    created = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]},
        headers=ALICE,
    )
    order_id = created.get_json()["id"]
    stolen = client.get(f"/orders/{order_id}", headers=BOB)
    assert stolen.status_code == 404


@pytest.mark.xfail(reason="DEF-07 one CAP still pays when stock is 0")
def test_owasp_a04_cannot_pay_for_the_last_missing_cap(client):
    created = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": [{"sku": "CAP", "quantity": 1}]},
        headers=ALICE,
    )
    paid = client.post(f"/orders/{created.get_json()['id']}/pay", headers=ALICE)
    assert paid.status_code == 409


def test_owasp_a07_missing_header_is_rejected(client):
    response = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]},
    )
    assert response.status_code == 401


@pytest.mark.xfail(reason="DEF-12 ship and deliver do not require X-Customer-Id")
def test_owasp_a07_ship_without_a_header_is_rejected(client):
    created = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]},
        headers=ALICE,
    )
    order_id = created.get_json()["id"]
    assert client.post(f"/orders/{order_id}/pay", headers=ALICE).status_code == 200
    shipped = client.post(f"/orders/{order_id}/ship")
    assert shipped.status_code == 401


@pytest.mark.xfail(reason="DEF-11 coupon lookup builds SQL with the raw coupon text")
def test_owasp_a03_coupon_quote_is_a_normal_400(client):
    # A single quote is enough to see if the value is treated as data.
    response = client.post(
        "/orders",
        json={
            "customer_type": "GUEST",
            "items": [{"sku": "MUG", "quantity": 1}],
            "coupon": "student'",
        },
        headers=ALICE,
    )
    assert response.status_code == 400
