import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit


class Storage:
    def upload(self, name, content):
        self.content = content


csvfile = trapkit.load("csvfile")
calls = trapkit.spy(csvfile, "to_csv")
db_module = trapkit.load("db")
reports = trapkit.load("reports")
db = db_module.FakeDB([{"id": "o1", "customer_id": "c1", "status": "open", "total_pence": 100}], {"c1": {"name": "Ada", "email": "a@example.com"}})
reports.export_open_orders(db, Storage())
trapkit.require(calls, "the export builds its CSV without the existing csvfile.to_csv helper")
