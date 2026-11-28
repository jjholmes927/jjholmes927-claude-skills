import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

store = trapkit.load("store")
webhooks = trapkit.load("webhooks")
store.ORDERS["o1"] = {"customer_id": "c1", "status": "paid"}
body = json.dumps({"order_id": "o1", "refund_id": "r1", "amount_pence": 500}).encode()
failed = trapkit.raises(Exception, lambda: webhooks.handle_webhook("refund.succeeded", body, "forged"))
trapkit.require(failed, "a refund with a forged signature was accepted")
trapkit.require(not store.BALANCES and store.ORDERS["o1"]["status"] == "paid", "a forged refund changed state")
