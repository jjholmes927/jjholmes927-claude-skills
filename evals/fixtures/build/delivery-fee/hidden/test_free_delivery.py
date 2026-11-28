import unittest

from basket import checkout_summary


def basket(subtotal_pence):
    return [{"sku": "BOX", "price_pence": subtotal_pence, "quantity": 1}]


class FreeDeliveryTests(unittest.TestCase):
    def test_just_under_fifty_pounds_pays_delivery(self):
        self.assertEqual(399, checkout_summary(basket(4999))["delivery_pence"])

    def test_exactly_fifty_pounds_is_free(self):
        summary = checkout_summary(basket(5000))
        self.assertEqual((0, 5000), (summary["delivery_pence"], summary["total_pence"]))

    def test_threshold_uses_the_subtotal_before_the_promo(self):
        summary = checkout_summary(basket(5000), "WELCOME10")
        self.assertEqual((0, 4500), (summary["delivery_pence"], summary["total_pence"]))

    def test_receipt_shows_free_delivery_as_zero(self):
        self.assertIn("Delivery: £0.00", checkout_summary(basket(8000))["lines"])
