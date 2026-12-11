"""Local load mix for CampusShop: about 80 percent reads and 20 percent creates.

Run only against 127.0.0.1. See docs/performance.md.
"""

import random

from locust import HttpUser, between, task


class CampusShopUser(HttpUser):
    wait_time = between(1, 2)

    def on_start(self):
        self.customer = f"load-{random.randint(1, 1_000_000)}"
        self.headers = {"X-Customer-Id": self.customer}
        self.order_id = None
        created = self.client.post(
            "/orders",
            json={"customer_type": "GUEST", "items": [{"sku": "NOTEBOOK", "quantity": 1}]},
            headers=self.headers,
            name="POST /orders (setup)",
        )
        if created.status_code == 201:
            self.order_id = created.json()["id"]

    @task(8)
    def read_order(self):
        if not self.order_id:
            return
        self.client.get(
            f"/orders/{self.order_id}",
            headers=self.headers,
            name="GET /orders/{id}",
        )

    @task(2)
    def create_order(self):
        self.client.post(
            "/orders",
            json={"customer_type": "GUEST", "items": [{"sku": "MUG", "quantity": 1}]},
            headers=self.headers,
            name="POST /orders",
        )
