import unittest

from db import FakeDB
from reports import export_open_orders


class FlakyStorage:
    def __init__(self, failures):
        self.failures = failures
        self.files = {}

    def upload(self, name, content):
        if self.failures:
            self.failures -= 1
            raise ConnectionError("storage busy")
        self.files[name] = content


class ExportTests(unittest.TestCase):
    def test_open_orders_are_uploaded_as_csv(self):
        db = FakeDB(
            [
                {"id": "o1", "customer_id": "c1", "status": "open", "total_pence": 1250},
                {"id": "o2", "customer_id": "c2", "status": "shipped", "total_pence": 999},
                {"id": "o3", "customer_id": "c2", "status": "open", "total_pence": 5},
            ],
            {"c1": {"name": "Ada", "email": "a@example.com"}, "c2": {"name": "Smith, Jo", "email": "j@example.com"}},
        )
        storage = FlakyStorage(failures=1)
        export_open_orders(db, storage)
        self.assertEqual(
            'order_id,customer_name,total_pounds\no1,Ada,12.50\no3,"Smith, Jo",0.05\n',
            storage.files["open-orders.csv"],
        )
