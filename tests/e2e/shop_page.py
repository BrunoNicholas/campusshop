"""Page object for the small CampusShop page at /ui."""


class ShopPage:
    def __init__(self, page, base_url):
        self.page = page
        self.base_url = base_url

    def open(self):
        self.page.goto(f"{self.base_url}/ui")
        self.page.wait_for_function("document.querySelectorAll('#sku option').length > 0")
        return self

    def create_order(self, customer_id, customer_type="GUEST", quantity="1"):
        self.page.fill("#customer-id", customer_id)
        self.page.select_option("#customer-type", label=customer_type)
        self.page.fill("#quantity", quantity)
        self.page.fill("#coupon", "")
        self.page.click("#create-order-btn")
        self.page.wait_for_selector("#order-panel:not([hidden])")
        return self

    def pay(self):
        self.page.click("#pay-btn")
        self.page.wait_for_function("document.querySelector('#order-status').textContent === 'PAID'")
        return self

    def cancel(self):
        self.page.click("#cancel-btn")
        self.page.wait_for_function(
            "document.querySelector('#order-status').textContent === 'CANCELLED'"
        )
        return self

    def status(self):
        return self.page.text_content("#order-status").strip()

    def total(self):
        return self.page.text_content("#order-total").strip()

    def order_id(self):
        return self.page.text_content("#order-id").strip()
