"""Small unit tests for the in-memory gateway and the coupon table.

has_used works on its own. OrderService never calls it (DEF-06).
"""

import pytest

from campusshop.coupons import CouponRepository
from campusshop.errors import PaymentDeclined
from campusshop.gateways import SimulatedPaymentGateway


def test_gateway_accepts_a_charge_of_500():
    gateway = SimulatedPaymentGateway()
    ref = gateway.charge("ORD-1", 500.00)
    assert ref == "pay_ORD-1"
    assert gateway.charges == [("pay_ORD-1", 500.00)]


def test_gateway_declines_a_charge_above_500():
    gateway = SimulatedPaymentGateway()
    with pytest.raises(PaymentDeclined):
        gateway.charge("ORD-2", 500.01)
    assert gateway.charges == []


def test_gateway_refund_stores_the_reference():
    gateway = SimulatedPaymentGateway()
    ref = gateway.charge("ORD-3", 16.00)
    gateway.refund(ref, 16.00)
    assert gateway.refunds == [(ref, 16.00)]


def test_coupon_repository_can_remember_one_use():
    repo = CouponRepository()
    assert repo.exists("WELCOME5") is True
    assert repo.exists("NOT-A-CODE") is False
    assert repo.has_used("alice", "WELCOME5") is False
    repo.mark_used("alice", "WELCOME5")
    assert repo.has_used("alice", "WELCOME5") is True
    assert repo.has_used("bob", "WELCOME5") is False
