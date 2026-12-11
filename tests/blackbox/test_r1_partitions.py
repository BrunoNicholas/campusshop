"""R1 equivalence partitions and boundary values.

Quantity is valid only from 1 to 50 inclusive.
An order is valid only with 1 to 20 line items.
"""

import pytest

HEADERS = {"X-Customer-Id": "r1-tester"}


def post_items(client, items):
    return client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": items},
        headers=HEADERS,
    )


def one_line(quantity):
    return [{"sku": "NOTEBOOK", "quantity": quantity}]


@pytest.mark.parametrize(
    "quantity",
    [0, -1, 51],
    ids=["ep_qty_zero", "ep_qty_negative", "bva_qty_51"],
)
def test_ep_quantity_outside_1_to_50_is_rejected(client, quantity):
    response = post_items(client, one_line(quantity))
    assert response.status_code == 400
    assert "quantity" in response.get_json()["error"]


@pytest.mark.parametrize(
    "quantity",
    [1, 2, 25, 49],
    ids=["bva_qty_1", "bva_qty_2", "ep_qty_typical_25", "bva_qty_49"],
)
def test_ep_quantity_inside_1_to_49_is_accepted(client, quantity):
    response = post_items(client, one_line(quantity))
    assert response.status_code == 201
    assert response.get_json()["items"][0]["quantity"] == quantity


@pytest.mark.xfail(reason="DEF-05 quantity 50 is rejected; R1 includes 50")
def test_bva_quantity_50_is_accepted(client):
    response = post_items(client, one_line(50))
    assert response.status_code == 201


def test_ep_quantity_bool_is_rejected(client):
    # True is a subclass of int. The service should still reject it.
    response = post_items(client, one_line(True))
    assert response.status_code == 400


def test_ep_quantity_decimal_is_rejected(client):
    response = post_items(client, one_line(1.5))
    assert response.status_code == 400


def test_ep_zero_line_items_is_rejected(client):
    response = post_items(client, [])
    assert response.status_code == 400


@pytest.mark.parametrize("count", [1, 2, 19, 20], ids=["bva_lines_1", "bva_lines_2", "bva_lines_19", "bva_lines_20"])
def test_ep_line_count_from_1_to_20_is_accepted(client, count):
    items = [{"sku": "NOTEBOOK", "quantity": 1} for _ in range(count)]
    response = post_items(client, items)
    assert response.status_code == 201
    assert len(response.get_json()["items"]) == count


def test_bva_line_count_21_is_rejected(client):
    items = [{"sku": "NOTEBOOK", "quantity": 1} for _ in range(21)]
    response = post_items(client, items)
    assert response.status_code == 400
