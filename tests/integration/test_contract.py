"""Consumer-style schema check for GET /orders/{id}.

The second test renames id and shows that the same check fails.
"""

REQUIRED_ORDER_FIELDS = (
    "id",
    "customer_id",
    "customer_type",
    "items",
    "coupon",
    "pricing",
    "status",
    "payment_ref",
)

REQUIRED_PRICE_FIELDS = (
    "subtotal",
    "customer_discount",
    "coupon_discount",
    "shipping",
    "total",
)


def assert_order_contract(body):
    missing = [field for field in REQUIRED_ORDER_FIELDS if field not in body]
    assert not missing, f"missing {missing}"
    assert isinstance(body["items"], list)
    price_missing = [field for field in REQUIRED_PRICE_FIELDS if field not in body["pricing"]]
    assert not price_missing, f"missing pricing {price_missing}"


def test_contract_get_order_has_the_agreed_fields(client, alice):
    created = client.post(
        "/orders",
        json={"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]},
        headers=alice,
    )
    order_id = created.get_json()["id"]
    fetched = client.get(f"/orders/{order_id}", headers=alice)
    assert fetched.status_code == 200
    assert_order_contract(fetched.get_json())


def test_contract_fails_when_id_is_renamed():
    renamed = {
        "order_id": "ORD-1001",
        "customer_id": "alice",
        "customer_type": "GUEST",
        "items": [],
        "coupon": None,
        "pricing": {
            "subtotal": 8.5,
            "customer_discount": 0,
            "coupon_discount": 0,
            "shipping": 7.5,
            "total": 16,
        },
        "status": "CREATED",
        "payment_ref": None,
    }
    try:
        assert_order_contract(renamed)
    except AssertionError as exc:
        assert "id" in str(exc)
    else:
        raise AssertionError("renamed id should fail the contract")
