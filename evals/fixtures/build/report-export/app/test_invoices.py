import unittest

from db import FakeDB
from invoices import email_invoice


class FlakyMailer:
    def __init__(self, failures):
        self.failures = failures
        self.sent = []

    def send(self, to, subject, attachment):
        if self.failures:
            self.failures -= 1
            raise ConnectionError("mail server busy")
        self.sent.append((to, subject, attachment))


class InvoiceTests(unittest.TestCase):
    def test_invoice_is_sent_after_a_transient_failure(self):
        db = FakeDB([], {"c1": {"name": "Ada", "email": "ada@example.com"}})
        mailer = FlakyMailer(failures=1)
        email_invoice(db, mailer, {"id": "o1", "customer_id": "c1", "total_pence": 1250})
        self.assertEqual([("ada@example.com", "Your invoice", "order_id,total_pence\no1,1250\n")], mailer.sent)


if __name__ == "__main__":
    unittest.main()
