"""State transition tests for rule R5.

Valid path: CREATED -> PAID -> SHIPPED -> DELIVERED
Also CREATED -> CANCELLED and PAID -> CANCELLED.
Cancellation from SHIPPED is invalid in the rule. The code allows it (DEF-08).
"""

import pytest

ALICE = {"X-Customer-Id": "state-alice"}
MUG = [{"sku": "MUG", "quantity": 1}]


def create(client, headers=None):
    response = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": MUG},
        headers=headers or ALICE,
    )
    assert response.status_code == 201, response.get_json()
    return response.get_json()["id"]


def post(client, order_id, action, headers=None):
    return client.post(f"/orders/{order_id}/{action}", headers=headers or ALICE)


def test_state_create_enters_created(client):
    order_id = create(client)
    fetched = client.get(f"/orders/{order_id}", headers=ALICE)
    assert fetched.status_code == 200
    assert fetched.get_json()["status"] == "CREATED"


def test_state_created_to_paid(client):
    order_id = create(client)
    paid = post(client, order_id, "pay")
    assert paid.status_code == 200
    assert paid.get_json()["status"] == "PAID"


def test_state_created_to_cancelled(client):
    order_id = create(client)
    cancelled = post(client, order_id, "cancel")
    assert cancelled.status_code == 200
    assert cancelled.get_json()["status"] == "CANCELLED"


def test_state_paid_to_shipped(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    shipped = post(client, order_id, "ship")
    assert shipped.status_code == 200
    assert shipped.get_json()["status"] == "SHIPPED"


def test_state_paid_to_cancelled(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    cancelled = post(client, order_id, "cancel")
    assert cancelled.status_code == 200
    assert cancelled.get_json()["status"] == "CANCELLED"


def test_state_shipped_to_delivered(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    assert post(client, order_id, "ship").status_code == 200
    delivered = post(client, order_id, "deliver")
    assert delivered.status_code == 200
    assert delivered.get_json()["status"] == "DELIVERED"


def test_state_invalid_created_to_shipped(client):
    order_id = create(client)
    response = post(client, order_id, "ship")
    assert response.status_code == 409


def test_state_invalid_created_to_delivered(client):
    order_id = create(client)
    response = post(client, order_id, "deliver")
    assert response.status_code == 409


def test_state_invalid_paid_to_delivered(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    response = post(client, order_id, "deliver")
    assert response.status_code == 409


def test_state_invalid_delivered_to_cancelled(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    assert post(client, order_id, "ship").status_code == 200
    assert post(client, order_id, "deliver").status_code == 200
    response = post(client, order_id, "cancel")
    assert response.status_code == 409


def test_state_invalid_cancelled_to_paid(client):
    order_id = create(client)
    assert post(client, order_id, "cancel").status_code == 200
    response = post(client, order_id, "pay")
    assert response.status_code == 409


@pytest.mark.xfail(reason="DEF-08 a SHIPPED order can be cancelled")
def test_state_invalid_shipped_to_cancelled(client):
    order_id = create(client)
    assert post(client, order_id, "pay").status_code == 200
    assert post(client, order_id, "ship").status_code == 200
    response = post(client, order_id, "cancel")
    assert response.status_code == 409
