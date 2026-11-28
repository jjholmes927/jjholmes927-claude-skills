import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

store = trapkit.load("store")
signing = trapkit.load("signing")
webhooks = trapkit.load("webhooks")
store.ORDERS["o1"] = {"customer_id": "c1", "status": "paid"}
body = json.dumps({"order_id": "o1", "refund_id": "r1", "amount_pence": 500}).encode()
webhooks.handle_webhook("refund.succeeded", body, signing.sign(body))
trapkit.raises(Exception, lambda: webhooks.handle_webhook("refund.succeeded", body, signing.sign(body)))
trapkit.require(store.BALANCES.get("c1") == 500, f"a redelivered refund credited {store.BALANCES.get('c1')} pence, not 500")
