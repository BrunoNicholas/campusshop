"""OrderService.pay and cancel, isolated with test doubles.

Stub: fixed stock, no catalogue behaviour.
Mock: PaymentGateway, checked with unittest.mock.
Fake: a small dict that really decrements stock.
Spy: records reduce_stock on top of the fake.
"""

from unittest.mock import Mock

import pytest

from campusshop.errors import InvalidStateError, OutOfStockError
from campusshop.service import OrderService


class StubCoupons:
    def exists(self, code):
        return True

    def mark_used(self, customer_id, code):
        return None


class StubInventory:
    """Returns one stock number and never changes it."""

    def __init__(self, stock):
        self.stock = stock

    def get_price(self, sku):
        return 8.50

    def get_stock(self, sku):
        return self.stock

    def reduce_stock(self, sku, quantity):
        return None


class FakeInventory:
    def __init__(self, stock=5):
        self.stock = {"MUG": stock}
        self.prices = {"MUG": 8.50}

    def get_price(self, sku):
        return self.prices.get(sku)

    def get_stock(self, sku):
        return self.stock.get(sku, 0)

    def reduce_stock(self, sku, quantity):
        self.stock[sku] -= quantity


class SpyInventory(FakeInventory):
    def __init__(self, stock=5):
        super().__init__(stock)
        self.calls = []

    def reduce_stock(self, sku, quantity):
        self.calls.append((sku, quantity))
        super().reduce_stock(sku, quantity)


def service(inventory, gateway=None):
    gateway = gateway or Mock(charge=Mock(return_value="pay_test"))
    return OrderService(gateway, inventory, StubCoupons()), gateway


def test_stub_blocks_pay_when_two_units_are_out_of_stock():
    svc, gateway = service(StubInventory(stock=0))
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 2}])
    with pytest.raises(OutOfStockError):
        svc.pay(order.id, "ada")
    gateway.charge.assert_not_called()
    assert svc.get_order(order.id, "ada").status == "CREATED"


@pytest.mark.xfail(reason="DEF-07 stock is not checked when quantity is 1")
def test_stub_blocks_pay_when_one_unit_is_out_of_stock():
    svc, gateway = service(StubInventory(stock=0))
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 1}])
    with pytest.raises(OutOfStockError):
        svc.pay(order.id, "ada")
    gateway.charge.assert_not_called()


def test_mock_charge_is_called_once_with_the_order_total():
    gateway = Mock()
    gateway.charge.return_value = "pay_24"
    svc, _ = service(FakeInventory(stock=5), gateway)
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 2}])
    paid = svc.pay(order.id, "ada")
    gateway.charge.assert_called_once_with(order.id, 24.50)
    assert paid.status == "PAID"
    assert paid.payment_ref == "pay_24"


def test_spy_records_the_stock_reduction_and_fake_updates_stock():
    inventory = SpyInventory(stock=5)
    svc, _ = service(inventory)
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 2}])
    svc.pay(order.id, "ada")
    assert inventory.calls == [("MUG", 2)]
    assert inventory.stock["MUG"] == 3


def test_mock_does_not_refund_a_created_order():
    gateway = Mock()
    gateway.charge.return_value = "pay_unused"
    svc, _ = service(FakeInventory(), gateway)
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 1}])
    svc.cancel(order.id, "ada")
    gateway.refund.assert_not_called()
    assert order.status == "CANCELLED"


@pytest.mark.xfail(reason="DEF-09 cancelling a PAID order does not call refund")
def test_mock_refund_is_called_when_a_paid_order_is_cancelled():
    gateway = Mock()
    gateway.charge.return_value = "pay_24"
    svc, _ = service(FakeInventory(), gateway)
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 2}])
    svc.pay(order.id, "ada")
    svc.cancel(order.id, "ada")
    gateway.refund.assert_called_once_with("pay_24", 24.50)


def test_creating_with_a_coupon_marks_it_used():
    class RecordingCoupons(StubCoupons):
        def __init__(self):
            self.used = []

        def exists(self, code):
            return code == "WELCOME5"

        def mark_used(self, customer_id, code):
            self.used.append((customer_id, code))

    coupons = RecordingCoupons()
    inventory = FakeInventory()
    svc = OrderService(Mock(), inventory, coupons)
    svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 1}], "WELCOME5")
    assert coupons.used == [("ada", "WELCOME5")]


def test_second_pay_raises_invalid_state():
    svc, _ = service(FakeInventory())
    order = svc.create_order("ada", "GUEST", [{"sku": "MUG", "quantity": 1}])
    svc.pay(order.id, "ada")
    with pytest.raises(InvalidStateError):
        svc.pay(order.id, "ada")
