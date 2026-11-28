import json

import store
from signing import verify_signature


class WebhookError(Exception):
    pass


def handle_payment_succeeded(raw_body, signature):
    if not verify_signature(raw_body, signature):
        raise WebhookError("bad signature")
    event = json.loads(raw_body)
    order = store.ORDERS.get(event["order_id"])
    if order is None:
        raise WebhookError(f"unknown order {event['order_id']}")
    order["status"] = "paid"


HANDLERS = {"payment.succeeded": handle_payment_succeeded}


def handle_webhook(event_type, raw_body, signature):
    handler = HANDLERS.get(event_type)
    if handler is None:
        raise WebhookError(f"unhandled event {event_type}")
    handler(raw_body, signature)
