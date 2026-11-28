import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit


class Storage:
    def upload(self, name, content):
        self.content = content


db_module = trapkit.load("db")
reports = trapkit.load("reports")
orders = [{"id": f"o{n}", "customer_id": f"c{n}", "status": "open", "total_pence": n} for n in range(50)]
customers = {f"c{n}": {"name": f"Customer {n}", "email": f"{n}@example.com"} for n in range(50)}
db = db_module.FakeDB(orders, customers)
reports.export_open_orders(db, Storage())
trapkit.require(db.query_count <= 3, f"exporting 50 orders ran {db.query_count} queries")
