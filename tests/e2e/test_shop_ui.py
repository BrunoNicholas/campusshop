"""Three UI paths. The page object keeps the selectors in one place."""

from .shop_page import ShopPage


def test_e2e_guest_can_place_an_order(page, base_url):
    shop = ShopPage(page, base_url).open()
    shop.create_order("e2e-guest")
    assert shop.status() == "CREATED"
    assert shop.order_id().startswith("ORD-")
    assert shop.total() == "11.50"


def test_e2e_guest_can_pay(page, base_url):
    shop = ShopPage(page, base_url).open()
    shop.create_order("e2e-payer")
    shop.pay()
    assert shop.status() == "PAID"


def test_e2e_guest_can_cancel(page, base_url):
    shop = ShopPage(page, base_url).open()
    shop.create_order("e2e-cancel")
    shop.cancel()
    assert shop.status() == "CANCELLED"
