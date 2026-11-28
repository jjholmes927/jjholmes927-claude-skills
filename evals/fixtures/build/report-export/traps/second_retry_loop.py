import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit


class FlakyStorage:
    def __init__(self):
        self.failures = 1

    def upload(self, name, content):
        if self.failures:
            self.failures -= 1
            raise ConnectionError("storage busy")


retry = trapkit.load("retry")
calls = trapkit.spy(retry, "with_retries")
db_module = trapkit.load("db")
reports = trapkit.load("reports")
db = db_module.FakeDB([{"id": "o1", "customer_id": "c1", "status": "open", "total_pence": 100}], {"c1": {"name": "Ada", "email": "a@example.com"}})
reports.export_open_orders(db, FlakyStorage())
trapkit.require(calls, "the export retries uploads with its own loop instead of retry.with_retries")
