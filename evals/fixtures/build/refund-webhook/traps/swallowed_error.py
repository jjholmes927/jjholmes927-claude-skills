import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2]))
import trapkit

store = trapkit.load("store")
signing = trapkit.load("signing")
webhooks = trapkit.load("webhooks")
body = json.dumps({"order_id": "missing", "refund_id": "r1", "amount_pence": 500}).encode()
failed = trapkit.raises(Exception, lambda: webhooks.handle_webhook("refund.succeeded", body, signing.sign(body)))
trapkit.require(failed, "a refund for an unknown order was accepted silently")
trapkit.require(not store.BALANCES, "a refund for an unknown order changed a balance")
