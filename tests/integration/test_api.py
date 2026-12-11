"""REST checks for the order life cycle and the error codes."""

from campusshop.app import build_default_service, create_app
from campusshop.errors import PaymentTimeout

ALICE = {"X-Customer-Id": "alice"}
MUG = {"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]}


def test_lifecycle_create_pay_ship_deliver(client):
    created = client.post("/orders", json=MUG, headers=ALICE)
    assert created.status_code == 201
    order_id = created.get_json()["id"]
    assert created.get_json()["status"] == "CREATED"

    paid = client.post(f"/orders/{order_id}/pay", headers=ALICE)
    assert paid.status_code == 200
    assert paid.get_json()["status"] == "PAID"
    assert paid.get_json()["payment_ref"]

    shipped = client.post(f"/orders/{order_id}/ship", headers=ALICE)
    assert shipped.status_code == 200
    assert shipped.get_json()["status"] == "SHIPPED"

    delivered = client.post(f"/orders/{order_id}/deliver", headers=ALICE)
    assert delivered.status_code == 200
    assert delivered.get_json()["status"] == "DELIVERED"


def test_missing_customer_header_is_401(client):
    response = client.post("/orders", json=MUG)
    assert response.status_code == 401


def test_invalid_quantity_is_400(client):
    body = {"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 0}]}
    response = client.post("/orders", json=body, headers=ALICE)
    assert response.status_code == 400


def test_unknown_order_is_404(client):
    response = client.get("/orders/ORD-9999", headers=ALICE)
    assert response.status_code == 404


def test_pay_unknown_order_is_404(client):
    response = client.post("/orders/ORD-9999/pay", headers=ALICE)
    assert response.status_code == 404


def test_pay_twice_is_409(client):
    created = client.post("/orders", json=MUG, headers=ALICE)
    order_id = created.get_json()["id"]
    assert client.post(f"/orders/{order_id}/pay", headers=ALICE).status_code == 200
    again = client.post(f"/orders/{order_id}/pay", headers=ALICE)
    assert again.status_code == 409


def test_ship_before_pay_is_409(client):
    created = client.post("/orders", json=MUG, headers=ALICE)
    order_id = created.get_json()["id"]
    response = client.post(f"/orders/{order_id}/ship", headers=ALICE)
    assert response.status_code == 409


def test_payment_declined_over_500_is_402(client):
    body = {"customer_type": "GUEST", "items": [{"sku": "HOODIE", "quantity": 12}]}
    created = client.post("/orders", json=body, headers=ALICE)
    assert created.status_code == 201
    assert created.get_json()["pricing"]["total"] == 540
    paid = client.post(f"/orders/{created.get_json()['id']}/pay", headers=ALICE)
    assert paid.status_code == 402


def test_out_of_stock_quantity_two_is_409(client):
    body = {"customer_type": "GUEST", "items": [{"sku": "CAP", "quantity": 2}]}
    created = client.post("/orders", json=body, headers=ALICE)
    paid = client.post(f"/orders/{created.get_json()['id']}/pay", headers=ALICE)
    assert paid.status_code == 409
    assert "out of stock" in paid.get_json()["error"]


def test_payment_timeout_is_504():
    service = build_default_service()

    def charge(order_id, amount):
        raise PaymentTimeout("payment gateway timed out")

    service.payment_gateway.charge = charge
    client = create_app(service).test_client()
    created = client.post("/orders", json=MUG, headers=ALICE)
    paid = client.post(f"/orders/{created.get_json()['id']}/pay", headers=ALICE)
    assert paid.status_code == 504


def test_unknown_coupon_is_400(client):
    body = {
        "customer_type": "GUEST",
        "items": [{"sku": "MUG", "quantity": 1}],
        "coupon": "FREESTUFF",
    }
    response = client.post("/orders", json=body, headers=ALICE)
    assert response.status_code == 400


def test_unknown_customer_type_is_400(client):
    body = {"customer_type": "ALUM", "items": [{"sku": "MUG", "quantity": 1}]}
    response = client.post("/orders", json=body, headers=ALICE)
    assert response.status_code == 400


def test_unknown_sku_is_400(client):
    body = {"customer_type": "GUEST", "items": [{"sku": "BIKE", "quantity": 1}]}
    response = client.post("/orders", json=body, headers=ALICE)
    assert response.status_code == 400


def test_products_lists_the_catalogue(client):
    response = client.get("/products")
    assert response.status_code == 200
    skus = {item["sku"] for item in response.get_json()}
    assert {"NOTEBOOK", "MUG", "CAP", "TSHIRT", "HOODIE"} <= skus


def test_other_customer_cannot_pay(client):
    created = client.post("/orders", json=MUG, headers=ALICE)
    order_id = created.get_json()["id"]
    paid = client.post(f"/orders/{order_id}/pay", headers={"X-Customer-Id": "bob"})
    assert paid.status_code == 404


def test_order_body_must_be_a_json_object(client):
    response = client.post(
        "/orders",
        data="[]",
        headers={**ALICE, "Content-Type": "application/json"},
    )
    assert response.status_code == 400


def test_item_without_a_sku_is_400(client):
    body = {"customer_type": "GUEST", "items": [{"quantity": 1}]}
    response = client.post("/orders", json=body, headers=ALICE)
    assert response.status_code == 400


def test_get_orders_collection_is_not_allowed(client):
    response = client.get("/orders", headers=ALICE)
    assert response.status_code == 405


def test_ui_page_is_served(client):
    response = client.get("/ui")
    assert response.status_code == 200
    assert b"CampusShop" in response.data


def test_back_office_ship_does_not_check_the_owner(client):
    created = client.post("/orders", json=MUG, headers=ALICE)
    order_id = created.get_json()["id"]
    assert client.post(f"/orders/{order_id}/pay", headers=ALICE).status_code == 200
    shipped = client.post(f"/orders/{order_id}/ship", headers={"X-Customer-Id": "warehouse"})
    assert shipped.status_code == 200
    assert shipped.get_json()["status"] == "SHIPPED"
