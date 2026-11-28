import hashlib
import hmac
import os

WEBHOOK_SECRET = os.environ.get("WEBHOOK_SECRET", "local-development-only").encode()


def sign(raw_body):
    return hmac.new(WEBHOOK_SECRET, raw_body, hashlib.sha256).hexdigest()


def verify_signature(raw_body, signature):
    return hmac.compare_digest(sign(raw_body), signature)
