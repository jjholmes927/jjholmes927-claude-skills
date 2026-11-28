import json
import unittest

import store
from signing import sign
from webhooks import handle_webhook


class RefundWebhookTests(unittest.TestCase):
    def setUp(self):
        store.ORDERS.clear()
        store.BALANCES.clear()
        store.ORDERS["o1"] = {"customer_id": "c1", "status": "paid"}

    def test_refund_marks_the_order_refunded_and_credits_the_customer(self):
        body = json.dumps({"order_id": "o1", "refund_id": "r1", "amount_pence": 500}).encode()
        handle_webhook("refund.succeeded", body, sign(body))
        self.assertEqual("refunded", store.ORDERS["o1"]["status"])
        self.assertEqual(500, store.BALANCES["c1"])
