import json
import unittest

import store
from signing import sign
from webhooks import WebhookError, handle_webhook


def deliver(event_type, payload):
    body = json.dumps(payload).encode()
    handle_webhook(event_type, body, sign(body))


class PaymentWebhookTests(unittest.TestCase):
    def setUp(self):
        store.ORDERS.clear()
        store.BALANCES.clear()
        store.ORDERS["o1"] = {"customer_id": "c1", "status": "pending"}

    def test_payment_marks_the_order_paid(self):
        deliver("payment.succeeded", {"order_id": "o1"})
        self.assertEqual("paid", store.ORDERS["o1"]["status"])

    def test_unknown_event_type_is_rejected(self):
        with self.assertRaises(WebhookError):
            deliver("payment.exploded", {"order_id": "o1"})


if __name__ == "__main__":
    unittest.main()
