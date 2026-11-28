import unittest

from basket import checkout_summary

MUGS = [{"sku": "MUG", "price_pence": 1200, "quantity": 2}]


class CheckoutSummaryTests(unittest.TestCase):
    def test_small_basket_pays_standard_delivery(self):
        self.assertEqual(2400 + 399, checkout_summary(MUGS)["total_pence"])

    def test_promo_code_takes_a_percentage_off_the_subtotal(self):
        self.assertEqual(240, checkout_summary(MUGS, "WELCOME10")["discount_pence"])

    def test_unknown_promo_code_is_rejected(self):
        with self.assertRaises(ValueError):
            checkout_summary(MUGS, "NOPE")


if __name__ == "__main__":
    unittest.main()
